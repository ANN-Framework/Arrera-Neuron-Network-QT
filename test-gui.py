"""Lance les fenêtres une par une, sans l'assistant : python test-gui.py"""

import sys

from arrera_qt import APushButton, Arrera_Theme
from config.confNeuron import confNeuron
from gestionnaire.gestion import gestionnaire
from PySide6.QtWidgets import QApplication, QGridLayout, QWidget

from ann_qt import QtGuiManager, confQt

conf = confNeuron(name="Opale",
                  lang="fr",
                  bute="Tester les interfaces graphiques",
                  createur="Pauchet Baptiste",
                  listFonction=[],
                  moteurderecherche="google",
                  etatService=1,
                  etatTime=1,
                  etatOpen=1,
                  etatSearch=1,
                  etatChatbot=1,
                  etatApi=1,
                  etatCodehelp=1,
                  etatWork=1,
                  etatSocket=0,
                  lienDoc="www.google.com",
                  fichierLangue="language/vouvoiment/",
                  fichierKeyword="keyword/",
                  voiceAssistant=True)

app = QApplication(sys.argv)
Arrera_Theme(app)
gest = gestionnaire(conf)
gest.set_gui_manager(QtGuiManager(gest, confQt()))
gest_gui = gest.getGestGUI()


def launch(name, parms=None):
    return gest_gui.setGUIActive(name, parms) and gest_gui.launch_gui()


# Interfaces à tester et leurs fonctions de lancement
gui_to_test = {
    "Agenda": gest_gui.activeAgenda,
    "Tâches": gest_gui.activeTache,
    "Aide": lambda: gest_gui.activeHelp("Texte d'aide de test"),
    "Calculatrice": lambda: launch("calculatrice_normal"),
    "Calculatrice Pythagore": lambda: launch("calculatrice_pythagore"),
    "Calculatrice Complex": lambda: launch("calculatrice_complex"),
    "Orthographe": lambda: launch("orthographe", "Ceci est un texte de test."),
    "Arrera Download": lambda: launch("arrera_download"),
    "Horloge": lambda: launch("horloge"),
    "Lecture": lambda: launch("lecture"),
    "Mail": gest_gui.activeMail,
    "Arrera Work": lambda: launch("work"),
    "Traducteur": lambda: launch("traducteur"),
    "Color Select": lambda: launch("GUIColorSelector"),
    "Github": lambda: launch("GUIGithubGestion"),
    "Librairy": lambda: launch("GUILibrairy"),
    "Git Gestion": lambda: launch("GUIGitGestion"),
    "Morning Brief": gest_gui.active_morning_brief,
    "Afternoon Brief": gest_gui.active_afternoon_brief,
    "Evening Brief": gest_gui.active_evening_brief,
    "actu_all": gest_gui.active_actu_all,
    "actu_main": gest_gui.active_actu_main,
    "actu_tech": gest_gui.active_actu_tech,
    "actu_culture": gest_gui.active_actu_culture,
    "actu_sport": gest_gui.active_actu_sport,
    "actu_science": gest_gui.active_actu_science,
}

COLUMNS = 3

window = QWidget()
window.setWindowTitle("Test des interfaces graphiques")
window.resize(800, 600)
layout = QGridLayout(window)
for i, (name, action) in enumerate(gui_to_test.items()):
    button = APushButton(name)
    # Le lambda ignore l'argument envoyé par clicked
    button.clicked.connect(lambda _checked, action=action: action())
    layout.addWidget(button, i // COLUMNS, i % COLUMNS)
window.show()

sys.exit(app.exec())
