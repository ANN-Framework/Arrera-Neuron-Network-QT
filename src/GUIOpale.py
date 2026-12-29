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

        self.__ui.swicht_n_service.setChecked(True)
        self.__ui.swicht_n_open.setChecked(True)
        self.__ui.swicht_n_chatbot.setChecked(True)
        self.__ui.swicht_n_codehelp.setChecked(True)
        self.__ui.swicht_n_socket.setChecked(True)
        self.__ui.swicht_n_temps.setChecked(True)
        self.__ui.swicht_n_recherche.setChecked(True)
        self.__ui.swicht_n_api.setChecked(True)
        self.__ui.swicht_n_work.setChecked(True)
        self.__ui.swicht_n_brief.setChecked(True)

        segment = self.__ui.btn_segment
        segment.addSegment("Vouvoiement", data="vous")
        segment.addSegment("Tutoiment", data="tu")

        self.__ui.btn_launch.clicked.connect(self.__launch)

        self.__screen.show()

    def __launch(self):
        print("Launching")
