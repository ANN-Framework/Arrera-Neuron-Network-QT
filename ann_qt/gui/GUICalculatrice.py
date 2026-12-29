from ann_qt.gui.guibase import GuiBase, gestionnaire


class GUICalculatrice(GuiBase):
    def __init__(self, gest: gestionnaire):
        super().__init__(gest, "Calculatrice", "calculatrice.ui")

    def _mainframe(self):
        # TODO
        pass

    def activeCalcule(self):
        # TODO
        self.active()

    def activePythagore(self):
        # TODO
        self.active()

    def activeComplex(self):
        # TODO
        self.active()
