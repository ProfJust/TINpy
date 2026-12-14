import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton,
    QVBoxLayout, QTimeEdit, QMessageBox
)
from PyQt6.QtCore import QTime, QTimer


class AlarmClock(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Einfacher Wecker")

        self.time_edit = QTimeEdit(self)
        self.time_edit.setDisplayFormat("HH:mm:ss")
        self.time_edit.setTime(QTime.currentTime())

        self.info_label = QLabel(
            "Alarmzeit einstellen und Start drücken.", self
        )

        self.start_button = QPushButton("Wecker starten", self)
        self.stop_button = QPushButton("Wecker stoppen", self)
        self.stop_button.setEnabled(False)

        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("Alarmzeit:", self))
        layout.addWidget(self.time_edit)
        layout.addWidget(self.info_label)
        layout.addWidget(self.start_button)
        layout.addWidget(self.stop_button)
        self.setLayout(layout)

        # Timer zur zyklischen Überprüfung der Uhrzeit
        self.timer = QTimer(self)
        self.timer.setInterval(1000)  # 1 Sekunde
        self.timer.timeout.connect(self.check_alarm)

        # Signale mit Methoden verbinden
        self.start_button.clicked.connect(self.start_alarm)
        self.stop_button.clicked.connect(self.stop_alarm)

        self.alarm_time = None
        self.alarm_triggered = False

    def start_alarm(self):
        self.alarm_time = self.time_edit.time()
        self.alarm_triggered = False
        self.timer.start()

        self.info_label.setText(
            f"Wecker aktiv für {self.alarm_time.toString('HH:mm:ss')}"
        )

        self.start_button.setEnabled(False)
        self.stop_button.setEnabled(True)
        self.time_edit.setEnabled(False)

    def stop_alarm(self):
        self.timer.stop()
        self.info_label.setText("Wecker gestoppt.")

        self.start_button.setEnabled(True)
        self.stop_button.setEnabled(False)
        self.time_edit.setEnabled(True)

    def check_alarm(self):
        now = QTime.currentTime()

        if not self.alarm_triggered and now >= self.alarm_time:
            self.alarm_triggered = True
            self.timer.stop()

            self.start_button.setEnabled(True)
            self.stop_button.setEnabled(False)
            self.time_edit.setEnabled(True)

            self.info_label.setText("Alarm ausgelöst!")

            QMessageBox.information(
                self, "Wecker", "Alarmzeit erreicht!"
            )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = AlarmClock()
    w.show()
    sys.exit(app.exec())