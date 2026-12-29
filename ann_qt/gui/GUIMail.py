from ann_qt.gui.guibase import GuiBase, gestionnaire


class GUIMail(GuiBase):
    def __init__(self, gest: gestionnaire):
        super().__init__(gest, "Génération et correction de mail", "mail.ui")

    def _mainframe(self):
        # TODO
        pass
