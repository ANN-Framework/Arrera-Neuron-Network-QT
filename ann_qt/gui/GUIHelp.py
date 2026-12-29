from ann_qt.gui.guibase import GuiBase, gestionnaire


class GUIHelp(GuiBase):
    def __init__(self, gest: gestionnaire):
        super().__init__(gest, "Aide", "aide.ui")

    def _mainframe(self):
        # TODO
        pass

    def activeHelp(self, texte: str):
        # TODO
        self.active()
