import traceback
from functools import partial
from typing import Callable

from gestionnaire.IGestGui import IGestGui
from PySide6.QtCore import QObject, QThread, Signal, Slot

from ann_qt.confQt import confQt
from ann_qt.gui.guibase import GuiBase


class _MainThread(QObject):
    """Exécute les actions dans le thread de l'interface : ann-core appelle les GUI depuis le sien."""

    __requested = Signal(object)

    def __init__(self):
        super().__init__()
        self.__requested.connect(self.__execute)

    def run(self, action: Callable):
        if QThread.currentThread() == self.thread():
            action()
        else:
            self.__requested.emit(action)

    @Slot(object)
    def __execute(self, action: Callable):
        action()


class QtGuiManager(IGestGui):
    """
    Gestionnaire GUI Qt pour ann-core. À créer dans le thread principal, après la QApplication :

        gest.set_gui_manager(QtGuiManager(gest, confQt()))
    """

    def __init__(self, gest, conf_qt: confQt):
        self.__gest = gest
        self.__main_thread = _MainThread()
        self.__name_gui = None
        self.__parms = None
        self.__textOut = None
        self.__prompt = ""
        # nom de la GUI -> (ouverture, ce que l'IA annonce à l'utilisateur)
        self.__actions: dict[str, tuple[Callable, str]] = {}

        GuiBase.set_global_conf(conf_qt)
        conf = gest.getConfigFile()

        from ann_qt.gui.GUIHelp import GUIHelp
        self.__guiHelp = GUIHelp(gest)

        self.__guiAgenda = None
        self.__guiTache = None
        self.__guiBrief = None
        self.__guiNews = None
        self.__guiMail = None
        self.__guiWork = None
        self.__guiOrthographe = None

        if conf.etatTime == 1:
            self.__load_time()
        if conf.etatApi == 1:
            self.__load_api()
        if conf.etatWork == 1:
            self.__load_work()
        if conf.etatService == 1:
            self.__load_service()
        if conf.etatOpen == 1:
            self.__load_open()
        if conf.etatCodehelp == 1:
            self.__load_codehelp()

    # Chargement des GUI selon les neurones actifs

    def __load_time(self):
        from ann_qt.gui.GUIAgenda import GUIAgenda
        from ann_qt.gui.GUIHorloge import GUIHorloge
        from ann_qt.gui.GUITache import GUITache

        self.__guiAgenda = GUIAgenda(self.__gest)
        self.__guiTache = GUITache(self.__gest)
        horloge = GUIHorloge(self.__gest)

        self.__actions.update({
            "agenda": (self.__guiAgenda.active, "l'agenda est maintenant ouvert"),
            "horloge": (horloge.active, "l'horloge est maintenant ouverte"),
            "minuteur": (horloge.activeMinuteur, "l'interface du minuteur est ouverte"),
            "chrono": (horloge.activeChrono, "l'interface du chronomètre est ouverte"),
            "tache": (self.__guiTache.active, "son gestionnaire de tâches est ouvert"),
        })
        self.__add_prompt("agenda, horloge, minuteur, chrono, tache")

    def __load_api(self):
        from ann_qt.gui.GuiBrief import guiBrief
        from ann_qt.gui.GuiNews import GuiNews
        from ann_qt.gui.GUITraducteur import GuiTraducteur

        self.__guiBrief = guiBrief(self.__gest)
        self.__guiNews = GuiNews(self.__gest)

        self.__actions.update({
            "traducteur": (GuiTraducteur(self.__gest).active, "le traducteur est ouvert"),
            "actu_all": (self.__guiNews.active_all, "l'interface des actualités (toutes les catégories) est ouverte"),
            "actu_main": (self.__guiNews.active_main, "l'interface des actualités généralistes est ouverte"),
            "actu_tech": (self.__guiNews.active_tech,
                          "l'interface des actualités sur les nouvelles technologies est ouverte"),
            "actu_culture": (self.__guiNews.active_culture, "l'interface des actualités culturelles est ouverte"),
            "actu_sport": (self.__guiNews.active_sport, "l'interface des actualités sportives est ouverte"),
            "actu_science": (self.__guiNews.active_science, "l'interface des actualités scientifiques est ouverte"),
            "morning_brief": (self.__guiBrief.view_morning, "son brief du matin est prêt et affiché"),
            "afternoon_brief": (self.__guiBrief.view_afternoon, "son brief de l'après-midi est prêt et affiché"),
            "evening_brief": (self.__guiBrief.view_evening, "son brief de la soirée est prêt et affiché"),
        })
        self.__add_prompt("traducteur, actu_all, actu_main, actu_tech, actu_culture, actu_sport, actu_science, "
                          "morning_brief, afternoon_brief, evening_brief")

    def __load_work(self):
        from ann_qt.gui.GUIArreraWork import GUIWork

        self.__guiWork = GUIWork(self.__gest)
        self.__actions.update({
            "work": (self.__guiWork.activeAcceuil, "l'interface d'Arrera Work est ouverte"),
            "tache_projet": (self.__guiWork.open_task_projet, "les tâches de son projet sont ouvertes"),
        })
        self.__add_prompt("work, tache_projet")

    def __load_service(self):
        from ann_qt.gui.GUICalculatrice import GUICalculatrice
        from ann_qt.gui.GUILecture import GUILecture
        from ann_qt.gui.GUIMail import GUIMail
        from ann_qt.gui.GUIorthographe import GUIOrthographe

        calculatrice = GUICalculatrice(self.__gest)
        self.__guiOrthographe = GUIOrthographe(self.__gest)
        self.__guiMail = GUIMail(self.__gest)

        self.__actions.update({
            "calculatrice_normal": (calculatrice.activeCalcule, "la calculatrice est ouverte"),
            "calculatrice_pythagore": (calculatrice.activePythagore, "la calculatrice en mode pythagore est ouverte"),
            "calculatrice_complex": (calculatrice.activeComplex, "la calculatrice en mode complexe est ouverte"),
            "orthographe": (self.__open_orthographe, "le correcteur orthographique est ouvert avec son texte"),
            "lecture": (GUILecture(self.__gest).active, "l'interface de lecture est ouverte"),
            "mail": (self.__guiMail.active, "l'interface de mail est ouverte"),
        })
        self.__add_prompt("calculatrice_normal, calculatrice_pythagore, calculatrice_complex, "
                          'orthographe(texte="texte"), lecture, mail', args='"texte"')

    def __load_open(self):
        from ann_qt.gui.GUIArreraDownload import GUIArreraDownload

        self.__actions["arrera_download"] = (GUIArreraDownload(self.__gest).active,
                                             "l'application Arrera Download est ouverte")
        self.__add_prompt("arrera_download")

    def __load_codehelp(self):
        from ann_qt.gui.codehelp.CCHcolorSelector import CCHcolorSelector
        from ann_qt.gui.codehelp.CHGitGestion import CHGitGestion
        from ann_qt.gui.codehelp.CHGithub import CHGithub
        from ann_qt.gui.codehelp.CHLibrairy import CHLibrairy

        self.__actions.update({
            "GUIColorSelector": (CCHcolorSelector(self.__gest).active, "le sélecteur de couleurs est ouvert"),
            "GUIGithubGestion": (CHGithub(self.__gest).active, "le gestionnaire GitHub est ouvert"),
            "GUILibrairy": (CHLibrairy(self.__gest).active, "la librairie CodeHelp est ouverte"),
            "GUIGitGestion": (CHGitGestion(self.__gest).active, "l'interface de gestion Git est ouverte"),
        })

    def __add_prompt(self, names: str, args: str = '""'):
        self.__prompt += f'\n- "gui": Args ["nom_gui", {args}]. nom_gui: {names}.\n'

    # Interface utilisée par ann-core

    def is_gui_available(self) -> bool:
        return True

    def get_prompt(self) -> str:
        return self.__prompt

    def setGUIActive(self, gui: str, parms=None) -> bool:
        if gui != "aide" and gui not in self.__actions:
            return False
        self.__name_gui = gui
        self.__parms = parms
        return True

    def launch_gui(self) -> bool:
        if self.__name_gui is None:
            return False

        if self.__name_gui == "aide":
            # parms : [texte à afficher, réponse de l'assistant]
            texte, self.__textOut = self.__parms
            return self.activeHelp(texte)

        action, announce = self.__actions[self.__name_gui]
        if self.__name_gui == "orthographe":
            action = partial(action, self.__parms)

        if self.__can_open(self.__name_gui) and self.__try_open(action):
            self.__textOut = self.__ask_ia(f"Annonce à l'utilisateur que {announce}.")
            return True

        self.__textOut = self.__ask_ia(
            f"Informe l'utilisateur qu'il est impossible d'ouvrir l'interface demandée ({self.__name_gui}).")
        return False

    def __try_open(self, action: Callable) -> bool:
        try:
            self.__main_thread.run(action)
            return True
        except Exception:
            traceback.print_exc()
            return False

    def textOut(self) -> str:
        return self.__textOut

    def __can_open(self, name: str) -> bool:
        fnc = self.__gest.getGestFNC()
        if name == "orthographe":
            return bool(self.__parms) and fnc.getFNCOrthographe().getToolLaunched()
        if name == "tache_projet":
            return fnc.getFNCWork().getEtatProject()
        return True

    def __open_orthographe(self, texte: str):
        self.__guiOrthographe.active()
        self.__guiOrthographe.setTexte(texte)

    def __ask_ia(self, instruction: str) -> str:
        return self.__gest.getGestIA().generate_final_response("", instruction)

    def __open(self, gui, method: str, *args) -> bool:
        """Ouvre une GUI, ou renvoie False si son neurone est désactivé."""
        if gui is None:
            return False
        self.__main_thread.run(lambda: getattr(gui, method)(*args))
        return True

    def activeAgenda(self) -> bool:
        return self.__open(self.__guiAgenda, "active")

    def activeTache(self) -> bool:
        return self.__open(self.__guiTache, "active")

    def activeHelp(self, texte: str) -> bool:
        return self.__open(self.__guiHelp, "activeHelp", texte)

    def activeMail(self) -> bool:
        return self.__open(self.__guiMail, "active")

    def active_morning_brief(self) -> bool:
        return self.__open(self.__guiBrief, "view_morning")

    def active_afternoon_brief(self) -> bool:
        return self.__open(self.__guiBrief, "view_afternoon")

    def active_evening_brief(self) -> bool:
        return self.__open(self.__guiBrief, "view_evening")

    def active_actu_all(self) -> bool:
        return self.__open(self.__guiNews, "active_all")

    def active_actu_main(self) -> bool:
        return self.__open(self.__guiNews, "active_main")

    def active_actu_tech(self) -> bool:
        return self.__open(self.__guiNews, "active_tech")

    def active_actu_culture(self) -> bool:
        return self.__open(self.__guiNews, "active_culture")

    def active_actu_sport(self) -> bool:
        return self.__open(self.__guiNews, "active_sport")

    def active_actu_science(self) -> bool:
        return self.__open(self.__guiNews, "active_science")
