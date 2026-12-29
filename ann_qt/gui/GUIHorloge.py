from ann_qt.gui.guibase import GuiBase, gestionnaire


class GUIHorloge(GuiBase):
    def __init__(self, gest: gestionnaire):
        super().__init__(gest, "Horloge", "horloge.ui")

    def _mainframe(self):
        # TODO
        pass

    def activeMinuteur(self):
        # TODO
        self.active()

    def activeChrono(self):
        # TODO
        self.active()
