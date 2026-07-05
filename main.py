from PyQt6.QtGui import QColor, QPalette, QPixmap
from PyQt6.QtCore import QSize, Qt
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QPushButton, QVBoxLayout

import sys

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Wrapped")
        layout = QVBoxLayout()

        window = QWidget()
        self.setCentralWidget(window)


app = QApplication(sys.argv)

window = MainWindow()
window.show()

app.exec()