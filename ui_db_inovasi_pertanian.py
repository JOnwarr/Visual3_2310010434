# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'db_inovasi_pertanian.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QHeaderView, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QTableWidget,
    QTableWidgetItem, QTextEdit, QVBoxLayout, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(754, 391)
        self.lblTitle = QLabel(Form)
        self.lblTitle.setObjectName(u"lblTitle")
        self.lblTitle.setGeometry(QRect(120, 20, 131, 16))
        self.verticalLayoutWidget = QWidget(Form)
        self.verticalLayoutWidget.setObjectName(u"verticalLayoutWidget")
        self.verticalLayoutWidget.setGeometry(QRect(120, 70, 160, 192))
        self.verticalLayout = QVBoxLayout(self.verticalLayoutWidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.txtID = QLineEdit(self.verticalLayoutWidget)
        self.txtID.setObjectName(u"txtID")

        self.verticalLayout.addWidget(self.txtID)

        self.txtNama = QLineEdit(self.verticalLayoutWidget)
        self.txtNama.setObjectName(u"txtNama")

        self.verticalLayout.addWidget(self.txtNama)

        self.txtJenis = QLineEdit(self.verticalLayoutWidget)
        self.txtJenis.setObjectName(u"txtJenis")

        self.verticalLayout.addWidget(self.txtJenis)

        self.txtTahun = QLineEdit(self.verticalLayoutWidget)
        self.txtTahun.setObjectName(u"txtTahun")

        self.verticalLayout.addWidget(self.txtTahun)

        self.txtKeterangan = QTextEdit(self.verticalLayoutWidget)
        self.txtKeterangan.setObjectName(u"txtKeterangan")

        self.verticalLayout.addWidget(self.txtKeterangan)

        self.label = QLabel(Form)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(30, 70, 49, 16))
        self.label_2 = QLabel(Form)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(30, 100, 49, 16))
        self.label_3 = QLabel(Form)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setGeometry(QRect(30, 130, 49, 16))
        self.label_4 = QLabel(Form)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setGeometry(QRect(30, 160, 49, 16))
        self.label_5 = QLabel(Form)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setGeometry(QRect(30, 200, 81, 16))
        self.tblData = QTableWidget(Form)
        self.tblData.setObjectName(u"tblData")
        self.tblData.setGeometry(QRect(330, 70, 441, 192))
        self.horizontalLayoutWidget = QWidget(Form)
        self.horizontalLayoutWidget.setObjectName(u"horizontalLayoutWidget")
        self.horizontalLayoutWidget.setGeometry(QRect(20, 260, 340, 80))
        self.horizontalLayout = QHBoxLayout(self.horizontalLayoutWidget)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.btnUbah = QPushButton(self.horizontalLayoutWidget)
        self.btnUbah.setObjectName(u"btnUbah")

        self.horizontalLayout.addWidget(self.btnUbah)

        self.btnHapus = QPushButton(self.horizontalLayoutWidget)
        self.btnHapus.setObjectName(u"btnHapus")

        self.horizontalLayout.addWidget(self.btnHapus)

        self.btnTambah = QPushButton(self.horizontalLayoutWidget)
        self.btnTambah.setObjectName(u"btnTambah")

        self.horizontalLayout.addWidget(self.btnTambah)

        self.btnRefresh = QPushButton(self.horizontalLayoutWidget)
        self.btnRefresh.setObjectName(u"btnRefresh")

        self.horizontalLayout.addWidget(self.btnRefresh)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.lblTitle.setText(QCoreApplication.translate("Form", u"Data Inovasi Pertanian", None))
        self.txtID.setText("")
        self.label.setText(QCoreApplication.translate("Form", u"ID:", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"Nama:", None))
        self.label_3.setText(QCoreApplication.translate("Form", u"Jenis:", None))
        self.label_4.setText(QCoreApplication.translate("Form", u"Tahun:", None))
        self.label_5.setText(QCoreApplication.translate("Form", u"Keterangan:", None))
        self.btnUbah.setText(QCoreApplication.translate("Form", u"Ubah", None))
        self.btnHapus.setText(QCoreApplication.translate("Form", u"Hapus", None))
        self.btnTambah.setText(QCoreApplication.translate("Form", u"Tambah", None))
        self.btnRefresh.setText(QCoreApplication.translate("Form", u"Refresh", None))
    # retranslateUi

