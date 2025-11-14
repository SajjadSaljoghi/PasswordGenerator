# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'ui_mainwindow.ui'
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
from PySide6.QtWidgets import (QApplication, QLabel, QMainWindow, QMenuBar,
    QPushButton, QRadioButton, QSizePolicy, QStatusBar,
    QTextEdit, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(326, 258)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.label = QLabel(self.centralwidget)
        self.label.setObjectName(u"label")

        self.verticalLayout.addWidget(self.label)

        self.radioButton_standard = QRadioButton(self.centralwidget)
        self.radioButton_standard.setObjectName(u"radioButton_standard")

        self.verticalLayout.addWidget(self.radioButton_standard)

        self.radioButton_extra = QRadioButton(self.centralwidget)
        self.radioButton_extra.setObjectName(u"radioButton_extra")

        self.verticalLayout.addWidget(self.radioButton_extra)

        self.radioButton_super = QRadioButton(self.centralwidget)
        self.radioButton_super.setObjectName(u"radioButton_super")

        self.verticalLayout.addWidget(self.radioButton_super)

        self.pushButton_generate = QPushButton(self.centralwidget)
        self.pushButton_generate.setObjectName(u"pushButton_generate")

        self.verticalLayout.addWidget(self.pushButton_generate)

        self.textEdit_result = QTextEdit(self.centralwidget)
        self.textEdit_result.setObjectName(u"textEdit_result")

        self.verticalLayout.addWidget(self.textEdit_result)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 326, 33))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"Please Select Password Type and click Generate : ", None))
        self.radioButton_standard.setText(QCoreApplication.translate("MainWindow", u"Standard (8 character)", None))
        self.radioButton_extra.setText(QCoreApplication.translate("MainWindow", u"Extra (12 character)", None))
        self.radioButton_super.setText(QCoreApplication.translate("MainWindow", u"Super (20 character)", None))
        self.pushButton_generate.setText(QCoreApplication.translate("MainWindow", u"Generate", None))
    # retranslateUi

