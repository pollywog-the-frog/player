# AMDG

# Trick mpv into loading my so
import ctypes.util
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent.parent.resolve().absolute()
LIBMPV = BASE_DIR / "lib/linux-x86/libmpv.so.2"

_original_find_library = ctypes.util.find_library

def _find_library(name):
    if name == "mpv":
        return LIBMPV
    return _original_find_library(name)

ctypes.util.find_library = _find_library

import sys

from PySide6.QtGui import QSurfaceFormat
from PySide6.QtWidgets import QApplication

from Player import paths
from Player.ui.main_window import MainWindow


def main():
    # Define Surface format for openGL use
    fmt = QSurfaceFormat()
    fmt.setRenderableType(QSurfaceFormat.OpenGL)
    fmt.setVersion(3, 3)
    fmt.setProfile(QSurfaceFormat.CoreProfile)
    fmt.setDepthBufferSize(24)
    fmt.setStencilBufferSize(8)
    QSurfaceFormat.setDefaultFormat(fmt.defaultFormat())

    # Set application
    app = QApplication(sys.argv)

    # Define, open, and read the style sheet
    sheet = paths.RESOURCES / "styles/main.qss"
    with sheet.open('r') as _style:
        app.setStyleSheet(_style.read())

    # Define window and show
    win = MainWindow()
    win.show()

    # Exit
    sys.exit(app.exec())

if __name__ == "__main__":
	main()
