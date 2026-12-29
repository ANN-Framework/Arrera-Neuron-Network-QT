from ann_qt.gui.codehelp.CCHguiBase import CCHguiBase, gestionnaire


class CHGitGestion(CCHguiBase):
    def __init__(self, gest: gestionnaire):
        super().__init__(gest, "Gestion Git", "git_gestion.ui")

    def _mainframe(self):
        # TODO
        pass
