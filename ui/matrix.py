from PySide6.QtWidgets import QWidget
from PySide6.QtCore import QTimer
from PySide6.QtGui import QPainter, QColor
import random

class MatrixRain(QWidget):
    def __init__(self):
        super().__init__()
        self.chars = [chr(i) for i in range(33, 126)]
        self.columns = [0] * 100

        self.timer = QTimer()
        self.timer.timeout.connect(self.update)
        self.timer.start(50)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.fillRect(self.rect(), QColor(0, 0, 0, 150))

        for i in range(len(self.columns)):
            char = random.choice(self.chars)
            x = i * 10
            y = self.columns[i]

            painter.setPen(QColor(0, 255, 255))
            painter.drawText(x, y, char)

            self.columns[i] += 10
            if self.columns[i] > self.height():
                self.columns[i] = 0