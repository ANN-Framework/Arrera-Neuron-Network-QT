import sys

from arrera_qt import Arrera_Theme
from PySide6.QtWidgets import QApplication

from src.GUIOpale import GUIOpale

app = QApplication(sys.argv)
Arrera_Theme(app)
opale = GUIOpale()
opale.active()
sys.exit(app.exec())
