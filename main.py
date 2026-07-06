import sys

from PySide6.QtWidgets import QApplication

from gui.splash import SplashScreen

from gui.main_window import StrikeWindow

from utils.logger import Logger

from utils.constants import *

def main():

    Logger.log(WELCOME_MESSAGE)

    app = QApplication(sys.argv)

    splash = SplashScreen()
    splash.show()

    window = StrikeWindow()

    splash.finish(window)

    window.show()

    sys.exit(app.exec())

if __name__ == "__main__":
    main()