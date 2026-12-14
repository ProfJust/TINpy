import sys
import os

from PyQt6.QtWidgets import (
    QApplication,
    QMainWindow,
    QPushButton,
    QLabel,
)
from PyQt6.QtGui import QPixmap, QFont
from PyQt6.QtCore import QUrl, QTimer
from PyQt6.QtNetwork import QNetworkAccessManager, QNetworkRequest


class GetPicFromWeb(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.resize(1020, 860)
        self.setWindowTitle("GetPicFromWeb – PyQt6")

        # --- Button: Bild herunterladen ---
        self.myButton = QPushButton(self)
        self.myButton.setGeometry(10, 10, 180, 40)
        self.myButton.setText("Connect and get picture!")

        # --- Button: Bild speichern ---
        self.saveButton = QPushButton(self)
        self.saveButton.setGeometry(200, 10, 160, 40)
        self.saveButton.setText("Not enabled yet")
        self.saveButton.setEnabled(False)

        # --- Button: Timer starten / stoppen ---
        self.timerButton = QPushButton(self)
        self.timerButton.setGeometry(380, 10, 180, 40)
        self.timerButton.setText("Timer stoppen")

        # --- NEU: Label für verbleibende Zeit ---
        self.timeLabel = QLabel(self)
        self.timeLabel.setGeometry(580, 10, 400, 40)
        self.timeLabel.setFont(QFont("Consolas", 14))
        self.timeLabel.setText("Nächstes Bild: 15:00")

        # --- Label für Bild ---
        self.myLabel = QLabel("Label fuer Bild von Webcam", self)
        self.myLabel.setGeometry(10, 50, 1000, 780)
        self.myLabel.setFont(QFont("Helvetica", 10))
        self.myLabel.setScaledContents(True)

        # --- Netzwerk-Komponenten ---
        self.nam = QNetworkAccessManager(self)
        self.nam.finished.connect(self.downloadFinishedEvent)

        self.reply = None
        self.pix = None

        # Zähler für Dateinamen
        self.image_counter = 1

        # URL der Webcam
        self.url = QUrl(
            "https://webcam.bergbauernmuseum.de/"
            "typo3/fileadmin/bbm/webcam/bbm.jpg"
        )

        # Signale mit Slots verbinden
        self.myButton.clicked.connect(self.on_pushButton_clicked)
        self.saveButton.clicked.connect(self.on_saveButton_clicked)
        self.timerButton.clicked.connect(self.on_timerButton_clicked)

        # Arbeitsverzeichnis setzen
        script_dir = os.path.dirname(os.path.abspath(__file__))
        os.chdir(script_dir)

        # -----------------------------------------
        # Timer 1: Automatischer Bild-Download
        # -----------------------------------------
        self.timer = QTimer(self)
        self.timer.setInterval(15 * 60 * 1000)
        self.timer.timeout.connect(self.on_pushButton_clicked)
        self.timer.start()

        # -----------------------------------------
        # Timer 2: Aktualisierung der Restzeitanzeige
        # -----------------------------------------
        self.displayTimer = QTimer(self)
        self.displayTimer.setInterval(1000)
        self.displayTimer.timeout.connect(self.updateTimeLabel)
        self.displayTimer.start()

        # Restzeitanzeige initialisieren
        self.updateTimeLabel()

        # Erstes Bild sofort laden
        self.on_pushButton_clicked()

    # -----------------------------------------
    # NEU: Verbleibende Zeit anzeigen
    # -----------------------------------------
    def updateTimeLabel(self):

        if self.timer.isActive():

            remaining_ms = self.timer.remainingTime()

            # Millisekunden in Sekunden umrechnen
            remaining_s = (remaining_ms + 999) // 1000

            # Minuten und Sekunden berechnen
            minutes = remaining_s // 60
            seconds = remaining_s % 60

            # Anzeige aktualisieren
            self.timeLabel.setText(
                f"Nächstes Bild: {minutes:02d}:{seconds:02d}"
            )

        else:
            self.timeLabel.setText("Timer gestoppt")

    # --- Event Callback, wenn Download fertig ---
    def downloadFinishedEvent(self, reply):

        data = reply.readAll()
        reply.deleteLater()

        self.reply = None
        self.myButton.setEnabled(True)

        self.pix = QPixmap()

        if not self.pix.loadFromData(data):
            self.myLabel.setText("Fehler beim Laden des Bildes!")
            self.saveButton.setEnabled(False)
            self.saveButton.setText("Not enabled yet")
            return

        self.myLabel.setPixmap(self.pix)

        self.saveButton.setText("Save picture to file")
        self.saveButton.setEnabled(True)

        self.statusBar().showMessage("Bild aktualisiert")

    # --- Bild von Web holen ---
    def on_pushButton_clicked(self):

        # Keinen zweiten Download parallel starten
        if self.reply is not None:
            return

        request = QNetworkRequest(self.url)
        self.reply = self.nam.get(request)

        self.myButton.setEnabled(False)
        self.saveButton.setEnabled(False)
        self.saveButton.setText("Not enabled yet")

        self.statusBar().showMessage("Lade Bild von Webcam ...")

    # --- Bild speichern ---
    def on_saveButton_clicked(self):

        if self.pix is None or self.pix.isNull():
            return

        file_name = f"myFile{self.image_counter}.png"

        if self.pix.save(file_name, "PNG"):
            self.statusBar().showMessage(
                f"Bild gespeichert als {file_name}"
            )
            self.image_counter += 1
        else:
            self.statusBar().showMessage(
                "Fehler beim Speichern des Bildes!"
            )

        self.saveButton.setEnabled(False)
        self.saveButton.setText("Not enabled yet")

    # --- Timer starten / stoppen ---
    def on_timerButton_clicked(self):

        if self.timer.isActive():

            self.timer.stop()
            self.timerButton.setText("Timer starten")
            self.statusBar().showMessage("Timer gestoppt")

        else:

            self.timer.start()
            self.timerButton.setText("Timer stoppen")
            self.statusBar().showMessage("Timer gestartet")

        # Anzeige sofort aktualisieren
        self.updateTimeLabel()


def main():
    app = QApplication(sys.argv)
    window = GetPicFromWeb()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()