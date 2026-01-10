# src/gui/style/widgets.py

from math import sin, cos
from PySide6.QtWidgets import QProgressBar, QPushButton, QLabel
from PySide6.QtCore import Qt, QSize, QTimer
from PySide6.QtGui import QPainter, QBrush, QFont, QMovie

from .theme_manager import AppStyle 

class RoundProgressBar(QProgressBar):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.setTextVisible(True)
        self.setMinimumHeight(24)
        self.setMaximumHeight(24)
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)

    def paintEvent(self, event):
        painter = QPainter(self)
        rect = self.rect()
        radius = rect.height() / 2
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        
        painter.setBrush(QBrush(self.palette().color(self.backgroundRole())))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.drawRoundedRect(rect, radius, radius)

        if self.maximum() - self.minimum() > 0:
            progress_width = int(rect.width() * (self.value() - self.minimum()) / (self.maximum() - self.minimum()))
            if progress_width > 0:
                fill_rect = rect.adjusted(0, 0, -(rect.width() - progress_width), 0)
                painter.setBrush(QBrush(self.palette().color(self.foregroundRole())))
                painter.drawRoundedRect(fill_rect, radius, radius)

        painter.setPen(self.palette().color(self.foregroundRole()))
        painter.drawText(rect, Qt.AlignmentFlag.AlignCenter, self.text())

class ToggleButton(QPushButton):
    def __init__(self, text, parent=None):
        super().__init__(text, parent)
        self.setCheckable(True)
        self.setMinimumHeight(36)
        self.setFont(QFont("Segoe UI", 11))

    def apply_style(self, is_light):
        self.setStyleSheet(AppStyle.get_main_button(is_light))

class AnimatedBackground(QLabel):
    def __init__(self, parent, width=1674, height=1200, win_w=620, win_h=580):
        super().__init__(parent)
        self.gif_width = width
        self.gif_height = height
        self.win_width = win_w
        self.win_height = win_h
        self.current_x = 0
        self.current_y = 0
        self.camera_step = 0
        self.setGeometry(0, 0, self.gif_width, self.gif_height)
        
        self.movie_obj = None
        self.timer = QTimer()
        self.timer.timeout.connect(self._move_camera)
        self.timer.start(30)

    def load_gif(self, is_light):
        gif_path = "assets/gifs/white.gif" if is_light else "assets/gifs/black.gif"

        if self.movie_obj:
            self.movie_obj.stop()
        
        self.movie_obj = QMovie(gif_path)
        self.movie_obj.setScaledSize(QSize(self.gif_width, self.gif_height))
        self.setMovie(self.movie_obj)
        self.movie_obj.start()
        self.lower()

    def _move_camera(self):
        radius_x = (self.gif_width - self.win_width) / 2
        radius_y = (self.gif_height - self.win_height) / 2
        center_x = -radius_x
        center_y = -radius_y

        self.camera_step += 0.01
        x = center_x + radius_x * cos(self.camera_step)
        y = center_y + radius_y * sin(self.camera_step)

        self.current_x = int(x)
        self.current_y = int(y)
        self.move(self.current_x, self.current_y)