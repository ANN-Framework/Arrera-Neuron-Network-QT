from ann_qt.gui.guibase import GuiBase, gestionnaire


class GUIWork(GuiBase):
    def __init__(self, gest: gestionnaire):
        super().__init__(gest, "Work", "work.ui")

    def _mainframe(self):
        # TODO
        pass

    def activeAcceuil(self):
        # TODO
        self.active()

    def activeProjet(self):
        # TODO
        self.active()

    def activeTableur(self):
        # TODO
        self.active()

    def activeWord(self):
        # TODO
        self.active()

    def open_task_projet(self):
        # TODO
        self.active()

    # Pour ouvrir un dialogue (work_creer_projet.ui, work_type_projet.ui, work_creer_fichier.ui) :
    # dialog, ui = load_ui(UI_DIRECTORY / "work_creer_projet.ui", self._screen)
    # dialog.open()
