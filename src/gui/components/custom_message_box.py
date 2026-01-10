# src/gui/components/custom_message_box.py

from PySide6.QtWidgets import QDialog, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QWidget
from PySide6.QtCore import Qt, QSize
from PySide6.QtGui import QFont, QIcon, QColor

class CustomMessageBox(QDialog):
    def __init__(self, parent=None, title="", message="", icon_type="warning"):
        super().__init__(parent)
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setFixedSize(380, 200)

        self.setStyleSheet(self._get_qss_style(icon_type))

        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(20, 20, 20, 20)
        self.main_layout.setSpacing(15)

        # Heading
        self.title_label = QLabel(title)
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.title_label.setFont(QFont("Segoe UI Semibold", 14))
        self.main_layout.addWidget(self.title_label)

        # Icon + msg
        message_hbox = QHBoxLayout()
        message_hbox.setSpacing(10)
        
        self.icon_label = QLabel()
        self.icon_label.setFixedSize(32, 32)
        message_hbox.addWidget(self.icon_label)
        
        self.message_label = QLabel(message)
        self.message_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.message_label.setWordWrap(True)
        self.message_label.setFont(QFont("Segoe UI", 10))
        message_hbox.addWidget(self.message_label)

        self.main_layout.addLayout(message_hbox)

        # Buttons 
        buttons_hbox = QHBoxLayout()
        buttons_hbox.setAlignment(Qt.AlignmentFlag.AlignCenter)
        buttons_hbox.setSpacing(10)

        self.ok_button = QPushButton("OK")
        self.ok_button.setFixedSize(100, 35)
        self.ok_button.clicked.connect(self.accept)
        buttons_hbox.addWidget(self.ok_button)

        self.main_layout.addLayout(buttons_hbox)

        self._set_icon(icon_type)

    def _set_icon(self, icon_type):
        if icon_type == "warning":
            self.icon_label.setStyleSheet("background-color: #FFC107; border-radius: 16px;")
            self.icon_label.setText("⚠")
            self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            self.icon_label.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
            self.icon_label.setStyleSheet(f"{self.icon_label.styleSheet()} color: white;")
        elif icon_type == "critical":
            self.icon_label.setStyleSheet("background-color: #F44336; border-radius: 16px;")
            self.icon_label.setText("✖")
            self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            self.icon_label.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
            self.icon_label.setStyleSheet(f"{self.icon_label.styleSheet()} color: white;")
        elif icon_type == "information":
            self.icon_label.setStyleSheet("background-color: #2196F3; border-radius: 16px;")
            self.icon_label.setText("ℹ")
            self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            self.icon_label.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
            self.icon_label.setStyleSheet(f"{self.icon_label.styleSheet()} color: white;")


    def _get_qss_style(self, icon_type):
        bg_color = "rgba(45, 45, 45, 0.9)"
        text_color = "white"
        button_bg = "#4CAF50"
        button_hover_bg = "#43A047"

        if icon_type == "warning":
            button_bg = "#FFC107"
            button_hover_bg = "#FFA000"
        elif icon_type == "critical":
            button_bg = "#F44336"
            button_hover_bg = "#D32F2F"
        
        return f"""
        CustomMessageBox {{
            background-color: {bg_color};
            border-radius: 20px;
            border: 1px solid rgba(100, 100, 100, 0.5);
        }}
        QLabel {{
            color: {text_color};
        }}
        QPushButton {{
            background-color: {button_bg};
            color: white;
            border-radius: 12px;
            font-size: 11pt;
            padding: 8px 15px;
            border: none;
        }}
        QPushButton:hover {{
            background-color: {button_hover_bg};
        }}
        """

    @staticmethod
    def show_message(parent=None, title="", message="", icon_type="information"):
        dialog = CustomMessageBox(parent, title, message, icon_type)
        return dialog.exec()