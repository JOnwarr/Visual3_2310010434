from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout

class FaktorPendukungWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Data Faktor Pendukung")
        self.setGeometry(300, 200, 400, 200)

        layout = QVBoxLayout()
        layout.addWidget(QLabel("Ini adalah jendela Faktor Pendukung"))
        self.setLayout(layout)
