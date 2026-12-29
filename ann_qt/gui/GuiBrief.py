from ann_qt.gui.guibase import GuiBase, gestionnaire


class guiBrief(GuiBase):
    def __init__(self, gest: gestionnaire):
        super().__init__(gest, "Brief", "brief.ui")

    def _mainframe(self):
        # TODO
        pass

    def view_morning(self):
        # TODO
        self.active()

    def view_afternoon(self):
        # TODO
        self.active()

    def view_evening(self):
        # TODO
        self.active()
