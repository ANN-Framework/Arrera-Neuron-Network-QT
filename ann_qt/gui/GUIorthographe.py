from ann_qt.gui.guibase import GuiBase, gestionnaire


class GUIOrthographe(GuiBase):
    def __init__(self, gest: gestionnaire):
        super().__init__(gest, "Correcteur de texte", "orthographe.ui")

    def _mainframe(self):
        # TODO
        pass

    def setTexte(self, texte: str):
        # TODO
        pass
