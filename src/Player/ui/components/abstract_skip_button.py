from PySide6.QtCore import QSize
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QMainWindow, QPushButton


class AbstractSkipButton(QPushButton):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Set sizes
        self.setIconSize(QSize(30,30))
        self.setFixedSize(QSize(53,53)) # 53 rounded up from 52.5
