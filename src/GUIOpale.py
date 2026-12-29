from pathlib import Path

from ann_qt.gui.guibase import load_ui

UI_DIRECTORY = Path(__file__).resolve().parent / "ui"


class GUIOpale:
    def __init__(self):
        self.__screen = None
        self.__ui = None

    def active(self):
        # TODO : ouvrir ensuite opale_assistant.ui, puis opale_ouvert.ui
        self.__screen, self.__ui = load_ui(UI_DIRECTORY / "opale_configuration.ui")
        self.__screen.show()
