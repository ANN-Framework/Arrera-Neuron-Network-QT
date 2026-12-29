from ann_qt.gui.codehelp.CCHguiBase import CCHguiBase, gestionnaire


class CHGithub(CCHguiBase):
    def __init__(self, gest: gestionnaire):
        super().__init__(gest, "Github", "github.ui")

    def _mainframe(self):
        # TODO
        pass
