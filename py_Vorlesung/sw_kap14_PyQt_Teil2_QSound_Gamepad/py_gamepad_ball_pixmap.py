
import sys
from pathlib import Path
import pygame

from PyQt6.QtWidgets import QApplication, QWidget
from PyQt6.QtGui import QPainter, QColor, QPixmap
from PyQt6.QtCore import Qt, QTimer


class MeinFenster(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Ball auf Rasen")
        self.setFixedSize(800, 600)

        # Verzeichnis des Python-Skripts
        verzeichnis = Path(__file__).resolve().parent

        # Rasenbild laden
        rasenpfad = verzeichnis / "rasen.jpg"
        self.rasen = QPixmap(str(rasenpfad))

        if self.rasen.isNull():
            print("Rasenbild nicht gefunden:", rasenpfad)

        # Ballbild laden (PNG mit Transparenz)
        # https://commons.wikimedia.org/wiki/File:Soccerball.svg
        ballpfad = verzeichnis / "Soccerball.svg.png"
        self.ball = QPixmap(str(ballpfad))

        if self.ball.isNull():
            print("Ballbild nicht gefunden:", ballpfad)

        # Ballposition (Mittelpunkt)
        self.x = 300.0
        self.y = 200.0
        self.radius = 25
        self.geschwindigkeit = 250

        # Gamepad initialisieren
        pygame.init()
        pygame.joystick.init()

        self.gamepad = None

        if pygame.joystick.get_count() > 0:
            self.gamepad = pygame.joystick.Joystick(0)
            self.gamepad.init()
            print("Gamepad:", self.gamepad.get_name())
        else:
            print("Kein Gamepad gefunden!")

        # Timer
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_position)
        self.timer.start(20)

    # ----------------------------------------
    # Hintergrund und Ball zeichnen
    # ----------------------------------------
    def paintEvent(self, event):
        painter = QPainter(self)
        # 1. Rasen als Hintergrund zeichnen
        if not self.rasen.isNull():
            painter.drawPixmap(
                self.rect(),
                self.rasen
            )
        else:
            painter.fillRect(
                self.rect(),
                QColor("green")
            )

        # 2. Ballbild zeichnen
        painter.setRenderHint(
            QPainter.RenderHint.SmoothPixmapTransform
        )
        # ### BISHER  ####
        # painter.drawEllipse(int(self.x - self.radius),
        #                     int(self.y - self.radius),
        #                     2 * self.radius,
        #                     2 * self.radius
        #                    )
        # jetzt mit PIXMAP (Rechteck mit Transparenz x,y,w,h)
        if not self.ball.isNull():
            painter.drawPixmap(
                int(self.x - self.radius),
                int(self.y - self.radius),
                2 * self.radius,
                2 * self.radius,
                self.ball
            )
        else:
            # Ersatzdarstellung: roter Kreis
            painter.setBrush(QColor("red"))
            painter.setPen(Qt.PenStyle.NoPen)

            painter.drawEllipse(
                int(self.x - self.radius),
                int(self.y - self.radius),
                2 * self.radius,
                2 * self.radius
            )
        painter.end()

    # ----------------------------------------
    # Gamepad-Steuerung
    # ----------------------------------------
    def update_position(self):

        if self.gamepad is None:
            return
        pygame.event.pump()
        achse_x = self.gamepad.get_axis(0)
        achse_y = self.gamepad.get_axis(1)

        # Totzone
        if abs(achse_x) < 0.15:
            achse_x = 0.0

        if abs(achse_y) < 0.15:
            achse_y = 0.0

        dt = 0.020

        self.x += (
            achse_x * self.geschwindigkeit * dt
        )
        self.y += (
            achse_y * self.geschwindigkeit * dt
        )
        # Fenstergrenzen
        self.x = max(
            self.radius,
            min(self.width() - self.radius, self.x)
        )
        self.y = max(
            self.radius,
            min(self.height() - self.radius, self.y)
        )

        self.update()

    # ----------------------------------------
    # Programm beenden
    # ----------------------------------------
    def closeEvent(self, event):

        self.timer.stop()
        pygame.quit()
        event.accept()


if __name__ == "__main__":

    app = QApplication(sys.argv)

    fenster = MeinFenster()
    fenster.show()

    sys.exit(app.exec())
