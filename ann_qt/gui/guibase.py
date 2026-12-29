from pathlib import Path

from PySide6.QtCore import QObject
from PySide6.QtGui import QIcon
from PySide6.QtUiTools import loadUiType

from ann_qt.confQt import confQt
from gestionnaire.gestion import gestionnaire

UI_DIRECTORY = Path(__file__).resolve().parent.parent / "ui"


def load_ui(ui_file: Path, parent=None):
    """Crée la fenêtre décrite par un .ui. Renvoie (fenêtre, accès aux widgets par leur nom)."""
    ui_class, base_class = loadUiType(str(ui_file))
    screen = base_class(parent)
    ui = ui_class()
    ui.setupUi(screen)
    return screen, ui


class GuiBase(QObject):
    """
    Classe de base des fenêtres : charge un fichier de ann_qt/ui et l'affiche.

    Après active(), self._screen est la fenêtre et self._ui donne accès aux widgets du .ui
    par leur nom (self._ui.btnTraduire...).
    """

    _global_conf_qt = confQt()

    def __init__(self, gest: gestionnaire, name: str, ui_file: str):
        """ui_file : chemin relatif à ann_qt/ui, par exemple "codehelp/github.ui"."""
        super().__init__()
        self._gestionnaire = gest
        self._titleGUI = f"{gest.getName()} : {name}"
        self.__ui_file = UI_DIRECTORY / ui_file
        self._light_asset_directory = self._global_conf_qt.asset + "light/"
        self._dark_asset_directory = self._global_conf_qt.asset + "dark/"
        self._screen = None
        self._ui = None

    @classmethod
    def set_global_conf(cls, conf: confQt):
        """À appeler avant de créer les fenêtres (QtGuiManager s'en charge)."""
        GuiBase._global_conf_qt = conf

    def _mainframe(self):
        """Remplit la fenêtre et connecte ses boutons. Appelée une seule fois, à la création."""
        raise NotImplementedError

    def active(self):
        """Affiche la fenêtre, ou la remet au premier plan si elle existe déjà."""
        if self._screen is None:
            self._screen, self._ui = load_ui(self.__ui_file)
            self._screen.setWindowTitle(self._titleGUI)
            if self._global_conf_qt.icon:
                self._screen.setWindowIcon(QIcon(self._global_conf_qt.icon))
            self._mainframe()

        self._screen.show()
        self._screen.raise_()
        self._screen.activateWindow()
