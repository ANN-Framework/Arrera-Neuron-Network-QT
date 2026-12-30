import os
from datetime import datetime
from pathlib import Path
from brain.brain import ABrain
from config.confNeuron import confNeuron
from PySide6.QtWidgets import QApplication, QMessageBox
from arrera_qt import AChatBubble, AToast
from PySide6.QtCore import QThread, QTimer
from ann_qt import QtGuiManager, confQt
from ann_qt.gui.guibase import load_ui

UI_DIRECTORY = Path(__file__).resolve().parent / "ui"
ASSET_DIRECTORY = Path(__file__).resolve().parent.parent / "asset"

class Reflexion(QThread):
    """Fait réfléchir Opale sans bloquer la fenêtre."""

    def __init__(self, brain, message):
        super().__init__()
        self.__brain = brain
        self.__message = message

    def run(self):
        self.__brain.neuron(self.__message)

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
        segment.addSegment("Vouvoiement", data="language/vouvoiment/")
        segment.addSegment("Tutoiement", data="language/tutoiment/")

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
            accueil = self.__brain.boot()
        except Exception as e:
            print(f"Erreur au démarrage : {e}")
            AToast.showToast(self.__screen, "Impossible de démarrer l'assistant", AToast.Type.Danger)
            return

        self.__thread = None
        self.__arrete = False
        self.__fermeture = False
        self.__log = ""
        app = QApplication.instance()
        app.setQuitOnLastWindowClosed(False)  # on pose d'abord la question du log
        app.lastWindowClosed.connect(self.__quit)

        self.__chat_screen, self.__chat_ui = load_ui(UI_DIRECTORY / "opale_assistant.ui")
        self.__chat_ui.opale_chat_input.sendRequested.connect(self.__send)
        self.__chat_ui.view_chat_opale.addMessage(accueil, AChatBubble.Sender.Assistant, "Opale")

        self.__open_screen, self.__open_ui = load_ui(UI_DIRECTORY / "opale_ouvert.ui", self.__chat_screen)
        self.__chat_ui.btn_open.clicked.connect(self.__show_open)

        self.__chat_screen.show()
        self.__screen.close()

    def __send(self, texte):
        chat = self.__chat_ui.view_chat_opale
        chat.addMessage(texte, AChatBubble.Sender.User, "Vous")
        self.__bulle = chat.addMessage("", AChatBubble.Sender.Assistant, "Opale")
        self.__chat_ui.opale_chat_input.setEnabled(False)

        self.__message = texte
        self.__thread = Reflexion(self.__brain, texte)
        self.__thread.finished.connect(self.__answer)
        self.__thread.start()

    def __answer(self):
        valeur = self.__brain.getValeurSortie()
        sortie = self.__brain.getListSortie()
        reponse = sortie[0] if sortie else "Je n'ai pas réussi à répondre."
        self.__bulle.setText(reponse)
        self.__chat_ui.l_nb_out_neuron.setText(f"Valeur de sortie : {valeur}")
        self.__chat_ui.opale_chat_input.setEnabled(True)
        self.__add_log(valeur, reponse, self.__message)

        if valeur == 15:  # Opale s'est déjà arrêtée toute seule
            self.__arrete = True
            self.__chat_ui.opale_chat_input.setEnabled(False)
            QTimer.singleShot(2000, self.__quit)  # le temps de lire l'au revoir

    def __quit(self):
        if self.__fermeture:  # déjà en train de quitter
            return
        self.__fermeture = True

        if self.__thread is not None:
            self.__thread.wait()  # laisse finir la réponse en cours
            self.__answer()  # et la note dans le log

        if self.__log:
            choix = QMessageBox.question(None, "Fermeture", "Enregistrer le log avant de quitter ?")
            if choix == QMessageBox.StandardButton.Yes:
                self.__save_log()
        if not self.__arrete:
            self.__brain.shutdown()
        QApplication.quit()

    def __add_log(self, valeur, reponse, message):
        self.__log += f"{message} -> {valeur} : {reponse}\n"

    def __save_log(self):
        dossier = Path.home()
        if os.name == "nt":  # Windows
            dossier = dossier / "AppData" / "Roaming"
        dossier = dossier / "log_assistant"
        fichier = dossier / f"log_{datetime.now():%d-%m-%Y-%H-%M}.txt"
        try:
            dossier.mkdir(parents=True, exist_ok=True)
            fichier.write_text(self.__log, encoding="utf-8")
            print(f"Log enregistré : {fichier}")
        except OSError as e:
            print(f"Erreur lors de la sauvegarde du log : {e}")

    def __show_open(self):
        self.__update_open()
        self.__open_screen.show()
        self.__open_screen.raise_()  # la remet devant si elle est déjà ouverte

    def __update_open(self):
        self.__set_open_color(self.__open_ui.l_word, self.__brain.getWord())
        self.__set_open_color(self.__open_ui.l_tableur, self.__brain.getTableur())
        self.__set_open_color(self.__open_ui.l_projet, self.__brain.getProject())

    def __set_open_color(self, label, ouvert):
        label.setStyleSheet("color: #2ecc71;" if ouvert else "")
