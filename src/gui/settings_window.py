from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QComboBox, QRadioButton, QGroupBox, QLineEdit, QScrollArea
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont, QWheelEvent
from src.core.config import AppSettings 
from src.strings.en import Strings
from typing import List, Type 
from src.gui.style.theme_manager import AppStyle
from src.utils.language_loader import load_available_languages
from src.utils.dialog_manager import choose_cookies_file

class IgnoreWheelComboBox(QComboBox):
    def wheelEvent(self, event: QWheelEvent) -> None:
        event.ignore() 

class SettingsWindow(QWidget):

    app_settings: AppSettings
    current_strings: Type[Strings]
    AVAILABLE_LANGUAGES: List[Type[Strings]] 

    back_btn: QPushButton
    title_label: QLabel
    
    def __init__(self, parent=None, app_settings: AppSettings | None = None):
        super().__init__(parent)
        self.setObjectName("SettingsWindowContainer")
        self.parent_window = parent

        if app_settings is None:
             raise ValueError("AppSettings must be provided.")

        self.app_settings = app_settings 
        self.current_strings = self.app_settings.current_language_class
        self.AVAILABLE_LANGUAGES = load_available_languages()

        self.init_ui()
                     
    def init_ui(self):
        window_layout = QVBoxLayout(self)
        window_layout.setContentsMargins(0, 0, 0, 0)

        self.scroll_area = QScrollArea(self)
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        
        self.content_widget = QWidget()
        self.content_widget.setObjectName("SettingsContent")
        
        main_layout = QVBoxLayout(self.content_widget)
        main_layout.setContentsMargins(25, 25, 25, 25)
        main_layout.setSpacing(0)

        # Header 
        self.back_btn = QPushButton()
        self.back_btn.setFixedSize(100, 35)
        self.back_btn.setFont(QFont("Segoe UI", 10, weight=QFont.Weight.Bold))
        
        self.title_label = QLabel()
        self.title_label.setFont(QFont("Segoe UI", 16, weight=QFont.Weight.Bold))
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        header_layout = QHBoxLayout()
        header_layout.addWidget(self.back_btn)
        header_layout.addStretch()
        header_layout.addWidget(self.title_label)
        header_layout.addStretch()
        header_layout.addSpacing(100)

        main_layout.addLayout(header_layout)
        main_layout.addSpacing(30)

        # LANGUAGE GROUP 
        self.lang_group = QGroupBox()
        self.lang_group.setFont(QFont("Segoe UI", 12, weight=QFont.Weight.Bold))
        lang_layout = QVBoxLayout(self.lang_group)

        self.language_box = IgnoreWheelComboBox()
        self.language_box.setMinimumHeight(38)
        self.language_box.setFont(QFont("Segoe UI", 11))

        language_names = [lang.LANGUAGE_NAME for lang in self.AVAILABLE_LANGUAGES]
        self.language_box.addItems(language_names)
        
        try:
            current_lang_name = self.app_settings.current_language_class.LANGUAGE_NAME
            current_index = language_names.index(current_lang_name)
            self.language_box.setCurrentIndex(current_index)
        except ValueError:
            self.language_box.setCurrentIndex(0)

        self.language_box.currentIndexChanged.connect(self._on_language_changed)
        lang_layout.addWidget(self.language_box)
        main_layout.addWidget(self.lang_group)
        main_layout.addSpacing(20)

        # THEME GROUP
        self.theme_group = QGroupBox()
        self.theme_group.setFont(QFont("Segoe UI", 12, weight=QFont.Weight.Bold))
        theme_layout = QVBoxLayout(self.theme_group)
        theme_layout.setSpacing(10)

        self.light_theme_radio = QRadioButton()
        self.dark_theme_radio = QRadioButton()
        
        self.light_theme_radio.setFont(QFont("Segoe UI", 11))
        self.dark_theme_radio.setFont(QFont("Segoe UI", 11))

        if self.app_settings.is_light_theme:
            self.light_theme_radio.setChecked(True)
        else:
            self.dark_theme_radio.setChecked(True)

        self.light_theme_radio.toggled.connect(self._on_theme_changed)
        self.dark_theme_radio.toggled.connect(self._on_theme_changed)
        
        theme_layout.addWidget(self.light_theme_radio)
        theme_layout.addWidget(self.dark_theme_radio)
        
        main_layout.addWidget(self.theme_group)
        main_layout.addSpacing(20)

        # SYSTEM GROUP -
        self.system_group = QGroupBox()
        self.system_group.setFont(QFont("Segoe UI", 12, weight=QFont.Weight.Bold))
        system_layout = QVBoxLayout(self.system_group)
        system_layout.setSpacing(10)

        self.updates_on_radio = QRadioButton()
        self.updates_off_radio = QRadioButton()

        self.updates_on_radio.setFont(QFont("Segoe UI", 11))
        self.updates_off_radio.setFont(QFont("Segoe UI", 11))
        
        if self.app_settings.check_updates:
            self.updates_on_radio.setChecked(True)
        else:
            self.updates_off_radio.setChecked(True)

        self.updates_on_radio.toggled.connect(self._on_update_check_toggled)
        self.updates_off_radio.toggled.connect(self._on_update_check_toggled)

        system_layout.addWidget(self.updates_on_radio)
        system_layout.addWidget(self.updates_off_radio)
        
        main_layout.addWidget(self.system_group)
        main_layout.addSpacing(20)

        # COOKIES GROUP
        self.cookies_group = QGroupBox()
        self.cookies_group.setFont(QFont("Segoe UI", 12, weight=QFont.Weight.Bold))
        
        cookies_layout = QVBoxLayout(self.cookies_group)
        cookies_layout.setSpacing(10)

        self.cookies_input = QLineEdit()
        self.cookies_input.setMinimumHeight(38)
        self.cookies_input.setFont(QFont("Segoe UI", 11))
        
        if hasattr(self.app_settings, 'cookies_file_path'):
            self.cookies_input.setText(str(self.app_settings.cookies_file_path))
        
        self.cookies_input.setReadOnly(True)

        self.select_cookies_btn = QPushButton()
        self.select_cookies_btn.setMinimumHeight(38)
        self.select_cookies_btn.setFont(QFont("Segoe UI", 11, weight=QFont.Weight.Bold))
        self.select_cookies_btn.clicked.connect(self._choose_cookies_file)

        cookies_layout.addWidget(self.cookies_input)
        cookies_layout.addSpacing(15)
        
        cookies_btn_layout = QHBoxLayout()
        self.clear_cookies_btn = QPushButton("Сброс")
        self.clear_cookies_btn.setMinimumHeight(38)
        self.clear_cookies_btn.setFont(QFont("Segoe UI", 11, weight=QFont.Weight.Bold))
        self.clear_cookies_btn.clicked.connect(self._clear_cookies_file)
        
        cookies_btn_layout.addWidget(self.select_cookies_btn)
        cookies_btn_layout.addWidget(self.clear_cookies_btn)
        
        cookies_layout.addLayout(cookies_btn_layout)

        main_layout.addWidget(self.cookies_group)
        main_layout.addSpacing(20)

        self.proxy_group = QGroupBox()
        self.proxy_group.setFont(QFont("Segoe UI", 12, weight=QFont.Weight.Bold))

        proxy_layout = QVBoxLayout(self.proxy_group)
        proxy_layout.setSpacing(10)

        self.proxy_input = QLineEdit()
        self.proxy_input.setMinimumHeight(38)
        self.proxy_input.setFont(QFont("Segoe UI", 11))

        self.proxy_input.setText(str(self.app_settings.proxy_url))
        self.proxy_input.editingFinished.connect(self._on_proxy_url_changed)

        proxy_layout.addWidget(self.proxy_input)
        main_layout.addWidget(self.proxy_group)

        main_layout.addStretch()
        
        self.scroll_area.setWidget(self.content_widget)
        window_layout.addWidget(self.scroll_area)
        
        self.retranslate_ui(self.app_settings.current_language_class)

    def _on_proxy_url_changed(self):
        new_proxy_url = self.proxy_input.text().strip()
        self.app_settings.set_proxy_url(new_proxy_url)
    
    def _clear_cookies_file(self):
        self.app_settings.set_cookies_file_path("")
        self.cookies_input.setText("")

    def _choose_cookies_file(self):
        strings = self.app_settings.current_language_class
        
        file_path = choose_cookies_file(
            parent_window=self,
            caption=strings.SETTINGS_COOKIES_GROUP,
            file_filter=strings.COOKIES_FILE_FILTER
        )
        
        if file_path:
            self.app_settings.set_cookies_file_path(file_path)
            self.cookies_input.setText(file_path)
        elif self.cookies_input.text() and not file_path:
            pass
        else:
            self.app_settings.set_cookies_file_path("")
            self.cookies_input.setText("")
            pass

    def _on_theme_changed(self, checked):
        if checked:
            is_light = self.light_theme_radio.isChecked()
            self.app_settings.set_theme(is_light)

    def _on_language_changed(self, index):
        selected_strings = self.AVAILABLE_LANGUAGES[index]
        self.app_settings.set_language_class(selected_strings)
        self.retranslate_ui(selected_strings)

    def _on_update_check_toggled(self, checked):
        if checked:
            is_checked = self.updates_on_radio.isChecked()
            self.app_settings.set_check_updates(is_checked)

    def retranslate_ui(self, strings_cls):
        self.back_btn.setText(strings_cls.BTN_BACK)
        self.title_label.setText(strings_cls.SETTINGS_TITLE)
        self.theme_group.setTitle(strings_cls.SETTINGS_THEME)
        self.lang_group.setTitle(strings_cls.SETTINGS_LANGUAGE)
        self.system_group.setTitle(strings_cls.SETTINGS_CHECK_UPDATES_GROUP)
        
        self.light_theme_radio.setText(strings_cls.SETTINGS_THEME_LIGHT)
        self.dark_theme_radio.setText(strings_cls.SETTINGS_THEME_DARK)
        
        self.updates_on_radio.setText(strings_cls.SETTINGS_UPDATES_ON)
        self.updates_off_radio.setText(strings_cls.SETTINGS_UPDATES_OFF)

        if hasattr(self, 'cookies_group'):
            self.cookies_group.setTitle(strings_cls.SETTINGS_COOKIES_GROUP)
            self.select_cookies_btn.setText(strings_cls.BTN_SELECT_COOKIES_FILE)
            self.clear_cookies_btn.setText(strings_cls.BTN_CLEAR_COOKIES_FILE)
            self.cookies_input.setPlaceholderText(strings_cls.COOKIES_FILE_PLACEHOLDER)

        if hasattr(self, 'proxy_group'):
            self.proxy_group.setTitle(strings_cls.SETTINGS_PROXY_GROUP)
            self.proxy_input.setPlaceholderText(strings_cls.PROXY_INPUT_PLACEHOLDER)

    def update_styles(self, is_light):
        theme_style = AppStyle.get_settings_style(is_light)
        self.setStyleSheet(theme_style)
        
        group_bg_color = "rgba(255, 255, 255, 0.7)" if is_light else "rgba(30, 30, 30, 0.7)"
        border_color = "#bbb" if is_light else "#555"
        input_bg_color = "rgba(255, 255, 255, 0.9)" if is_light else "rgba(40, 40, 40, 0.9)"
        text_color = "black" if is_light else "white"
        
        input_and_combo_style = f"background-color: {input_bg_color}; color: {text_color}; padding: 5px 10px;"
        button_base_style = f"background-color: {input_bg_color}; color: {text_color}; padding: 0px 10px;"
        
        group_base_qss = f"""
            QGroupBox {{
                background-color: {group_bg_color};
                border: 1px solid {border_color};
                border-radius: 8px;
                padding-top: 15px; 
                padding-bottom: 10px;
            }}
            QGroupBox::title {{
                subcontrol-origin: margin;
                subcontrol-position: top left;
                background-color: transparent;
                margin: 0 5px;
                padding: 10px 5px;
                top: -10px;
                color: {text_color};
                margin: 0 5px;
            }}
        """
        
        self.lang_group.setStyleSheet(group_base_qss)
        self.theme_group.setStyleSheet(group_base_qss)
        self.system_group.setStyleSheet(group_base_qss)
        self.cookies_group.setStyleSheet(group_base_qss)
        self.proxy_group.setStyleSheet(group_base_qss)
        
        self.content_widget.setStyleSheet("background-color: transparent;")
        
        self.language_box.setStyleSheet(input_and_combo_style + "border-radius: 12px;")
        self.cookies_input.setStyleSheet(input_and_combo_style + "border-radius: 12px;")
        self.proxy_input.setStyleSheet(input_and_combo_style + "border-radius: 12px;")
        
        main_btn_qss_with_hover = AppStyle.get_main_button(is_light)
        settings_button_qss = f"""
            {main_btn_qss_with_hover}
            QPushButton {{
                background-color: {input_bg_color}; 
                color: {text_color};
                 padding: 0px 10px; 
                 border-radius: 17px;
            }}
            """

        self.back_btn.setStyleSheet(settings_button_qss)
        self.select_cookies_btn.setStyleSheet(settings_button_qss)
        self.clear_cookies_btn.setStyleSheet(settings_button_qss)
        
        radio_color = "black" if is_light else "white"
        radio_style = f"QRadioButton {{ background-color: transparent; color: {radio_color}; }}"
        self.light_theme_radio.setStyleSheet(radio_style)
        self.dark_theme_radio.setStyleSheet(radio_style)
        self.updates_on_radio.setStyleSheet(radio_style)
        self.updates_off_radio.setStyleSheet(radio_style)
        
        if is_light:
            self.light_theme_radio.setChecked(True)
        else:
            self.dark_theme_radio.setChecked(True)