from pathlib import Path
from arrera_qt import AToast
from brain.brain import ABrain
from config.confNeuron import confNeuron
from PySide6.QtWidgets import QApplication

from ann_qt import QtGuiManager, confQt
from ann_qt.gui.guibase import load_ui

UI_DIRECTORY = Path(__file__).resolve().parent / "ui"
ASSET_DIRECTORY = Path(__file__).resolve().parent.parent / "asset"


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

    def __create_neuron_config(self):
        ui = self.__ui
        return confNeuron(
            name="Opale",
            lang="fr",
            bute="developper un algo de ChatBot qui sera inclut dans SIX et Ryley",
            createur="Pauchet Baptiste",
            listFonction=["ouvrir une application", "aider sur les recherches de internet",
                          "donner la meteo", "faire un résumer des actualités"],
            moteurderecherche="google",
            etatService=int(ui.swicht_n_service.isChecked()),
            etatTime=int(ui.swicht_n_temps.isChecked()),
            etatOpen=int(ui.swicht_n_open.isChecked()),
            etatSearch=int(ui.swicht_n_recherche.isChecked()),
            etatChatbot=int(ui.swicht_n_chatbot.isChecked()),
            etatApi=int(ui.swicht_n_api.isChecked()),
            etatCodehelp=int(ui.swicht_n_codehelp.isChecked()),
            etatWork=int(ui.swicht_n_work.isChecked()),
            etatSocket=int(ui.swicht_n_socket.isChecked()),
            brief_enable=int(ui.swicht_n_brief.isChecked()),
            lienDoc="www.google.com",
            fichierLangue=ui.btn_segment.currentData(),
            fichierKeyword="keyword/",
            voiceAssistant=True,
        )

    def __launch(self):
        try:
            self.__brain = ABrain(config=self.__create_neuron_config())
            gest = self.__brain.getGestionnaire()
            gest.set_gui_manager(QtGuiManager(gest, confQt(asset=str(ASSET_DIRECTORY))))
        except Exception as e:
            print(f"Erreur au démarrage : {e}")
            AToast.showToast(self.__screen, "Impossible de démarrer l'assistant", AToast.Type.Danger)
            return

        QApplication.instance().aboutToQuit.connect(self.__brain.shutdown)
        print(self.__brain.boot())
