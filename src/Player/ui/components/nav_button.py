from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QMainWindow, QPushButton, QStackedWidget, QWidget


class NavButton(QPushButton):
    def __init__(self, stack: QStackedWidget, main_window: QMainWindow, nav_to: str, icon: str, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.setFixedSize(44, 44)
        self.setIcon(QIcon(icon))
        self.clicked.connect(lambda: stack.setCurrentWidget(getattr(main_window, f"{nav_to}")))
        
