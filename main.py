import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from ui_form import Ui_Main

# Import semua form window
from db_inovasi_pertanian import InovasiPertanianWindow
from lembaga_riset import LembagaRisetWindow
from sistem_inovasi import SistemInovasiWindow
from pelaku_pertanian import PelakuPertanianWindow
from faktor_pendukung import FaktorPendukungWindow


class Main(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = Ui_Main()
        self.ui.setupUi(self)

        # Hubungkan menu ke form masing-masing
        self.ui.actioninovasi_pertanian.triggered.connect(self.open_inovasi_pertanian)
        self.ui.actionlembaga_riset.triggered.connect(self.open_lembaga_riset)
        self.ui.actionsistem_inovasi.triggered.connect(self.open_sistem_inovasi)
        self.ui.actionpelaku_pertanian.triggered.connect(self.open_pelaku_pertanian)
        self.ui.actionfaktor_pendukung.triggered.connect(self.open_faktor_pendukung)

    def open_inovasi_pertanian(self):
        self.window_inovasi = InovasiPertanianWindow()
        self.window_inovasi.show()

    def open_lembaga_riset(self):
        self.window_lembaga = LembagaRisetWindow()
        self.window_lembaga.show()

    def open_sistem_inovasi(self):
        self.window_sistem = SistemInovasiWindow()
        self.window_sistem.show()

    def open_pelaku_pertanian(self):
        self.window_pelaku = PelakuPertanianWindow()
        self.window_pelaku.show()

    def open_faktor_pendukung(self):
        self.window_faktor = FaktorPendukungWindow()
        self.window_faktor.show()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    main_window = Main()
    main_window.show()
    sys.exit(app.exec())
