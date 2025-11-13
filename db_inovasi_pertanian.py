from PySide6.QtWidgets import QWidget, QMessageBox, QTableWidgetItem
from ui_db_inovasi_pertanian import Ui_Form
from crudDB import CRUDDB


class InovasiPertanianWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)
        self.setWindowTitle("Manajemen Inovasi Pertanian")

        # Hubungkan tombol CRUD ke fungsi
        self.ui.btnTambah.clicked.connect(self.tambah_data)
        self.ui.btnUbah.clicked.connect(self.ubah_data)
        self.ui.btnHapus.clicked.connect(self.hapus_data)
        self.ui.btnRefresh.clicked.connect(self.tampilkan_data)
        self.ui.tblData.cellClicked.connect(self.isi_form_dari_tabel)

        # Tampilkan data awal
        self.tampilkan_data()

    # =============================
    #   FUNGSI TAMPILKAN DATA
    # =============================
    def tampilkan_data(self):
        db = CRUDDB()
        hasil = db.tampil_data("SELECT * FROM inovasi_pertanian")

        self.ui.tblData.setRowCount(len(hasil))
        self.ui.tblData.setColumnCount(5)
        self.ui.tblData.setHorizontalHeaderLabels(
            ["ID", "Nama", "Jenis", "Tahun", "Keterangan"]
        )

        # Menampilkan data dari hasil query
        for baris, data in enumerate(hasil):
            self.ui.tblData.setItem(baris, 0, QTableWidgetItem(str(data["id"])))
            self.ui.tblData.setItem(baris, 1, QTableWidgetItem(str(data["nama"])))
            self.ui.tblData.setItem(baris, 2, QTableWidgetItem(str(data["jenis"])))
            self.ui.tblData.setItem(baris, 3, QTableWidgetItem(str(data["tahun"])))
            self.ui.tblData.setItem(baris, 4, QTableWidgetItem(str(data["keterangan"])))

        db.tutup_koneksi()

    # =============================
    #   FUNGSI TAMBAH DATA
    # =============================
    def tambah_data(self):
        nama = self.ui.txtNama.text()
        jenis = self.ui.txtJenis.text()
        tahun = self.ui.txtTahun.text()
        ket = self.ui.txtKeterangan.toPlainText()

        if not nama or not jenis or not tahun:
            QMessageBox.warning(self, "Peringatan", "Semua field wajib diisi!")
            return

        db = CRUDDB()
        sql = "INSERT INTO inovasi_pertanian (nama, jenis, tahun, keterangan) VALUES (%s, %s, %s, %s)"
        val = (nama, jenis, tahun, ket)
        db.eksekusi(sql, val)
        db.tutup_koneksi()

        QMessageBox.information(self, "Sukses", "Data berhasil ditambahkan.")
        self.tampilkan_data()
        self.kosongkan_form()

    # =============================
    #   FUNGSI UBAH DATA
    # =============================
    def ubah_data(self):
        id_data = self.ui.txtID.text()
        if not id_data:
            QMessageBox.warning(self, "Peringatan", "Pilih data yang akan diubah!")
            return

        nama = self.ui.txtNama.text()
        jenis = self.ui.txtJenis.text()
        tahun = self.ui.txtTahun.text()
        ket = self.ui.txtKeterangan.toPlainText()

        db = CRUDDB()
        sql = "UPDATE inovasi_pertanian SET nama=%s, jenis=%s, tahun=%s, keterangan=%s WHERE id=%s"
        val = (nama, jenis, tahun, ket, id_data)
        db.eksekusi(sql, val)
        db.tutup_koneksi()

        QMessageBox.information(self, "Sukses", "Data berhasil diperbarui.")
        self.tampilkan_data()
        self.kosongkan_form()

    # =============================
    #   FUNGSI HAPUS DATA
    # =============================
    def hapus_data(self):
        id_data = self.ui.txtID.text()
        if not id_data:
            QMessageBox.warning(self, "Peringatan", "Pilih data yang akan dihapus!")
            return

        konfirmasi = QMessageBox.question(
            self,
            "Konfirmasi",
            "Yakin ingin menghapus data ini?",
            QMessageBox.Yes | QMessageBox.No,
        )

        if konfirmasi == QMessageBox.Yes:
            db = CRUDDB()
            sql = "DELETE FROM inovasi_pertanian WHERE id=%s"
            val = (id_data,)
            db.eksekusi(sql, val)
            db.tutup_koneksi()

            QMessageBox.information(self, "Sukses", "Data berhasil dihapus.")
            self.tampilkan_data()
            self.kosongkan_form()

    # =============================
    #   FUNGSI BANTUAN
    # =============================
    def isi_form_dari_tabel(self, baris, _):
        self.ui.txtID.setText(self.ui.tblData.item(baris, 0).text())
        self.ui.txtNama.setText(self.ui.tblData.item(baris, 1).text())
        self.ui.txtJenis.setText(self.ui.tblData.item(baris, 2).text())
        self.ui.txtTahun.setText(self.ui.tblData.item(baris, 3).text())
        self.ui.txtKeterangan.setPlainText(self.ui.tblData.item(baris, 4).text())

    def kosongkan_form(self):
        self.ui.txtID.clear()
        self.ui.txtNama.clear()
        self.ui.txtJenis.clear()
        self.ui.txtTahun.clear()
        self.ui.txtKeterangan.clear()
