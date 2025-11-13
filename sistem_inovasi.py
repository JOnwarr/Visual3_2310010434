# sistem_inovasi.py
from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout

class SistemInovasiWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Data Sistem Inovasi")
        self.setGeometry(300, 200, 400, 200)

        layout = QVBoxLayout()
        layout.addWidget(QLabel("Ini adalah jendela Sistem Inovasi"))
        self.setLayout(layout)
