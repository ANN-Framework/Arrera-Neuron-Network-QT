from ann_qt.gui.guibase import GuiBase, gestionnaire


class CCHguiBase(GuiBase):
    def __init__(self, gest: gestionnaire, name: str, ui_file: str):
        super().__init__(gest, name, f"codehelp/{ui_file}")
        self._titleGUI = f"{gest.getName()} CodeHelp : {name}"
