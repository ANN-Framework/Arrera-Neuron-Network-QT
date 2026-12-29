from ann_qt.gui.guibase import GuiBase, gestionnaire


class GUIAgenda(GuiBase):
    def __init__(self, gest: gestionnaire):
        super().__init__(gest, "Agenda", "agenda.ui")

    def _mainframe(self):
        # TODO
        pass

    def activeAdd(self):
        # TODO
        self.active()

    def activeDel(self):
        # TODO
        self.active()
