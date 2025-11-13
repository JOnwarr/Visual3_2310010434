from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout

class PelakuPertanianWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Data Pelaku Pertanian")
        self.setGeometry(300, 200, 400, 200)

        layout = QVBoxLayout()
        layout.addWidget(QLabel("Ini adalah jendela Pelaku Pertanian"))
        self.setLayout(layout)
