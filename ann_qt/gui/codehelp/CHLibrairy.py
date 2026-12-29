from ann_qt.gui.codehelp.CCHguiBase import CCHguiBase, gestionnaire


class CHLibrairy(CCHguiBase):
    def __init__(self, gest: gestionnaire):
        super().__init__(gest, "Librairie", "librairie.ui")

    def _mainframe(self):
        # TODO
        pass
