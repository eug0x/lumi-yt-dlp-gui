# src/gui/main_window.py

import threading
import os
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QLineEdit, QTextEdit, QComboBox, QStackedWidget
)
from PySide6.QtCore import Qt, QSize
from PySide6.QtGui import QFont, QIcon
from typing import List

from src.strings.en import Strings
from src.core.signals import WorkerSignals
from src.gui.settings_window import SettingsWindow
from src.core.downloader import download
from src.utils.system import check_yt_dlp_update
from src.core.config import AppSettings

from src.utils.url_validator import is_playlist_url, clean_url
from src.utils.dialog_manager import show_validation_errors, choose_download_folder
from src.gui.components.main_ui_builder import init_main_ui, apply_theme, retranslate_ui
from src.utils.ffmpeg_check import run_ffmpeg_check_and_log

from src.gui.style.widgets import AnimatedBackground, RoundProgressBar, ToggleButton

class YouTubeDownloader(QWidget):
    
    app_settings: AppSettings
    current_strings: Strings
    light_theme: bool
    background: AnimatedBackground 
    main_widget: QWidget
    stacked_widget: QStackedWidget 
    
    url_input: QLineEdit
    folder_path: QLineEdit
    choose_folder_btn: QPushButton
    audio_btn: ToggleButton
    video_btn: ToggleButton
    audio_format_buttons: List[QPushButton]
    quality_box: QComboBox
    progress: RoundProgressBar
    status_label: QLabel
    control_btn: QPushButton
    clear_btn: QPushButton
    settings_btn: QPushButton
    history: QTextEdit
    main_screen: QWidget
    settings_screen: SettingsWindow

    def __init__(self, app_settings):
        super().__init__()
        
        self.app_settings = app_settings
        self.current_strings = self.app_settings.current_language_class
        self.light_theme = self.app_settings.is_light_theme
        
        self.setWindowTitle("Lumi")
        self.setWindowIcon(QIcon("assets/icons/ico.svg"))
        self.setFixedSize(620, 580)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

        from src.gui.style.widgets import AnimatedBackground
        self.background = AnimatedBackground(self, win_w=620, win_h=580)

        self.main_widget = QWidget(self)
        self.main_widget.setGeometry(20, 20, 580, 540)
        self.main_widget.setStyleSheet("background-color: transparent; border-radius: 30px; border: none;")
        
        self.stacked_widget = QStackedWidget(self.main_widget)
        self.stacked_widget.setGeometry(0, 0, 580, 540)

        self.init_screens()
        self.apply_initial_settings()
        
        self.app_settings.signals.theme_changed.connect(self._handle_config_theme_change)
        self.app_settings.signals.language_class_changed.connect(self.update_language)
        
        self.signals = WorkerSignals()
        self.signals.progress.connect(self.progress.setValue)
        self.signals.status.connect(self.status_label.setText)
        self.signals.log.connect(self.history.append)
        self.signals.finished.connect(self.download_finished)

        run_ffmpeg_check_and_log(self.signals, self.app_settings) 

        self.is_downloading = False
        self.stop_flag = False
        self.download_thread = None

        threading.Thread(target=check_yt_dlp_update, args=(self.signals, self.app_settings), daemon=True).start()

    def init_screens(self):
        self.main_screen = QWidget()
        
        init_main_ui(self, self.main_screen)
        
        self.settings_screen = SettingsWindow(parent=self, app_settings=self.app_settings)
        self.settings_screen.back_btn.clicked.connect(self.show_main_screen)
        
        self.stacked_widget.addWidget(self.main_screen)
        self.stacked_widget.addWidget(self.settings_screen)
        self.stacked_widget.setCurrentIndex(0)

    def apply_initial_settings(self):
        self.folder_path.setText(str(self.app_settings.last_path))
        retranslate_ui(self)
        apply_theme(self)

    def _handle_config_theme_change(self, is_light):
        self.light_theme = is_light
        apply_theme(self)

    def retranslate_ui(self):
        retranslate_ui(self)

    def update_language(self, new_strings_class):
        self.current_strings = new_strings_class
        retranslate_ui(self)
        self.settings_screen.retranslate_ui(new_strings_class)

    def apply_theme(self):
        apply_theme(self)
        
    def set_theme_mode(self, is_light):
        self.app_settings.set_theme(is_light)

    def show_main_screen(self):
        self.stacked_widget.setCurrentIndex(0)
        
    def show_settings(self):
        self.settings_screen.update_styles(self.light_theme)
        self.stacked_widget.setCurrentIndex(1)

    def on_mode_clicked(self):
        sender = self.sender()
        if sender == self.audio_btn:
            self.audio_btn.setChecked(True)
            self.video_btn.setChecked(False)
        else:
            self.audio_btn.setChecked(False)
            self.video_btn.setChecked(True)
        self.update_ui_by_mode()
        self.audio_btn.apply_style(self.light_theme)
        self.video_btn.apply_style(self.light_theme)

    def audio_format_selected(self):
        clicked = self.sender()
        for btn in self.audio_format_buttons:
            btn.setChecked(btn == clicked)

    def update_ui_by_mode(self):
        audio_checked = self.audio_btn.isChecked()
        for btn in self.audio_format_buttons:
            btn.setVisible(audio_checked)
        self.quality_box.setVisible(not audio_checked)

    def choose_folder(self):
        new_path = choose_download_folder(self)
        if new_path:
            self.app_settings.set_last_path(new_path)
            self.folder_path.setText(new_path)


    def _start_download_core(self, url, download_playlist):
        s = self.current_strings
        
        self.is_downloading = True
        self.control_btn.setText(s.BTN_STOP)
        
        self.stop_flag = False
        self.progress.setValue(0)
        self.status_label.setText(s.STATUS_DOWNLOADING)
        self.history.append(s.MSG_HISTORY_START.format(url))

        audio_format = next((btn.text().lower() for btn in self.audio_format_buttons if btn.isChecked()), "mp3")
        quality = self.quality_box.currentText()
        format_type = "audio" if self.audio_btn.isChecked() else "video"
        folder = self.folder_path.text().strip()
        
        cookies_file_path = self.app_settings.cookies_file_path
    
        proxy_url = self.app_settings.proxy_url

        def stop_flag_getter():
            return self.stop_flag

        self.download_thread = threading.Thread(
            target=download,
            args=(
                url, folder, format_type, download_playlist, 
                self.signals, stop_flag_getter, 
                self.current_strings, 
                audio_format, quality,
                cookies_file_path,
                proxy_url 
            ),
            daemon=True
        )
        self.download_thread.start()

    def _stop_download_core(self):
        self.stop_flag = True
        self.status_label.setText(self.current_strings.STATUS_STOPPED)

    def toggle_download(self):
        s = self.current_strings
        if self.is_downloading:
            self._stop_download_core()
        else:
            url = self.url_input.text().strip()
            
            if not show_validation_errors(self):
                return
            
            download_playlist = is_playlist_url(url)
            if not download_playlist:
                url = clean_url(url)
                
            self._start_download_core(url, download_playlist)

    def download_finished(self, success):
        s = self.current_strings
        
        self.is_downloading = False
        self.control_btn.setText(s.BTN_START)
        
        if success:
            self.status_label.setText(s.STATUS_DONE)
        else:
            if not self.stop_flag:
                self.status_label.setText(s.STATUS_ERROR)