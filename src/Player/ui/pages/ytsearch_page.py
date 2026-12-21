from PySide6.QtWidgets import QMainWindow, QStackedWidget, QWidget


class YTSearchPage(QWidget):
    def __init__(self, stack: QStackedWidget, main_window: QMainWindow):
        super().__init__()

        self.stack = stack
        self.main_window = main_window
