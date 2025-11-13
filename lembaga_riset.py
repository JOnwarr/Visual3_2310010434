from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QTableWidget, QTableWidgetItem
from crudDB import CRUDDB

class LembagaRisetWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Data Lembaga Riset")
        self.setGeometry(300, 200, 700, 300)

        layout = QVBoxLayout()

        # Judul
        title = QLabel("Daftar Lembaga Riset di Indonesia")
        title.setStyleSheet("font-size: 16px; font-weight: bold; margin-bottom: 10px;")
        layout.addWidget(title)

        # Tabel
        self.table = QTableWidget()
        layout.addWidget(self.table)

        self.setLayout(layout)

        # Panggil fungsi untuk load data
        self.load_data()

    def load_data(self):
        """Ambil data dari tabel lembaga_riset di MySQL dan tampilkan ke QTableWidget"""
        db = CRUDDB()
        data = db.fetch_all("lembaga_riset")

        if not data:
            self.table.setRowCount(0)
            self.table.setColumnCount(1)
            self.table.setHorizontalHeaderLabels(["(Data kosong atau gagal terhubung)"])
            return

        # Ambil nama kolom dari hasil query
        columns = list(data[0].keys())
        self.table.setColumnCount(len(columns))
        self.table.setHorizontalHeaderLabels(columns)
        self.table.setRowCount(len(data))

        # Isi tabel dengan data
        for row_idx, row_data in enumerate(data):
            for col_idx, key in enumerate(columns):
                self.table.setItem(row_idx, col_idx, QTableWidgetItem(str(row_data[key])))

        db.close()
