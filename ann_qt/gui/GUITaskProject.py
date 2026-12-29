from ann_qt.gui.GUIBaseTache import GUIBaseTache, gestionnaire


class GUITaskProject(GUIBaseTache):
    def __init__(self, gest: gestionnaire, nameProject: str, fncTask):
        super().__init__(gest, f"{nameProject} tâches", fncTask)
