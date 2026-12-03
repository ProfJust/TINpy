import sys
import random
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QPainter, QColor
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QPushButton, QHBoxLayout, QVBoxLayout


# Spielfeld-Größe
SPALTEN = 40
ZEILEN = 20
CELL_SIZE = 30
RAND = 6  # Pixel


class GameWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.cols = SPALTEN
        self.rows = ZEILEN
        self.cell_size = CELL_SIZE

        # 0 = tot, 1 = lebend
        self.grid = [[0 for _ in range(self.rows)] for _ in range(self.cols)]
        self.grid_next = [[0 for _ in range(self.rows)] for _ in range(self.cols)]

        self.setMinimumSize(
            self.cols * self.cell_size + 2 * RAND,
            self.rows * self.cell_size + 2 * RAND,
        )

        # Startkonfiguration (zufällig)
        self.random_init()

        # Simulation
        self.timer = QTimer(self)
        self.timer.setInterval(500)  # ms
        self.timer.timeout.connect(self.step_simulation)
        self.running = False

    # --- Spiellogik -------------------------------------------------
    def count_neighbors(self, x: int, y: int) -> int:
        """Zählt lebende Nachbarn (Moore-Nachbarschaft, Rand bleibt tot)."""
        count = 0
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                if dx == 0 and dy == 0:
                    continue
                nx = x + dx
                ny = y + dy
                if 0 <= nx < self.cols and 0 <= ny < self.rows:
                    count += self.grid[nx][ny]
        return count

    def step_simulation(self):
        """Eine Generation weiterrechnen (Conway-Regeln)."""
        for x in range(self.cols):
            for y in range(self.rows):
                alive = self.grid[x][y] == 1
                neighbors = self.count_neighbors(x, y)

                # Regeln 23/3: 2 oder 3 Nachbarn überleben, 3 Nachbarn erzeugen Geburt.[web:63][web:68]
                if alive and (neighbors == 2 or neighbors == 3):
                    self.grid_next[x][y] = 1
                elif (not alive) and neighbors == 3:
                    self.grid_next[x][y] = 1
                else:
                    self.grid_next[x][y] = 0

        # neues Feld übernehmen
        self.grid, self.grid_next = self.grid_next, self.grid
        self.update()

    def clear(self):
        for x in range(self.cols):
            for y in range(self.rows):
                self.grid[x][y] = 0
        self.update()

    def random_init(self, p_alive: float = 0.25):
        """Zufällige Startbelegung mit gegebener Lebend-Wahrscheinlichkeit."""
        for x in range(self.cols):
            for y in range(self.rows):
                self.grid[x][y] = 1 if random.random() < p_alive else 0
        self.update()

    # --- Zeichnung --------------------------------------------------
    def paintEvent(self, event):
        painter = QPainter(self)

        # Hintergrund
        painter.fillRect(self.rect(), QColor("white"))

        # Spielfeld zeichnen
        for x in range(self.cols):
            for y in range(self.rows):
                state = self.grid[x][y]
                px = RAND + x * self.cell_size
                py = RAND + y * self.cell_size

                if state == 1:
                    painter.setBrush(QColor(50, 150, 50))  # lebend
                else:
                    painter.setBrush(QColor(230, 230, 230))  # tot

                painter.setPen(QColor(200, 200, 200))
                painter.drawRect(px, py, self.cell_size, self.cell_size)

    # --- Maus-Interaktion (Zellen setzen/löschen) -------------------
    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.toggle_cell(event.position().x(), event.position().y())

    def mouseMoveEvent(self, event):
        if event.buttons() & Qt.MouseButton.LeftButton:
            self.toggle_cell(event.position().x(), event.position().y())

    def toggle_cell(self, px: float, py: float):
        x = int((px - RAND) / self.cell_size)
        y = int((py - RAND) / self.cell_size)
        if 0 <= x < self.cols and 0 <= y < self.rows:
            self.grid[x][y] = 1
            self.update()


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Conway's Game of Life (PyQt6)")
        self.game_widget = GameWidget(self)

        # Buttons
        self.start_stop_btn = QPushButton("Start")
        self.start_step_btn = QPushButton("Step")
        self.clear_btn = QPushButton("Clear")
        self.random_btn = QPushButton("Random")

        self.start_stop_btn.clicked.connect(self.toggle_running)
        self.start_step_btn.clicked.connect(self.step_running)  #####
        self.clear_btn.clicked.connect(self.on_clear)
        self.random_btn.clicked.connect(self.on_random)

        button_layout = QHBoxLayout()
        button_layout.addWidget(self.start_stop_btn)
        button_layout.addWidget(self.start_step_btn)
        button_layout.addWidget(self.clear_btn)
        button_layout.addWidget(self.random_btn)

        layout = QVBoxLayout()
        layout.addWidget(self.game_widget)
        layout.addLayout(button_layout)

        central = QWidget()
        central.setLayout(layout)
        self.setCentralWidget(central)

    def toggle_running(self):
        if self.game_widget.running:
            self.game_widget.timer.stop()
            self.game_widget.running = False
            self.start_stop_btn.setText("Start")
        else:
            self.game_widget.timer.start()
            self.game_widget.running = True
            self.start_stop_btn.setText("Pause")

    def step_running(self):
        self.game_widget.step_simulation()

        
    def on_clear(self):
        self.game_widget.timer.stop()
        self.game_widget.running = False
        self.start_stop_btn.setText("Start")
        self.game_widget.clear()

    def on_random(self):
        self.game_widget.random_init()


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
