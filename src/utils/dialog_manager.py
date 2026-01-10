# src/utils/dialog_manager.py

from PySide6.QtWidgets import QMessageBox, QFileDialog
from PySide6.QtCore import Qt

def show_validation_errors(parent_window) -> bool:
    s = parent_window.current_strings
    url = parent_window.url_input.text().strip()
    folder = parent_window.folder_path.text().strip()
        
    if not url or not folder:
        QMessageBox.critical(parent_window, s.MSG_ERROR_TITLE, s.MSG_ERROR_NO_DATA)
        return False
        
    if parent_window.download_thread and parent_window.download_thread.is_alive():
        QMessageBox.warning(parent_window, s.WINDOW_TITLE, s.MSG_WARN_ALREADY_RUNNING)
        return False
        
    return True

def choose_download_folder(parent_window):
    s = parent_window.current_strings
    path = QFileDialog.getExistingDirectory(
        parent_window, 
        s.DIALOG_SELECT_FOLDER, 
        parent_window.app_settings.last_path
    )
    return path

def show_download_complete_dialog(parent_window, folder_path: str):
    s = parent_window.current_strings

def choose_cookies_file(parent_window, caption: str, file_filter: str):
    file_path, _ = QFileDialog.getOpenFileName(
        parent_window,
        caption,
        "",
        file_filter
    )
    return file_path