from ann_qt.gui.guibase import GuiBase, gestionnaire
from PySide6.QtCore import QDate, QLocale, Signal
from datetime import datetime
from arrera_qt import AFrame, ALabel, APushButton
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QGridLayout, QMessageBox, QVBoxLayout, QWidget
from arrera_qt import AToast


class EventCard(AFrame):
    """Carte d'un événement : heure, nom, lieu, et la description quand on la déplie."""

    deleteRequested = Signal(int, str)  # id et nom de l'événement à supprimer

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

        # Partie dépliée : la description et le bouton supprimer
        self.__details = QWidget()
        self.__details.hide()
        details_layout = QVBoxLayout(self.__details)
        details_layout.setContentsMargins(0, 4, 0, 0)
        if event["description"]:
            description = ALabel(event["description"])
            description.setWordWrap(True)
            details_layout.addWidget(description)
        btn_suppr = APushButton("Supprimer")
        btn_suppr.setVariant(APushButton.Variant.Destructive)
        btn_suppr.clicked.connect(lambda: self.deleteRequested.emit(event["id"], event["name"]))
        details_layout.addWidget(btn_suppr, 0, Qt.AlignmentFlag.AlignRight)
        layout.addWidget(self.__details, 2, 1, 1, 2)

        self.__btn_open = APushButton("▾")
        self.__btn_open.setVariant(APushButton.Variant.Flat)
        self.__btn_open.setFixedSize(32, 32)
        font = self.__btn_open.font()
        font.setPixelSize(24)
        self.__btn_open.setFont(font)
        self.__btn_open.clicked.connect(self.__toggle)
        layout.addWidget(self.__btn_open, 0, 2, 2, 1, Qt.AlignmentFlag.AlignTop)

    def __toggle(self):
        is_open = self.__details.isHidden()
        self.__details.setVisible(is_open)
        self.__btn_open.setText("▴" if is_open else "▾")


class GUIAgenda(GuiBase):
    def __init__(self, gest: gestionnaire):
        super().__init__(gest, "Agenda", "agenda.ui")
        self.__fncAgenda = gest.getGestFNC().getFNCCalendar()
        self.__dateSelected = None


    def _mainframe(self):
        self._ui.l_name_soft.setText(self._titleGUI)
        self._ui.ann_agenda.setCurrentWidget(self._ui.main)

        content = QWidget()
        self.__events_layout = QVBoxLayout(content)
        self.__events_layout.setContentsMargins(0, 0, 0, 0)
        self._ui.scroll_events.setWidgetResizable(True)
        self._ui.scroll_events.setWidget(content)
        content.setAutoFillBackground(False)

        self._ui.aCalendar.selectedDateChanged.connect(self.__dayChanged)
        self._ui.btn_today.clicked.connect(self.__showToday)
        self._ui.btn_add.clicked.connect(self.activeAdd)
        self._ui.b_cancel_add_event.clicked.connect(self.activeMain)
        self._ui.btn_validate_event.clicked.connect(self.add_event)

        self.__viewEventDay(datetime.today().strftime("%Y-%m-%d"))

        self._ui.swicht_hour.toggled.connect(self._ui.f_hour.setVisible)

        # Caché : ann-core enregistre la répétition mais ne s'en sert pas encore
        self._ui.repet_event.hide()

    def activeMain(self):
        self._ui.ann_agenda.setCurrentWidget(self._ui.main)
        self.__dayChanged(self._ui.aCalendar.selectedDate())


    def activeAdd(self):
        self.active()
        self._ui.ann_agenda.setCurrentWidget(self._ui.add)

        self._ui.e_title.clear()
        self._ui.e_title.setError(False)
        self._ui.l_description.clear()
        self._ui.e_lieu.clear()
        self._ui.swicht_hour.setChecked(False)

        self._ui.f_hour.setVisible(self._ui.swicht_hour.isChecked())
        self._ui.repet_event.setChecked(False)

    def add_event(self):
        if self._ui.swicht_hour.isChecked():
            heure = f"{self._ui.combo_hour.currentText()}:{self._ui.combo_min.currentText()}"
        else:
            heure = ""

        titre = self._ui.e_title.text().strip()
        description = self._ui.l_description.text().strip()
        lieu = self._ui.e_lieu.text().strip()

        date = self._ui.calendar_date_selected.selectedDate().toPython()

        self._ui.e_title.setError(titre == "")
        if titre == "":
            return

        if self.__fncAgenda.addEventToCalendar(titre, date, heure, description, lieu,self._ui.repet_event.isChecked()):
            self.activeMain()
            self._ui.aCalendar.setSelectedDate(date)
            self.__viewEventDay(date.isoformat())
            AToast.showToast(self._screen, "Événement ajouté", AToast.Type.Success)
        else :
            self.activeMain()
            AToast.showToast(self._screen, "Événement non ajouté", AToast.Type.Danger)

    def __deleteEvent(self, event_id: int, name: str):
        choix = QMessageBox.question(self._screen, "Supprimer", f"Supprimer « {name} » ?")
        if choix != QMessageBox.StandardButton.Yes:
            return

        if self.__fncAgenda.delEventById(event_id):
            AToast.showToast(self._screen, "Événement supprimé", AToast.Type.Success)
        else:
            AToast.showToast(self._screen, "Événement non supprimé", AToast.Type.Danger)
        self.__viewEventDay(self.__dateSelected)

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
            events = self.__fncAgenda.getEventsWithDate(date)
            self._ui.aCalendar.setMarkedDates(
                [QDate.fromString(day, "yyyy-MM-dd") for day in self.__fncAgenda.getDatesWithEvent()])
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
            card = EventCard(event)
            card.deleteRequested.connect(self.__deleteEvent)
            self.__events_layout.addWidget(card)
        self.__events_layout.addStretch()  # garde les cartes en haut
