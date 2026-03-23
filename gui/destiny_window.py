from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPainter, QColor


class DestinyWindow(QWidget):
    def __init__(self, orb_widget):
        super().__init__()

        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.WindowStaysOnTopHint
        )

        self.orb = orb_widget

        self.title = QLabel("DESTINY")
        self.title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.title.setStyleSheet("""
            QLabel {
                color: rgba(200, 220, 255, 160);
                font-size: 11px;
                letter-spacing: 3px;
            }
        """)

        layout = QVBoxLayout()
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(10)

        layout.addWidget(self.title)
        layout.addWidget(self.orb, alignment=Qt.AlignmentFlag.AlignCenter)

        self.setLayout(layout)

        # Prevent invisible window
        self.resize(460, 520)
        self.setMinimumSize(460, 520)

    # ✅ Correct placement — OUTSIDE __init__
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        painter.setBrush(QColor(10, 15, 25))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.drawRoundedRect(self.rect(), 24, 24)