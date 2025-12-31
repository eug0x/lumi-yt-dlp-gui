# src/utils/dialog_manager.py

from PySide6.QtWidgets import QMessageBox, QFileDialog
from PySide6.QtCore import Qt
import os
import subprocess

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
    
    msg = QMessageBox(parent_window)
    msg.setIcon(QMessageBox.Information)
    msg.setWindowTitle(s.DIALOG_TITLE_COMPLETE)
    msg.setText(s.DIALOG_MESSAGE_COMPLETE)
    msg.setStandardButtons(QMessageBox.Close)
    
    open_folder_btn = msg.addButton(s.BTN_OPEN_FOLDER, QMessageBox.ActionRole)
    
    msg.exec()

    if msg.clickedButton() == open_folder_btn:
        try:
            if os.name == 'nt':
                subprocess.Popen(['explorer', folder_path])
            elif os.uname().sysname == 'Darwin':
                subprocess.Popen(['open', folder_path])
            else:
                subprocess.Popen(['xdg-open', folder_path])
        except Exception as e:
            parent_window.signals.log.emit(f"{s.LOG_ERROR_OPEN_FOLDER}: {e}")