from ann_qt.gui.GUIBaseTache import GUIBaseTache, gestionnaire


class GUITache(GUIBaseTache):
    def __init__(self, gest: gestionnaire):
        super().__init__(gest, "Tâches", gest.getGestFNC().getFNCTask())
