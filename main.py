
import sys

from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QPainter, QFont, QColor, QPen

from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QMenu
)

class BlinkReminder(QWidget):

    def __init__(self):
        super().__init__()

        # Initialize ripple variables
        self.ripple_radius = 0
        self.ripple_alpha = 0

        self.setWindowTitle("Blink Reminder")

        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.WindowStaysOnTopHint |
            Qt.WindowType.Tool
        )

        self.setAttribute(
            Qt.WidgetAttribute.WA_TranslucentBackground
        )

        self.resize(100, 100)
        self.move(100, 100)

        # Eye animation settings
        self.eye_scale = 1.0
        self.blink_frames = [
            0.65,
            0.20,
            0.05,
            0.35,
            0.70,
            1.0
        ]
        self.blink_index = None

        # Ripple animation settings
        self.ripple_radius = 0
        self.ripple_alpha = 0

        # Animation timer
        self.animation_timer = QTimer(self)
        self.animation_timer.timeout.connect(self.animate_blink)
        self.animation_timer.start(40)

        self.blink_interval = 20  

        # Automatic blink every 4 seconds
        self.blink_timer = QTimer(self)
        self.blink_timer.timeout.connect(self.start_blink)
        self.blink_timer.start(3000)



    def animate_blink(self):

        if self.blink_index is not None:

            if self.blink_index < len(self.blink_frames):
                self.eye_scale = self.blink_frames[self.blink_index]
                self.blink_index += 1
            else:
                self.eye_scale = 1.0
                self.blink_index = None

        if self.ripple_alpha > 0:
            self.ripple_radius += 1.5
            self.ripple_alpha = max(0, self.ripple_alpha - 2)

        self.update()

    def start_blink(self):
        
        self.blink_index = 0

        # Start ripple effect
        self.ripple_radius = 12
        self.ripple_alpha = 180

            
    def paintEvent(self, event):

        painter = QPainter(self)

        painter.setRenderHint(
            QPainter.RenderHint.Antialiasing
        )

        # Find centre of window
        cx = self.width() / 2
        cy = self.height() / 2

        # Soft circular glow
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor(100, 150, 255, 35))

        painter.drawEllipse(
            int(cx - 35),
            int(cy - 35),
            70,
            70
        )

        # Expanding ripple
        if self.ripple_alpha > 0:

            ripple_color = QColor(
                0, 0, 0,
                self.ripple_alpha
            )   #100,170,255

            painter.setBrush(Qt.BrushStyle.NoBrush)
            painter.setPen(QPen(ripple_color, 2))

            painter.drawEllipse(
                int(cx - self.ripple_radius),
                int(cy - self.ripple_radius),
                self.ripple_radius * 2,
                self.ripple_radius * 2
            )

        # Draw eye
        painter.setPen(QColor(255, 255, 255))

        font = QFont("Segoe UI Emoji")
        font.setPixelSize(45)

        painter.setFont(font)

        painter.translate(cx, cy)

        painter.scale(1.0, self.eye_scale)

        painter.drawText(
            -50, -50, 100, 100,
            Qt.AlignmentFlag.AlignCenter,
            "👁️"
        )

        painter.end()




    
    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.drag_position = (
                event.globalPosition().toPoint()
                - self.frameGeometry().topLeft()
            )

    def mouseMoveEvent(self, event):
        if event.buttons() == Qt.MouseButton.LeftButton:
            self.move(
                event.globalPosition().toPoint()
                - self.drag_position
            )

    def mouseReleaseEvent(self, event):
        self.drag_position = None


    def contextMenuEvent(self, event):

        menu = QMenu(self)

        if self.blink_timer.isActive():
            pause_action = menu.addAction("Pause reminders")
        else:
            pause_action = menu.addAction("Resume reminders")

        menu.addSeparator()

        exit_action = menu.addAction("Exit")

        selected_action = menu.exec(event.globalPos())

        if selected_action == pause_action:

            if self.blink_timer.isActive():
                self.blink_timer.stop()
            else:
                self.blink_timer.start(4000)

        elif selected_action == exit_action:

            QApplication.quit()


app = QApplication(sys.argv)

window = BlinkReminder()
window.show()

sys.exit(app.exec())
