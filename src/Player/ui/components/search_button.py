from PySide6.QtWidgets import QMainWindow, QStackedWidget, QWidget

from Player import paths
from Player.ui.components.nav_button import NavButton


class SearchButton(NavButton):
    def __init__(self, stack: QStackedWidget, main_window: QMainWindow,  parent: QWidget | None = None):
        super().__init__(stack=stack, main_window=main_window, nav_to='ytsearch_page', icon=str((paths.RESOURCES) / "svg/magnifying-glass.svg"), parent=parent)
