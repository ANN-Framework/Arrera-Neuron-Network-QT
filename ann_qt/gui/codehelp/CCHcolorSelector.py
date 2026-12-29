from ann_qt.gui.codehelp.CCHguiBase import CCHguiBase, gestionnaire


class CCHcolorSelector(CCHguiBase):
    def __init__(self, gest: gestionnaire):
        super().__init__(gest, "Sélecteur de couleur", "color_selector.ui")

    def _mainframe(self):
        # TODO
        pass
