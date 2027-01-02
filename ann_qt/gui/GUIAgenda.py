from ann_qt.gui.guibase import GuiBase, gestionnaire
from PySide6.QtCore import QDate, QLocale
from datetime import datetime
from arrera_qt import AFrame, ALabel, APushButton
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QGridLayout,QVBoxLayout, QWidget


class EventCard(AFrame):
    """Carte d'un événement : heure, nom, lieu, et la description quand on la déplie."""

    def __init__(self, event: dict):
        super().__init__()
        self.setCardStyle(AFrame.CardStyle.Outlined)

        hour = ALabel(event["heure"] or "Journée", ALabel.Typography.Subtitle)
        hour.setFixedWidth(80)
        name = ALabel(event["name"], ALabel.Typography.Subtitle)
        name.setWordWrap(True)

        layout = QGridLayout(self)
        layout.setContentsMargins(16, 12, 12, 12)
        layout.setColumnStretch(1, 1)  # le nom prend toute la place libre
        layout.addWidget(hour, 0, 0, Qt.AlignmentFlag.AlignTop)
        layout.addWidget(name, 0, 1, Qt.AlignmentFlag.AlignTop)

        if event["lieu"]:
            place = ALabel("📍 " + event["lieu"])
            place.setMuted(True)
            place.setWordWrap(True)
            layout.addWidget(place, 1, 1)

        if event["description"]:
            self.__description = ALabel(event["description"])
            self.__description.setWordWrap(True)
            self.__description.hide()
            layout.addWidget(self.__description, 2, 1)

            self.__btn_open = APushButton("▾")
            self.__btn_open.setVariant(APushButton.Variant.Flat)
            self.__btn_open.setFixedSize(32, 32)
            font = self.__btn_open.font()
            font.setPixelSize(24)
            self.__btn_open.setFont(font)
            self.__btn_open.clicked.connect(self.__toggle)
            layout.addWidget(self.__btn_open, 0, 2, 2, 1, Qt.AlignmentFlag.AlignTop)

    def __toggle(self):
        is_open = self.__description.isHidden()
        self.__description.setVisible(is_open)
        self.__btn_open.setText("▴" if is_open else "▾")


class GUIAgenda(GuiBase):
    def __init__(self, gest: gestionnaire):
        super().__init__(gest, "Agenda", "agenda.ui")
        self.__fncAgenda = gest.getGestFNC().getFNCCalendar()
        self.__dateSelected = None


    def _mainframe(self):
        self._ui.l_name_soft.setText(self._titleGUI)

        content = QWidget()
        self.__events_layout = QVBoxLayout(content)
        self.__events_layout.setContentsMargins(0, 0, 0, 0)
        self._ui.scroll_events.setWidgetResizable(True)
        self._ui.scroll_events.setWidget(content)
        content.setAutoFillBackground(False)

        self._ui.aCalendar.selectedDateChanged.connect(self.__dayChanged)
        self._ui.btn_today.clicked.connect(self.__showToday)

        self.__viewEventDay(datetime.today().strftime("%Y-%m-%d"))

    def activeAdd(self):
        # TODO
        self.active()

    def activeDel(self):
        # TODO
        self.active()

    def __showToday(self):
        self._ui.aCalendar.setSelectedDate(QDate.currentDate())

    def __dayChanged(self, date: QDate):
        self.__viewEventDay(date.toString("yyyy-MM-dd"))

    def __viewEventDay(self, date: str):
        """date (YYYY-MM-DD)"""
        self.__dateSelected = date

        locale = QLocale(self._gestionnaire.getConfigFile().lang)
        text = locale.toString(QDate.fromString(date, "yyyy-MM-dd"), QLocale.FormatType.LongFormat)
        self._ui.l_date_view.setText(text[:1].upper() + text[1:])

        try:
            names = self.__fncAgenda.checkEventWithDate(date)
            events = [self.__fncAgenda.getInformationEvent(name) for name in names]
        except Exception as e:
            print(f"Agenda : {e}")
            self.__showEvents([])
            self._ui.l_nb_evenement.setText("Impossible de lire l'agenda")
            return False

        nb = len(events)
        if nb == 0:
            self._ui.l_nb_evenement.setText("Aucun événement")
        elif nb == 1:
            self._ui.l_nb_evenement.setText("1 événement")
        else:
            self._ui.l_nb_evenement.setText(f"{nb} événements")
        self.__showEvents(events)
        return True

    def __showEvents(self, events: list):
        # Enlever les cartes du jour précédent
        while self.__events_layout.count():
            widget = self.__events_layout.takeAt(0).widget()
            if widget is not None:
                widget.hide()
                widget.deleteLater()

        # « Journée » d'abord, puis dans l'ordre des heures
        for event in sorted(events, key=lambda event: event["heure"].rjust(5)):
            self.__events_layout.addWidget(EventCard(event))
        self.__events_layout.addStretch()  # garde les cartes en haut
