# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QMainWindow, QMenu, QMenuBar,
    QSizePolicy, QStatusBar, QWidget)

class Ui_Main(object):
    def setupUi(self, Main):
        if not Main.objectName():
            Main.setObjectName(u"Main")
        Main.resize(800, 600)
        self.actionlembaga_riset = QAction(Main)
        self.actionlembaga_riset.setObjectName(u"actionlembaga_riset")
        self.actionsistem_inovasi = QAction(Main)
        self.actionsistem_inovasi.setObjectName(u"actionsistem_inovasi")
        self.actionpelaku_pertanian = QAction(Main)
        self.actionpelaku_pertanian.setObjectName(u"actionpelaku_pertanian")
        self.actionfaktor_pendukung = QAction(Main)
        self.actionfaktor_pendukung.setObjectName(u"actionfaktor_pendukung")
        self.actioninovasi_pertanian = QAction(Main)
        self.actioninovasi_pertanian.setObjectName(u"actioninovasi_pertanian")
        self.centralwidget = QWidget(Main)
        self.centralwidget.setObjectName(u"centralwidget")
        Main.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(Main)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 800, 21))
        self.menuMenu = QMenu(self.menubar)
        self.menuMenu.setObjectName(u"menuMenu")
        Main.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(Main)
        self.statusbar.setObjectName(u"statusbar")
        Main.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuMenu.menuAction())
        self.menuMenu.addAction(self.actionlembaga_riset)
        self.menuMenu.addAction(self.actionsistem_inovasi)
        self.menuMenu.addAction(self.actionpelaku_pertanian)
        self.menuMenu.addAction(self.actionfaktor_pendukung)
        self.menuMenu.addAction(self.actioninovasi_pertanian)

        self.retranslateUi(Main)

        QMetaObject.connectSlotsByName(Main)
    # setupUi

    def retranslateUi(self, Main):
        Main.setWindowTitle(QCoreApplication.translate("Main", u"Main", None))
        self.actionlembaga_riset.setText(QCoreApplication.translate("Main", u"lembaga_riset", None))
        self.actionsistem_inovasi.setText(QCoreApplication.translate("Main", u"sistem_inovasi", None))
        self.actionpelaku_pertanian.setText(QCoreApplication.translate("Main", u"pelaku_pertanian", None))
        self.actionfaktor_pendukung.setText(QCoreApplication.translate("Main", u"faktor_pendukung", None))
        self.actioninovasi_pertanian.setText(QCoreApplication.translate("Main", u"inovasi_pertanian\n"
"", None))
        self.menuMenu.setTitle(QCoreApplication.translate("Main", u"Menu", None))
    # retranslateUi

