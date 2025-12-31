# main.py  powered by cuties

import sys
from PySide6.QtWidgets import QApplication
from PySide6.QtCore import QSettings
from src.gui.main_window import YouTubeDownloader
from src.core.config import AppSettings

if __name__ == "__main__":
    app = QApplication(sys.argv)

    QSettings.setDefaultFormat(QSettings.IniFormat)
    
    import importlib
    strings_module = importlib.import_module('src.strings.en')
    app_settings = AppSettings(strings_module=strings_module)

    main_win = YouTubeDownloader(app_settings)
    main_win.show()
    
    sys.exit(app.exec())