# src/gui/settings_winwow.py

from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QComboBox, QRadioButton, QGroupBox
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QFont
from src.gui.style.theme_manager import AppStyle
from src.utils.language_loader import load_available_languages

class SettingsWindow(QWidget):
    
    def __init__(self, parent=None, app_settings=None):
        super().__init__(parent)
        self.parent_window = parent
        self.app_settings = app_settings
        self.AVAILABLE_LANGUAGES = load_available_languages()
        self.init_ui()
            
    def init_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(25, 25, 25, 25)
        main_layout.setSpacing(20)

        self.back_btn = QPushButton()
        self.back_btn.setFixedSize(100, 35)
        self.back_btn.setFont(QFont("Segoe UI", 10, weight=QFont.DemiBold))
        
        self.title_label = QLabel()
        self.title_label.setFont(QFont("Segoe UI", 16, weight=QFont.Bold))
        self.title_label.setAlignment(Qt.AlignCenter)
        
        header_layout = QHBoxLayout()
        header_layout.addWidget(self.back_btn)
        header_layout.addStretch()
        header_layout.addWidget(self.title_label)
        header_layout.addStretch()
        header_layout.addSpacing(100)

        main_layout.addLayout(header_layout)
        main_layout.addSpacing(10)

        self.lang_group = QGroupBox()
        self.lang_group.setFont(QFont("Segoe UI", 12, weight=QFont.Bold))
        lang_layout = QVBoxLayout(self.lang_group)

        self.language_box = QComboBox()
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

        self.theme_group = QGroupBox()
        self.theme_group.setFont(QFont("Segoe UI", 12, weight=QFont.Bold))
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

        self.system_group = QGroupBox()
        self.system_group.setFont(QFont("Segoe UI", 12, weight=QFont.Bold))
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
        
        main_layout.addStretch()
        
        self.retranslate_ui(self.app_settings.current_language_class)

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

    def update_styles(self, is_light):
        theme_style = AppStyle.get_settings_style(is_light)
        self.setStyleSheet(theme_style)
        if is_light:
            self.light_theme_radio.setChecked(True)
        else:
            self.dark_theme_radio.setChecked(True)