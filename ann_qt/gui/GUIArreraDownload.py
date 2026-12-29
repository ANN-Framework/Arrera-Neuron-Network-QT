from ann_qt.gui.guibase import GuiBase, gestionnaire


class GUIArreraDownload(GuiBase):
    def __init__(self, gest: gestionnaire):
        super().__init__(gest, "Arrera Download", "arrera_download.ui")

    def _mainframe(self):
        # TODO
        pass
