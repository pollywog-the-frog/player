from PySide6.QtCore import QSize, Signal, Slot
from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QMainWindow, QPushButton, QWidget

from Player import paths
from Player.core.mpvstatus import MpvStatus
from Player.core.qtmpvstatus import QtMpvStatus


class PlayPauseButton(QPushButton):

    def __init__(self, main_window: QMainWindow, status: QtMpvStatus, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.main_window = main_window

        self._status = status
        self._status.playingChanged.connect(self.update_icon)


        self._play_icon = QIcon(str((paths.RESOURCES) / "svg/play.svg"))
        self._pause_icon = QIcon(str((paths.RESOURCES) / "svg/pause.svg"))
        self._replay_icon = QIcon(str((paths.RESOURCES) / "svg/arrow-path.svg"))

        self.setIcon(self._play_icon)
        self.setIconSize(QSize(40,40))
        self.setFixedSize(QSize(70,70))
        self.clicked.connect(main_window.controls.cycle_pause)


    @Slot(bool)
    def update_icon(self, playing) -> None:
        if playing:
            self.setIcon(self._pause_icon)
        else:
            if self.main_window.controls.stream.just_played_all:
                self.setIcon(self._replay_icon)
            else:
                self.setIcon(self._play_icon)
