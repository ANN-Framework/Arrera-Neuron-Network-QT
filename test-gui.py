"""Lance les fenêtres une par une, sans l'assistant : python test-gui.py"""

import sys

from arrera_qt import APushButton, Arrera_Theme
from config.confNeuron import confNeuron
from gestionnaire.gestion import gestionnaire
from PySide6.QtWidgets import QApplication, QGridLayout, QWidget

from ann_qt.gui.codehelp.CCHcolorSelector import CCHcolorSelector
from ann_qt.gui.codehelp.CHGitGestion import CHGitGestion
from ann_qt.gui.codehelp.CHGithub import CHGithub
from ann_qt.gui.codehelp.CHLibrairy import CHLibrairy
from ann_qt.gui.GUIAgenda import GUIAgenda
from ann_qt.gui.GUIArreraDownload import GUIArreraDownload
from ann_qt.gui.GUIArreraWork import GUIWork
from ann_qt.gui.GUICalculatrice import GUICalculatrice
from ann_qt.gui.GuiBrief import guiBrief
from ann_qt.gui.GUIHelp import GUIHelp
from ann_qt.gui.GUIHorloge import GUIHorloge
from ann_qt.gui.GUILecture import GUILecture
from ann_qt.gui.GUIMail import GUIMail
from ann_qt.gui.GuiNews import GuiNews
from ann_qt.gui.GUIorthographe import GUIOrthographe
from ann_qt.gui.GUITache import GUITache
from ann_qt.gui.GUITraducteur import GuiTraducteur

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

calculatrice = GUICalculatrice(gest)
orthographe = GUIOrthographe(gest)
aide = GUIHelp(gest)
brief = guiBrief(gest)
news = GuiNews(gest)


def active_orthographe():
    orthographe.active()
    orthographe.setTexte("Ceci est un texte de test.")


# Interfaces à tester et leurs fonctions de lancement
gui_to_test = {
    "Agenda": GUIAgenda(gest).active,
    "Tâches": GUITache(gest).active,
    "Aide": lambda: aide.activeHelp("Texte d'aide de test"),
    "Calculatrice": calculatrice.activeCalcule,
    "Calculatrice Pythagore": calculatrice.activePythagore,
    "Calculatrice Complex": calculatrice.activeComplex,
    "Orthographe": active_orthographe,
    "Arrera Download": GUIArreraDownload(gest).active,
    "Horloge": GUIHorloge(gest).active,
    "Lecture": GUILecture(gest).active,
    "Mail": GUIMail(gest).active,
    "Arrera Work": GUIWork(gest).activeAcceuil,
    "Traducteur": GuiTraducteur(gest).active,
    "Color Select": CCHcolorSelector(gest).active,
    "Github": CHGithub(gest).active,
    "Librairy": CHLibrairy(gest).active,
    "Git Gestion": CHGitGestion(gest).active,
    "Morning Brief": brief.view_morning,
    "Afternoon Brief": brief.view_afternoon,
    "Evening Brief": brief.view_evening,
    "actu_all": news.active_all,
    "actu_main": news.active_main,
    "actu_tech": news.active_tech,
    "actu_culture": news.active_culture,
    "actu_sport": news.active_sport,
    "actu_science": news.active_science,
}

COLUMNS = 3

window = QWidget()
window.setWindowTitle("Test des interfaces graphiques")
window.resize(800, 600)
layout = QGridLayout(window)
for i, (name, action) in enumerate(gui_to_test.items()):
    button = APushButton(name)
    # Le lambda garde action (donc la fenêtre) en vie et ignore l'argument de clicked
    button.clicked.connect(lambda _checked, action=action: action())
    layout.addWidget(button, i // COLUMNS, i % COLUMNS)
window.show()

sys.exit(app.exec())
