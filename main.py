import sys

from arrera_qt import Arrera_Theme
from PySide6.QtWidgets import QApplication

import assistant_rc  # noqa: F401  (images des fenêtres du module ann_qt)
import opale_rc  # noqa: F401  (images des fenêtres d'Opale)
from src.GUIOpale import GUIOpale

app = QApplication(sys.argv)
Arrera_Theme(app)
opale = GUIOpale()
opale.active()
sys.exit(app.exec())
