from ann_qt.gui.guibase import GuiBase, gestionnaire


class GUILecture(GuiBase):
    def __init__(self, gest: gestionnaire):
        super().__init__(gest, "Lecture", "lecture.ui")

    def _mainframe(self):
        # TODO
        pass
