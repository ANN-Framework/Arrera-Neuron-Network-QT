from ann_qt.gui.guibase import GuiBase, gestionnaire


class GuiNews(GuiBase):
    def __init__(self, gest: gestionnaire):
        super().__init__(gest, "Actualités", "actualites.ui")

    def _mainframe(self):
        # TODO
        pass

    def active_all(self):
        # TODO
        self.active()

    def active_main(self):
        # TODO
        self.active()

    def active_tech(self):
        # TODO
        self.active()

    def active_culture(self):
        # TODO
        self.active()

    def active_sport(self):
        # TODO
        self.active()

    def active_science(self):
        # TODO
        self.active()
