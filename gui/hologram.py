import math
import random
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QPainter, QColor, QPen
from PyQt6.QtWidgets import QWidget


class HologramOrb(QWidget):

    def __init__(self):
        super().__init__()

        # Child widget setup (NO window flags)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

        self.resize(420, 420)
        self.setMinimumSize(420, 420)

        # Animation state
        self.mic_level = 0.0
        self.time = 0.0
        self.state = "idle"
        self.base_color = QColor(0, 170, 255)

        # Dragging
        self._dragging = False
        self._drag_position = None

        # Particles
        self.particles = [
            {
                "angle": random.uniform(0, 2 * math.pi),
                "radius": random.uniform(120, 180),
                "speed": random.uniform(0.003, 0.01)
            }
            for _ in range(25)
        ]

        # Timer
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_scene)
        self.timer.start(16)

    # ------------------------------
    # Update Loop
    # ------------------------------

    def update_scene(self):
        self.time += 0.03
        for p in self.particles:
            p["angle"] += p["speed"]
        self.update()

    # ------------------------------
    # Paint
    # ------------------------------

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        cx = self.width() // 2
        cy = self.height() // 2

        breathing = math.sin(self.time * 1.0) * 3
        pulse = self.mic_level * 15
        base_radius = 120 + breathing

        from PyQt6.QtGui import QRadialGradient

        gradient = QRadialGradient(cx, cy, base_radius)
        gradient.setColorAt(0, QColor(40, 80, 140, 40))
        gradient.setColorAt(1, QColor(0, 0, 0, 0))

        painter.setBrush(gradient)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.drawEllipse(
            int(cx - base_radius),
            int(cy - base_radius),
            int(base_radius * 2),
            int(base_radius * 2)
        )

        # Shadow
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor(0, 0, 0, 110))
        painter.drawEllipse(
            int(cx - base_radius - 12),
            int(cy - base_radius - 6),
            int((base_radius + 12) * 2),
            int((base_radius + 12) * 2)
        )
        painter.setBrush(Qt.BrushStyle.NoBrush)

        # Ring layers
        for i in range(3):
            alpha = max(150 - i * 30, 25)
            color = QColor(
                self.base_color.red(),
                self.base_color.green(),
                self.base_color.blue(),
                alpha
            )
            thickness = max(3 + pulse - i, 1)
            pen = QPen(color, int(thickness))
            painter.setPen(pen)
            radius = base_radius + i * 3
            painter.drawEllipse(
                int(cx - radius),
                int(cy - radius),
                int(radius * 2),
                int(radius * 2)
            )



        # Particles
        particle_pen = QPen(self.base_color, 2)
        painter.setPen(particle_pen)
        for p in self.particles:
            x = cx + p["radius"] * math.cos(p["angle"])
            y = cy + p["radius"] * math.sin(p["angle"])
            painter.drawPoint(int(x), int(y))

        painter.end()

    # ------------------------------
    # Dragging (move parent window)
    # ------------------------------

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self._dragging = True
            self._drag_position = (
                event.globalPosition().toPoint() -
                self.window().frameGeometry().topLeft()
            )
            event.accept()

    def mouseMoveEvent(self, event):
        if self._dragging:
            self.window().move(
                event.globalPosition().toPoint() -
                self._drag_position
            )
            event.accept()

    def mouseReleaseEvent(self, event):
        self._dragging = False

    # ------------------------------
    # External Hooks
    # ------------------------------

    def update_mic_level(self, level):
        self.mic_level = max(0.0, min(1.0, float(level)))

    def set_state(self, state):
        self.state = state

        if state == "listening":
            self.base_color = QColor(60, 200, 220)

        elif state == "thinking":
            self.base_color = QColor(120, 70, 160)

        elif state == "speaking":
            self.base_color = QColor(220, 140, 60)

        else:
            self.base_color = QColor(30, 120, 180)