from ann_qt.gui.guibase import GuiBase, gestionnaire


class GUIBaseTache(GuiBase):
    """Fenêtre commune aux tâches de l'utilisateur et aux tâches d'un projet."""

    def __init__(self, gest: gestionnaire, name: str, fncTask):
        super().__init__(gest, name, "tache.ui")
        self._fnctask = fncTask

    def _mainframe(self):
        # TODO
        pass

    def activeAdd(self):
        # TODO
        self.active()

    def activeDel(self):
        # TODO
        self.active()

    def activeFinish(self):
        # TODO
        self.active()
