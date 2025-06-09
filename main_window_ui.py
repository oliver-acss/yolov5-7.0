# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_window.ui'
##
## Created by: Qt User Interface Compiler version 6.6.3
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
from PySide6.QtWidgets import (QApplication, QComboBox, QLabel, QLineEdit,
    QMainWindow, QMenuBar, QPushButton, QSizePolicy,
    QStackedWidget, QStatusBar, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(918, 682)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.centralwidget.setStyleSheet(u"background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0.164773 rgba(202, 175, 248, 255), stop:0.789773 rgba(133, 193, 177, 255));")
        self.stackedWidget = QStackedWidget(self.centralwidget)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.stackedWidget.setGeometry(QRect(50, 20, 801, 541))
        self.stackedWidget.setMinimumSize(QSize(350, 220))
        self.stackedWidget.setStyleSheet(u"background-color: rgb(255, 255, 255);\n"
"background-color: rgb(255, 255, 255);\n"
"background-color: rgb(243, 255, 252);")
        self.page = QWidget()
        self.page.setObjectName(u"page")
        self.page.setStyleSheet(u"background-color: rgb(161, 138, 255);\n"
"background-color: rgb(255, 255, 255);")
        self.label_image = QLabel(self.page)
        self.label_image.setObjectName(u"label_image")
        self.label_image.setGeometry(QRect(10, 90, 380, 250))
        self.label_image.setMinimumSize(QSize(380, 250))
        self.label_image.setStyleSheet(u"background-color: rgb(242, 254, 255);")
        self.label_image.setScaledContents(True)
        self.label_image_detect = QLabel(self.page)
        self.label_image_detect.setObjectName(u"label_image_detect")
        self.label_image_detect.setGeometry(QRect(400, 90, 391, 251))
        self.label_image_detect.setMinimumSize(QSize(380, 200))
        self.label_image_detect.setStyleSheet(u"background-color: rgb(242, 254, 255);")
        self.label_image_detect.setScaledContents(True)
        self.pushButton_image = QPushButton(self.page)
        self.pushButton_image.setObjectName(u"pushButton_image")
        self.pushButton_image.setGeometry(QRect(290, 370, 191, 71))
        font = QFont()
        font.setPointSize(11)
        self.pushButton_image.setFont(font)
        self.pushButton_image.setStyleSheet(u"background-color: rgb(227, 227, 227);")
        self.stackedWidget.addWidget(self.page)
        self.page_2 = QWidget()
        self.page_2.setObjectName(u"page_2")
        self.page_2.setStyleSheet(u"background-color: rgb(255, 93, 131);\n"
"background-color: rgb(255, 255, 255);")
        self.pushButton_open = QPushButton(self.page_2)
        self.pushButton_open.setObjectName(u"pushButton_open")
        self.pushButton_open.setGeometry(QRect(164, 413, 101, 41))
        self.pushButton_open.setStyleSheet(u"background-color: rgb(221, 221, 221);")
        self.pushButton_close = QPushButton(self.page_2)
        self.pushButton_close.setObjectName(u"pushButton_close")
        self.pushButton_close.setGeometry(QRect(514, 413, 81, 41))
        self.pushButton_close.setStyleSheet(u"background-color: rgb(226, 226, 226);")
        self.label_cap = QLabel(self.page_2)
        self.label_cap.setObjectName(u"label_cap")
        self.label_cap.setGeometry(QRect(10, 90, 381, 250))
        self.label_cap.setMinimumSize(QSize(380, 250))
        self.label_cap.setStyleSheet(u"background-color: rgb(242, 254, 255);")
        self.label_cap.setScaledContents(True)
        self.label_cap_detect = QLabel(self.page_2)
        self.label_cap_detect.setObjectName(u"label_cap_detect")
        self.label_cap_detect.setGeometry(QRect(400, 90, 391, 250))
        self.label_cap_detect.setMinimumSize(QSize(380, 250))
        self.label_cap_detect.setStyleSheet(u"background-color: rgb(242, 254, 255);")
        self.label_cap_detect.setScaledContents(True)
        self.stackedWidget.addWidget(self.page_2)
        self.page_3 = QWidget()
        self.page_3.setObjectName(u"page_3")
        self.page_3.setStyleSheet(u"background-color: rgb(255, 252, 247);\n"
"background-color: rgb(255, 255, 255);")
        self.label_video = QLabel(self.page_3)
        self.label_video.setObjectName(u"label_video")
        self.label_video.setGeometry(QRect(10, 110, 380, 250))
        self.label_video.setMinimumSize(QSize(380, 250))
        self.label_video.setStyleSheet(u"background-color: rgb(242, 254, 255);")
        self.label_video.setScaledContents(True)
        self.label_video_detect = QLabel(self.page_3)
        self.label_video_detect.setObjectName(u"label_video_detect")
        self.label_video_detect.setGeometry(QRect(410, 110, 380, 250))
        self.label_video_detect.setMinimumSize(QSize(380, 250))
        self.label_video_detect.setStyleSheet(u"background-color: rgb(242, 254, 255);")
        self.label_video_detect.setScaledContents(True)
        self.pushButton_video = QPushButton(self.page_3)
        self.pushButton_video.setObjectName(u"pushButton_video")
        self.pushButton_video.setGeometry(QRect(300, 410, 191, 71))
        self.pushButton_video.setFont(font)
        self.pushButton_video.setStyleSheet(u"background-color: rgb(227, 227, 227);")
        self.stackedWidget.addWidget(self.page_3)
        self.page_4 = QWidget()
        self.page_4.setObjectName(u"page_4")
        self.label = QLabel(self.page_4)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(120, 130, 54, 16))
        self.label.setFont(font)
        self.lineEdit_url = QLineEdit(self.page_4)
        self.lineEdit_url.setObjectName(u"lineEdit_url")
        self.lineEdit_url.setGeometry(QRect(180, 130, 311, 20))
        self.pushButton_get_video = QPushButton(self.page_4)
        self.pushButton_get_video.setObjectName(u"pushButton_get_video")
        self.pushButton_get_video.setGeometry(QRect(210, 310, 141, 51))
        self.pushButton_get_video.setFont(font)
        self.pushButton_get_video.setStyleSheet(u"background-color: rgb(216, 216, 216);")
        self.stackedWidget.addWidget(self.page_4)
        self.comboBox = QComboBox(self.centralwidget)
        self.comboBox.setObjectName(u"comboBox")
        self.comboBox.setGeometry(QRect(50, 590, 121, 22))
        self.comboBox.setStyleSheet(u"background-color: rgb(255, 255, 255);")
        self.pushButton_model = QPushButton(self.centralwidget)
        self.pushButton_model.setObjectName(u"pushButton_model")
        self.pushButton_model.setGeometry(QRect(700, 590, 91, 24))
        self.pushButton_model.setStyleSheet(u"background-color: rgb(255, 255, 255);")
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 918, 22))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        self.stackedWidget.setCurrentIndex(3)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.label_image.setText("")
        self.label_image_detect.setText("")
        self.pushButton_image.setText(QCoreApplication.translate("MainWindow", u"\u56fe\u50cf\u68c0\u6d4b", None))
        self.pushButton_open.setText(QCoreApplication.translate("MainWindow", u"\u5f00\u542f\u6444\u50cf\u5934", None))
        self.pushButton_close.setText(QCoreApplication.translate("MainWindow", u"\u5173\u95ed\u6444\u50cf\u5934", None))
        self.label_cap.setText("")
        self.label_cap_detect.setText("")
        self.label_video.setText("")
        self.label_video_detect.setText("")
        self.pushButton_video.setText(QCoreApplication.translate("MainWindow", u"\u89c6\u9891\u68c0\u6d4b", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"\u7f51\u5740\uff1a", None))
        self.pushButton_get_video.setText(QCoreApplication.translate("MainWindow", u"\u89c6\u9891\u83b7\u53d6", None))
        self.pushButton_model.setText(QCoreApplication.translate("MainWindow", u"\u6a21\u578b\u9009\u62e9", None))
    # retranslateUi

