from ann_qt.gui.guibase import GuiBase, gestionnaire


class GuiTraducteur(GuiBase):
    def __init__(self, gest: gestionnaire):
        super().__init__(gest, "Traducteur", "traducteur.ui")

    def _mainframe(self):
        # TODO
        pass
