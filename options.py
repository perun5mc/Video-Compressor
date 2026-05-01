from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_Dialog(object):
    def setupUi(self, Dialog):
        Dialog.setObjectName("Dialog")
        Dialog.resize(400, 200)
        Dialog.setMinimumSize(QtCore.QSize(400, 200))
        Dialog.setMaximumSize(QtCore.QSize(400, 200))
        self.lbl_passwd = QtWidgets.QLabel(Dialog)
        self.lbl_passwd.setGeometry(QtCore.QRect(20, 20, 261, 21))
        font = QtGui.QFont()
        font.setFamily("Satoshi")
        font.setPointSize(11)
        font.setBold(True)
        font.setWeight(75)
        self.lbl_passwd.setFont(font)
        self.lbl_passwd.setStyleSheet(":enabled {\n"
"        color: white;\n"
"}")
        self.lbl_passwd.setObjectName("lbl_passwd")
        self.lnEdit_decKey = QtWidgets.QLineEdit(Dialog)
        self.lnEdit_decKey.setEnabled(True)
        self.lnEdit_decKey.setGeometry(QtCore.QRect(20, 143, 301, 20))
        font = QtGui.QFont()
        font.setFamily("Satoshi")
        font.setPointSize(11)
        font.setBold(True)
        font.setWeight(75)
        self.lnEdit_decKey.setFont(font)
        self.lnEdit_decKey.setAutoFillBackground(False)
        self.lnEdit_decKey.setStyleSheet(":enabled {\n"
"    background-color: #777;\n"
"    color: white;\n"
"    border-radius: 5px;\n"
"    padding-left: 3px;\n"
"}\n"
"\n"
":disabled {\n"
"    border-radius: 5px;\n"
"    padding-left: 3px;\n"
"    background-color: lightgray;\n"
"}")
        self.lnEdit_decKey.setInputMethodHints(QtCore.Qt.ImhNone)
        self.lnEdit_decKey.setEchoMode(QtWidgets.QLineEdit.Normal)
        self.lnEdit_decKey.setPlaceholderText("")
        self.lnEdit_decKey.setClearButtonEnabled(False)
        self.lnEdit_decKey.setObjectName("lnEdit_decKey")
        self.background = QtWidgets.QTextBrowser(Dialog)
        self.background.setGeometry(QtCore.QRect(-10, -10, 420, 300))
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Fixed, QtWidgets.QSizePolicy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.background.sizePolicy().hasHeightForWidth())
        self.background.setSizePolicy(sizePolicy)
        self.background.setMinimumSize(QtCore.QSize(420, 300))
        self.background.setMaximumSize(QtCore.QSize(420, 300))
        font = QtGui.QFont()
        font.setBold(True)
        font.setWeight(75)
        self.background.setFont(font)
        self.background.setStyleSheet("background-color: rgb(51, 51, 51);")
        self.background.setObjectName("background")
        self.pushButton_6 = QtWidgets.QPushButton(Dialog)
        self.pushButton_6.setEnabled(True)
        self.pushButton_6.setGeometry(QtCore.QRect(330, 143, 61, 21))
        font = QtGui.QFont()
        font.setFamily("Satoshi")
        font.setPointSize(9)
        font.setBold(True)
        font.setWeight(75)
        self.pushButton_6.setFont(font)
        self.pushButton_6.setStyleSheet(":enabled {\n"
"    /*background-color: #F75D59;*/\n"
"    background-color: white;\n"
"    color: black;\n"
"    border-radius: 10px;\n"
"}\n"
"\n"
"::hover {\n"
"    background-color: #EF8A17;\n"
"    color: white;\n"
"}\n"
"\n"
":disabled {\n"
"    background-color: lightgray;\n"
"    border-radius: 10px;\n"
"}")
        self.pushButton_6.setObjectName("pushButton_6")
        self.lnEdit_decKey_2 = QtWidgets.QLineEdit(Dialog)
        self.lnEdit_decKey_2.setEnabled(True)
        self.lnEdit_decKey_2.setGeometry(QtCore.QRect(20, 43, 301, 20))
        font = QtGui.QFont()
        font.setFamily("Satoshi")
        font.setPointSize(11)
        font.setBold(True)
        font.setWeight(75)
        self.lnEdit_decKey_2.setFont(font)
        self.lnEdit_decKey_2.setAutoFillBackground(False)
        self.lnEdit_decKey_2.setStyleSheet(":enabled {\n"
"    background-color: #777;\n"
"    color: white;\n"
"    border-radius: 5px;\n"
"    padding-left: 3px;\n"
"}\n"
"\n"
":disabled {\n"
"    border-radius: 5px;\n"
"    padding-left: 3px;\n"
"    background-color: lightgray;\n"
"}")
        self.lnEdit_decKey_2.setInputMethodHints(QtCore.Qt.ImhNone)
        self.lnEdit_decKey_2.setEchoMode(QtWidgets.QLineEdit.Normal)
        self.lnEdit_decKey_2.setPlaceholderText("")
        self.lnEdit_decKey_2.setClearButtonEnabled(False)
        self.lnEdit_decKey_2.setObjectName("lnEdit_decKey_2")
        self.lbl_passwd_2 = QtWidgets.QLabel(Dialog)
        self.lbl_passwd_2.setGeometry(QtCore.QRect(20, 120, 261, 21))
        font = QtGui.QFont()
        font.setFamily("Satoshi")
        font.setPointSize(11)
        font.setBold(True)
        font.setWeight(75)
        self.lbl_passwd_2.setFont(font)
        self.lbl_passwd_2.setStyleSheet(":enabled {\n"
"        color: white;\n"
"}")
        self.lbl_passwd_2.setObjectName("lbl_passwd_2")
        self.lbl_pathInvalid = QtWidgets.QLabel(Dialog)
        self.lbl_pathInvalid.setGeometry(QtCore.QRect(210, 163, 111, 21))
        font = QtGui.QFont()
        font.setFamily("Satoshi")
        font.setPointSize(11)
        font.setBold(True)
        font.setWeight(75)
        self.lbl_pathInvalid.setFont(font)
        self.lbl_pathInvalid.setStyleSheet(":enabled {\n"
"        color: white;\n"
"}")
        self.lbl_pathInvalid.setAlignment(QtCore.Qt.AlignRight|QtCore.Qt.AlignTrailing|QtCore.Qt.AlignVCenter)
        self.lbl_pathInvalid.setObjectName("lbl_pathInvalid")
        self.lnEdit_decKey_3 = QtWidgets.QLineEdit(Dialog)
        self.lnEdit_decKey_3.setEnabled(True)
        self.lnEdit_decKey_3.setGeometry(QtCore.QRect(20, 93, 301, 20))
        font = QtGui.QFont()
        font.setFamily("Satoshi")
        font.setPointSize(11)
        font.setBold(True)
        font.setWeight(75)
        self.lnEdit_decKey_3.setFont(font)
        self.lnEdit_decKey_3.setAutoFillBackground(False)
        self.lnEdit_decKey_3.setStyleSheet(":enabled {\n"
"    background-color: #777;\n"
"    color: white;\n"
"    border-radius: 5px;\n"
"    padding-left: 3px;\n"
"}\n"
"\n"
":disabled {\n"
"    border-radius: 5px;\n"
"    padding-left: 3px;\n"
"    background-color: lightgray;\n"
"}")
        self.lnEdit_decKey_3.setInputMethodHints(QtCore.Qt.ImhNone)
        self.lnEdit_decKey_3.setEchoMode(QtWidgets.QLineEdit.Normal)
        self.lnEdit_decKey_3.setPlaceholderText("")
        self.lnEdit_decKey_3.setClearButtonEnabled(False)
        self.lnEdit_decKey_3.setObjectName("lnEdit_decKey_3")
        self.lbl_passwd_3 = QtWidgets.QLabel(Dialog)
        self.lbl_passwd_3.setGeometry(QtCore.QRect(20, 70, 261, 21))
        font = QtGui.QFont()
        font.setFamily("Satoshi")
        font.setPointSize(11)
        font.setBold(True)
        font.setWeight(75)
        self.lbl_passwd_3.setFont(font)
        self.lbl_passwd_3.setStyleSheet(":enabled {\n"
"        color: white;\n"
"}")
        self.lbl_passwd_3.setObjectName("lbl_passwd_3")
        self.background.raise_()
        self.lbl_passwd.raise_()
        self.lnEdit_decKey.raise_()
        self.pushButton_6.raise_()
        self.lnEdit_decKey_2.raise_()
        self.lbl_passwd_2.raise_()
        self.lbl_pathInvalid.raise_()
        self.lnEdit_decKey_3.raise_()
        self.lbl_passwd_3.raise_()

        self.retranslateUi(Dialog)
        QtCore.QMetaObject.connectSlotsByName(Dialog)

    def retranslateUi(self, Dialog):
        _translate = QtCore.QCoreApplication.translate
        Dialog.setWindowTitle(_translate("Dialog", "Dialog"))
        self.lbl_passwd.setText(_translate("Dialog", "Minimum audio bitrate:"))
        self.lnEdit_decKey.setText(_translate("Dialog", "C:\\Users\\User\\123"))
        self.pushButton_6.setText(_translate("Dialog", "Browse"))
        self.lnEdit_decKey_2.setText(_translate("Dialog", "48000"))
        self.lbl_passwd_2.setText(_translate("Dialog", "File save path:"))
        self.lbl_pathInvalid.setText(_translate("Dialog", "Path invalid!"))
        self.lnEdit_decKey_3.setText(_translate("Dialog", "25"))
        self.lbl_passwd_3.setText(_translate("Dialog", "Target size (in MB):"))


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    Dialog = QtWidgets.QDialog()
    ui = Ui_Dialog()
    ui.setupUi(Dialog)
    Dialog.show()
    sys.exit(app.exec_())
