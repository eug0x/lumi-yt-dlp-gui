# src/gui/components/main_ui_builder.py

import os
from PySide6.QtWidgets import (
    QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QLineEdit, QTextEdit, QComboBox, QSizePolicy
)
from PySide6.QtCore import Qt, QSize
from PySide6.QtGui import QFont, QIcon

from src.gui.style.theme_manager import AppStyle
from src.gui.style.widgets import RoundProgressBar, ToggleButton

def init_main_ui(self, parent_widget):
    main_layout = QVBoxLayout(parent_widget)
    main_layout.setContentsMargins(25, 25, 25, 25)
    main_layout.setSpacing(14)

    self.url_input = QLineEdit()
    self.url_input.setMinimumHeight(42)
    self.url_input.setFont(QFont("Segoe UI", 11))

    self.folder_path = QLineEdit()
    self.folder_path.setMinimumHeight(42)
    self.folder_path.setFont(QFont("Segoe UI", 11))

    self.choose_folder_btn = QPushButton()
    self.choose_folder_btn.setFixedSize(44, 42)
    icon_path = os.path.join("assets", "icons", "file_folder.svg")
    self.choose_folder_btn.setIcon(QIcon(icon_path))
    self.choose_folder_btn.setIconSize(QSize(24, 24))
    self.choose_folder_btn.clicked.connect(self.choose_folder)

    folder_layout = QHBoxLayout()
    folder_layout.setSpacing(10)
    folder_layout.addWidget(self.folder_path)
    folder_layout.addWidget(self.choose_folder_btn)

    self.audio_btn = ToggleButton("")
    self.video_btn = ToggleButton("")
    self.audio_btn.setChecked(True)
    self.audio_btn.setMinimumSize(70, 42)
    self.video_btn.setMinimumSize(70, 42)

    self.audio_btn.clicked.connect(self.on_mode_clicked)
    self.video_btn.clicked.connect(self.on_mode_clicked)

    mode_layout = QHBoxLayout()
    mode_layout.addStretch()
    mode_layout.addWidget(self.audio_btn)
    mode_layout.addWidget(self.video_btn)
    mode_layout.addStretch()

    self.audio_formats = ["mp3", "m4a", "opus", "wav"]
    self.audio_format_buttons = []
    self.audio_format_layout = QHBoxLayout()
    self.audio_format_layout.setSpacing(14)

    for fmt in self.audio_formats:
        btn = QPushButton(fmt.upper())
        btn.setCheckable(True)
        btn.clicked.connect(self.audio_format_selected)
        btn.setMinimumHeight(38)
        btn.setMinimumWidth(70)
        btn.setFont(QFont("Segoe UI", 11))
        self.audio_format_buttons.append(btn)
        self.audio_format_layout.addWidget(btn)
    self.audio_format_buttons[0].setChecked(True)

    self.quality_box = QComboBox()
    self.quality_box.setMinimumHeight(38)
    self.quality_box.setFont(QFont("Segoe UI", 11))

    self.progress = RoundProgressBar()
    
    self.status_label = QLabel()
    self.status_label.setFont(QFont("Segoe UI", 11, weight=QFont.Weight.Bold))
    
    self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter) 

    self.control_btn = QPushButton()
    self.clear_btn = QPushButton()
    self.settings_btn = QPushButton()

    for btn in (self.control_btn, self.clear_btn, self.settings_btn):
        btn.setMinimumHeight(40)
        btn.setMinimumWidth(90)
        btn.setFont(QFont("Segoe UI", 11, weight=QFont.Weight.DemiBold)) 
        btn.setCursor(Qt.CursorShape.PointingHandCursor)

    self.control_btn.clicked.connect(self.toggle_download)
    self.clear_btn.clicked.connect(lambda: self.history.clear())
    self.settings_btn.clicked.connect(self.show_settings)

    btn_layout = QHBoxLayout()
    btn_layout.addWidget(self.control_btn)
    btn_layout.addWidget(self.clear_btn)
    btn_layout.addStretch()
    btn_layout.addWidget(self.settings_btn)

    self.history = QTextEdit()
    self.history.setReadOnly(True)
    self.history.setFont(QFont("Consolas", 10))
    self.history.setMinimumHeight(140)
    self.history.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)

    main_layout.addWidget(self.url_input)
    main_layout.addLayout(folder_layout)
    main_layout.addLayout(mode_layout)
    main_layout.addLayout(self.audio_format_layout)
    main_layout.addWidget(self.quality_box)
    main_layout.addWidget(self.status_label)
    main_layout.addWidget(self.progress)
    main_layout.addLayout(btn_layout)
    main_layout.addWidget(self.history)
    
    retranslate_ui(self)
    self.update_ui_by_mode()

def retranslate_ui(self):
    s = self.current_strings
    self.url_input.setPlaceholderText(s.URL_PLACEHOLDER)
    self.folder_path.setPlaceholderText(s.FOLDER_PLACEHOLDER)
    self.audio_btn.setText(s.BTN_AUDIO)
    self.video_btn.setText(s.BTN_VIDEO)
    self.status_label.setText(s.STATUS_WAITING)
    self.control_btn.setText(s.BTN_START)
    self.clear_btn.setText(s.BTN_CLEAR)
    self.settings_btn.setText(s.BTN_SETTINGS)
    
    self.quality_box.clear()
    self.quality_box.addItems([s.QUALITY_BEST, s.QUALITY_MEDIUM, s.QUALITY_WORST])

def apply_theme(self):
    self.background.load_gif(self.light_theme)
    input_style = AppStyle.get_input_style(self.light_theme)
    
    self.url_input.setStyleSheet(input_style)
    self.folder_path.setStyleSheet(input_style)
    self.quality_box.setStyleSheet(input_style)
    self.history.setStyleSheet(input_style)
    
    scrollbar_style = AppStyle.get_scrollbar_style(self.light_theme)
    dropdown_style = AppStyle.get_combobox_dropdown_style(self.light_theme)
    menu_style = AppStyle.get_menu_style(self.light_theme)
    
    self.history.setStyleSheet(self.history.styleSheet() + scrollbar_style + menu_style)

    self.quality_box.setStyleSheet(self.quality_box.styleSheet() + dropdown_style)
    
    self.url_input.setStyleSheet(self.url_input.styleSheet() + menu_style + scrollbar_style)
    self.folder_path.setStyleSheet(self.folder_path.styleSheet() + menu_style + scrollbar_style)


    self.choose_folder_btn.setStyleSheet(AppStyle.get_folder_btn_style(self.light_theme))
    
    main_btn_style = AppStyle.get_main_button(self.light_theme)
    for btn in (self.control_btn, self.clear_btn, self.settings_btn):
        btn.setStyleSheet(main_btn_style)

    toggle_style = AppStyle.get_toggle_button(self.light_theme)
    for btn in self.audio_format_buttons:
        btn.setStyleSheet(toggle_style)
        
    self.audio_btn.apply_style(self.light_theme)
    self.video_btn.apply_style(self.light_theme)

    self.progress.setStyleSheet(AppStyle.get_progress_style(self.light_theme))
    
    if self.light_theme:
        self.status_label.setStyleSheet("color: #222; font-weight: bold; font-size: 13pt;")
    else:
        self.status_label.setStyleSheet("color: #ddd; font-weight: bold; font-size: 13pt;")
        
    if self.stacked_widget.currentIndex() == 1:
        self.settings_screen.update_styles(self.light_theme)