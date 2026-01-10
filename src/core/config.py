# src/config.py

from PySide6.QtCore import QSettings, Signal, QObject
import os
import time
from src.utils.language_loader import find_language_class_by_name

class ConfigSignals(QObject):
    theme_changed = Signal(bool)
    language_class_changed = Signal(object)
    
class AppSettings:
    ORG_NAME = "YouTubeDownloaderCorp"
    APP_NAME = "MusicGuiDownloader"

    KEY_THEME_LIGHT = "Theme/isLight"
    KEY_LAST_PATH = "Paths/LastDownloadFolder"
    KEY_LANGUAGE_NAME = "Language/CurrentLanguageName"
    KEY_CHECK_UPDATES = "System/CheckUpdates"
    KEY_LAST_UPDATE_CHECK = "System/LastCheckTimestamp"
    KEY_COOKIES_FILE_PATH = "Paths/CookiesFilePath"
    KEY_PROXY_URL = "System/ProxyUrl"
    
    DEFAULT_THEME = False
    DEFAULT_LANG_NAME = "Українська / Русский"
    DEFAULT_CHECK_UPDATES = True
    DEFAULT_LAST_UPDATE_CHECK = 0
    DEFAULT_COOKIES_FILE_PATH = ""
    DEFAULT_PROXY_URL = ""

    def __init__(self, strings_module):
        self.settings = QSettings(self.ORG_NAME, self.APP_NAME)
        self.strings_module = strings_module
        self.signals = ConfigSignals()
        
        self._is_light_theme = self.settings.value(self.KEY_THEME_LIGHT, self.DEFAULT_THEME)
        self._last_path = self.settings.value(self.KEY_LAST_PATH, os.path.expanduser("~"), type=str)
        self._cookies_file_path = self.settings.value(self.KEY_COOKIES_FILE_PATH, self.DEFAULT_COOKIES_FILE_PATH, type=str)
        self._current_language_name = self.settings.value(self.KEY_LANGUAGE_NAME, self.DEFAULT_LANG_NAME, type=str)
        self._check_updates = self.settings.value(self.KEY_CHECK_UPDATES, self.DEFAULT_CHECK_UPDATES)
        self._last_update_check = self.settings.value(self.KEY_LAST_UPDATE_CHECK, self.DEFAULT_LAST_UPDATE_CHECK, type=int)
        self._proxy_url = self.settings.value(self.KEY_PROXY_URL, self.DEFAULT_PROXY_URL, type=str)
        
        if isinstance(self._is_light_theme, str):
            self._is_light_theme = self._is_light_theme.lower() == 'true'
        
        if isinstance(self._check_updates, str):
            self._check_updates = self._check_updates.lower() == 'true'
        
        self._current_language_class = self._load_current_language_class()

    def load_setting(self, key, default, type=str):
        return self.settings.value(key, default, type)

    def save_setting(self, key, value):
        self.settings.setValue(key, value)

    def _load_current_language_class(self):
        strings_cls = find_language_class_by_name(str(self._current_language_name))
        return strings_cls
    
    @property
    def is_light_theme(self):
        return self._is_light_theme

    @property
    def last_path(self):
        return self._last_path

    @property
    def current_language_class(self):
        return self._current_language_class

    @property
    def check_updates(self):
        return self._check_updates

    @property
    def last_update_check(self):
        return self._last_update_check
   
    @property
    def cookies_file_path(self):
        return self._cookies_file_path

    @property
    def proxy_url(self):
        return self._proxy_url
    
    def set_theme(self, is_light: bool):
        if self._is_light_theme != is_light:
            self._is_light_theme = is_light
            self.save_setting(self.KEY_THEME_LIGHT, is_light)
            self.signals.theme_changed.emit(is_light)
            
    def set_last_path(self, path: str):
        if self._last_path != path:
            self._last_path = path
            self.save_setting(self.KEY_LAST_PATH, path)

    def set_language_class(self, strings_cls):
        new_name = strings_cls.LANGUAGE_NAME
        
        if self._current_language_name != new_name:
            self._current_language_name = new_name
            self._current_language_class = strings_cls
            self.save_setting(self.KEY_LANGUAGE_NAME, new_name)
            self.signals.language_class_changed.emit(strings_cls)

    def set_check_updates(self, check: bool):
        if self._check_updates != check:
            self._check_updates = check
            self.save_setting(self.KEY_CHECK_UPDATES, check)

    def set_last_update_check(self, timestamp: int):
        self._last_update_check = timestamp
        self.save_setting(self.KEY_LAST_UPDATE_CHECK, timestamp)

    def set_cookies_file_path(self, path: str):
        if self._cookies_file_path != path:
            self._cookies_file_path = path
            self.save_setting(self.KEY_COOKIES_FILE_PATH, path)

    def set_proxy_url(self, url: str):
        if self._proxy_url != url:
            self._proxy_url = url
            self.save_setting(self.KEY_PROXY_URL, url)