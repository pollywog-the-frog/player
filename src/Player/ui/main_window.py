# AMDG

from mpv import MPV
from PySide6.QtCore import QPoint, QRect, Qt, Slot
from PySide6.QtGui import QResizeEvent
from PySide6.QtWidgets import QMainWindow, QStackedWidget, QVBoxLayout, QWidget

from Player.core.mpv_widgets import MpvControls
from Player.core.mpvstatus import MpvStatus
from Player.core.qtmpvstatus import QtMpvStatus
from Player.ui.components.display_frame import DisplayFrame
from Player.ui.components.nav_bar import NavBar
from Player.ui.pages.direct_url_page import DirectURLPage
from Player.ui.pages.home_page import HomePage
from Player.ui.pages.ytsearch_page import YTSearchPage


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        # Set window specs
        self.setWindowTitle("Player")
        self.resize(800, 600)

        # Set Focus policy
        self.setFocusPolicy(Qt.StrongFocus)

        # import locale and set for mpv
        import locale
        locale.setlocale(locale.LC_NUMERIC, 'C')

        # Initialize _player
        self._player = MPV(
            log_handler=print,
            loglevel='debug',
            hwdec='auto-safe',
            vo='libmpv',
        )

        # Define controls
        self.controls = MpvControls(mpv_instance=self._player)

        # Define status objects
        self.status = MpvStatus(instance=self._player)
        self.qtstatus = QtMpvStatus(mpv_instance=self._player, parent=self)

        # Define core widget arrangement
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # Define the v_layout
        self.v_layout = QVBoxLayout(central_widget)

        # Add the stack
        self.stack = QStackedWidget()

        # Define the NavBar
        self.nav_bar = NavBar(stack=self.stack, main_window=self, parent=self)

        # Define pages
        self.home_page = HomePage(stack=self.stack, main_window=self)
        self.ytsearch_page = YTSearchPage(stack=self.stack, main_window=self)
        self.direct_url_page = DirectURLPage(stack=self.stack, main_window=self)

        # Define display_frame
        self.display_frame = DisplayFrame(main_window=self, parent=self, mpv_instance=self._player)

        # Connect necessary Signals
        self.display_frame.doubleClicked.connect(self._handle_display_double_clicked)
        self.qtstatus.file_loadedChanged.connect(self.cycle_display_show)
        self.nav_bar.buttonClicked.connect(self._exit_display_fullwindow)

        # Add pages to stack
        self.stack.addWidget(self.home_page)
        self.stack.addWidget(self.ytsearch_page)
        self.stack.addWidget(self.direct_url_page)

        # Add widgets to v_layout
        self.v_layout.addWidget(self.stack)

        # Hide the display
        self.display_frame.hide()

        # Set stack to home_page
        self.stack.setCurrentWidget(self.home_page)

        # Throw nav_bar on top
        self.nav_bar.raise_()

    # Def func to cycle fullscreen
    @Slot()
    def _cycle_fullscreen(self):
        if self.isFullScreen():
            self.showNormal()
        else:
            self.showFullScreen()

    # Def func to cycle visiblity of display
    @Slot(bool)
    def cycle_display_show(self, val):
        if val:
            if self.display_frame.isHidden():
                self.display_frame.setGeometry(self.rect())
                self.display_frame.show()
                self.nav_bar.raise_()
            elif self.display_frame.isVisible():
                pass
        else:
            self.display_frame.hide()

    # Def func to cycle the display to/from fullwindow
    def _cycle_display_fullwindow(self):
        if self.display_frame.rect() == self.rect():
            self.display_frame.setGeometry(
                self.width() - self.display_frame.minimumWidth() - 7,
                self.height() - self.display_frame.minimumHeight() -7,
                self.display_frame.minimumWidth(),
                self.display_frame.minimumHeight(),
            )
        else:
            self.display_frame.setGeometry(self.rect())
            self.nav_bar.raise_()

    # Def a func that only exits the display from fullwindow view (not sure that this is necessary)
    @Slot()
    def _exit_display_fullwindow(self):
        if self.display_frame.isFullWindow():
            self._cycle_display_fullwindow()

    # Handle a double click event
    @Slot()
    def _handle_display_double_clicked(self) -> None:
        if self.display_frame.rect() != self.rect():
            self._cycle_display_fullwindow()
        elif self.display_frame.rect() == self.rect() and not self.isFullScreen():
            self.showFullScreen()
        elif self.display_frame.rect() == self.rect() and self.isFullScreen():
            self.showNormal()

    # Handle a key press event
    def keyPressEvent(self, event):
        print(f"\033[96m{event.key()}\033[0m")
        if self.isFullScreen() and event.key() == Qt.Key_Escape or not self.isFullScreen() and event.key() == Qt.Key_F:
            self._cycle_fullscreen()
        elif event.key() == Qt.Key_Space:
            self.controls.cycle_pause()
        elif event.key() == Qt.Key_Right:
            self.controls.seek(10)
        elif event.key() == Qt.Key_Left:
            self.controls.seek(-10)
        else:
            return super().keyPressEvent(event)

    # Handle resize events
    def resizeEvent(self, event: QResizeEvent):
        old_rect = QRect(QPoint(0, 0), event.oldSize())
        new_rect = QRect(QPoint(0, 0), event.size())
        print("\033[96m\nresizeEvent was called", f"{self.rect()}\n\033[0m")
        if self.display_frame.rect() == old_rect:
            print("\033[96m\nresizeEvent passed first condition\n\033[0m")
            self.display_frame.setGeometry(new_rect)
        elif self.display_frame.rect() != old_rect:
            print("\033[96m\nresizeEvent passed second condition\n\033[0m")
            self.display_frame.setGeometry(
                new_rect.width() - self.display_frame.minimumWidth() - 7,
                new_rect.height() - self.display_frame.minimumHeight() -7,
                self.display_frame.minimumWidth(),
                self.display_frame.minimumHeight(),
            )
        return super().resizeEvent(event)
