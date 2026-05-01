import os, configparser, time, threading, ffmpeg, subprocess, json
from datetime import datetime
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import QWidget, QLabel, QMainWindow, QFileDialog
from PyQt5.QtGui import QIntValidator, QFontDatabase, QIcon
from PyQt5.QtCore import pyqtSignal

ffmpeg_path = os.path.join(os.path.dirname(__file__), 'bin', 'ffmpeg')
ffprobe_path = os.path.join(os.path.dirname(__file__), 'bin', 'ffprobe')

def get_script_directory():
    if getattr(sys, 'frozen', False):  # check if the application is a bundled executable
        # For bundled executables (e.g., PyInstaller or cx_Freeze)
        script_dir = os.path.dirname(sys.executable)
    else:
        # For regular Python script
        script_dir = os.path.dirname(os.path.realpath(sys.argv[0]))
    return script_dir

class Ui_Options(QWidget):

    def resource_path(self, relative_path):
        """ Get absolute path to resource, works for dev and for PyInstaller """
        try:
            # PyInstaller creates a temp folder and stores path in _MEIPASS
            base_path = sys._MEIPASS
        except Exception:
            base_path = os.path.abspath(".")
        return os.path.join(base_path, relative_path)

    def setupUi(self, Dialog):
        QFontDatabase.addApplicationFont(self.resource_path("Satoshi-Bold.otf"))
        self.setWindowIcon(QIcon(self.resource_path('icon.ico')))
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
        self.lnEdit_decKey_2.setValidator(QIntValidator(1, 999999999))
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
        self.lnEdit_decKey_3.setValidator(QIntValidator(1, 999999999))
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

        self.pushButton_6.clicked.connect(self.browseSaveDir)

    def browseSaveDir(self):
        options = QFileDialog.Options()
        options |= QFileDialog.ShowDirsOnly

        folder_path = QFileDialog.getExistingDirectory(self, "Select Directory", options=options)

        self.lnEdit_decKey.setText(folder_path)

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

class DropHere(QLabel):
    fileDropped = pyqtSignal(str)

    def resource_path(self, relative_path):
        """ Get absolute path to resource, works for dev and for PyInstaller """
        try:
            # PyInstaller creates a temp folder and stores path in _MEIPASS
            base_path = sys._MEIPASS
        except Exception:
            base_path = os.path.abspath(".")
        return os.path.join(base_path, relative_path)

    def __init__(self):
        super().__init__()
        self.setWindowIcon(QIcon(self.resource_path('icon.ico')))
        QFontDatabase.addApplicationFont(self.resource_path("Satoshi-Bold.otf"))
        self.setAcceptDrops(True)
        self.setStyleSheet("color: white;\n"
"font-family: \"Satoshi\";\n"
"font-size: 15px;\n"
"font-weight: bold;\n"
"\n"
"border: 2px dashed #aaa;\n"
"\n"
"margin: 5px;")
        self.setAlignment(QtCore.Qt.AlignCenter)

    def dragEnterEvent(self, event):
        if self.is_video(event.mimeData()):
            event.acceptProposedAction()
        else:
            event.ignore()

    def dragMoveEvent(self, event):
        if self.is_video(event.mimeData()):
            event.acceptProposedAction()
        else:
            event.ignore()

    def dropEvent(self, event):
        if event.mimeData().hasUrls():
            event.setDropAction(QtCore.Qt.CopyAction)
            event.acceptProposedAction()

            filepath = event.mimeData().urls()[0].toLocalFile()

            self.fileDropped.emit(filepath)
        else:
            event.ignore()

    def is_video(self, mime_data):
        if mime_data.hasUrls():
            for url in mime_data.urls():
                if url.isLocalFile():
                    file_path = url.toLocalFile()
                    if file_path.lower().endswith(('.mp4', '.mkv', '.avi', '.mov', '.flv', '.wmv', '.m4v')):
                        return True
        return False



class Ui_MainWindow(QMainWindow):
    def resource_path(self, relative_path):
        """ Get absolute path to resource, works for dev and for PyInstaller """
        try:
            # PyInstaller creates a temp folder and stores path in _MEIPASS
            base_path = sys._MEIPASS
        except Exception:
            base_path = os.path.abspath(".")
        return os.path.join(base_path, relative_path)
    def setupUi(self, MainWindow):
        self.setWindowIcon(QIcon(self.resource_path('icon.ico')))
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(600, 600)
        MainWindow.setStyleSheet("background-color: rgb(51, 51, 51);")
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.centralwidget.setAcceptDrops(True)
        self.verticalLayout = QtWidgets.QVBoxLayout(self.centralwidget)
        self.verticalLayout.setContentsMargins(0, 0, 0, 10)
        self.verticalLayout.setObjectName("verticalLayout")
        self.verticalLayout_3 = QtWidgets.QVBoxLayout()
        self.verticalLayout_3.setObjectName("verticalLayout_3")
        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setMinimumSize(QtCore.QSize(0, 35))
        self.label.setMaximumSize(QtCore.QSize(16777215, 35))
        font = QtGui.QFont()
        QFontDatabase.addApplicationFont(self.resource_path("Satoshi-Bold.otf"))
        font.setFamily("Satoshi")
        font.setPointSize(16)
        font.setBold(True)
        font.setWeight(75)
        self.label.setFont(font)
        self.label.setLayoutDirection(QtCore.Qt.LeftToRight)
        self.label.setStyleSheet(":enabled {\n"
"    background-color: #EF8A17;\n"
"    color: white;\n"
"}")
        self.label.setAlignment(QtCore.Qt.AlignCenter)
        self.label.setObjectName("label")
        self.verticalLayout_3.addWidget(self.label)
        spacerItem = QtWidgets.QSpacerItem(0, 5, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding)
        self.verticalLayout_3.addItem(spacerItem)
        self.horizontalLayout = QtWidgets.QHBoxLayout()
        self.horizontalLayout.setObjectName("horizontalLayout")
        spacerItem1 = QtWidgets.QSpacerItem(20, 0, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.horizontalLayout.addItem(spacerItem1)
        self.btnOptions = QtWidgets.QPushButton(self.centralwidget)
        self.btnOptions.setMinimumSize(QtCore.QSize(100, 25))
        self.btnOptions.setMaximumSize(QtCore.QSize(16777215, 16777215))
        font = QtGui.QFont()
        font.setFamily("Satoshi")
        font.setPointSize(10)
        font.setBold(True)
        font.setWeight(75)
        self.btnOptions.setFont(font)
        self.btnOptions.setStyleSheet(":enabled {\n"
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
"::hover {\n"
"    background-color: #EF8A17;\n"
"    color: white;\n"
"}")
        self.btnOptions.setObjectName("btnOptions")
        self.horizontalLayout.addWidget(self.btnOptions)
        spacerItem2 = QtWidgets.QSpacerItem(20, 0, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.horizontalLayout.addItem(spacerItem2)
        self.verticalLayout_3.addLayout(self.horizontalLayout)
        self.horizontalLayout_2 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_2.setObjectName("horizontalLayout_2")
        self.dropHere = DropHere()
        self.dropHere.setObjectName("dropHere")
        self.horizontalLayout_2.addWidget(self.dropHere)
        self.verticalLayout_3.addLayout(self.horizontalLayout_2)
        self.verticalLayout_3.setStretch(3, 1)
        self.verticalLayout.addLayout(self.verticalLayout_3)
        self.horizontalLayout_4 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_4.setContentsMargins(-1, 0, -1, -1)
        self.horizontalLayout_4.setObjectName("horizontalLayout_4")
        self.lbl_Status = QtWidgets.QLabel(self.centralwidget)
        font = QtGui.QFont()
        font.setFamily("Satoshi")
        font.setPointSize(12)
        font.setBold(True)
        font.setWeight(75)
        self.lbl_Status.setFont(font)
        self.lbl_Status.setStyleSheet("color: white;\n"
"font-weight: bold;\n"
"font-family: \"Satoshi\";\n"
"margin-left: 10px;")
        self.lbl_Status.setAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignVCenter)
        self.lbl_Status.setObjectName("lbl_Status")
        self.horizontalLayout_4.addWidget(self.lbl_Status)
        self.btnBrowse = QtWidgets.QPushButton(self.centralwidget)
        self.btnBrowse.setMinimumSize(QtCore.QSize(120, 27))
        self.btnBrowse.setMaximumSize(QtCore.QSize(120, 27))
        font = QtGui.QFont()
        font.setFamily("Satoshi")
        font.setPointSize(11)
        font.setBold(True)
        font.setWeight(75)
        self.btnBrowse.setFont(font)
        self.btnBrowse.setStyleSheet(":enabled {\n"
"    /*background-color: #F75D59;*/\n"
"    background-color: white;\n"
"    color: black;\n"
"    border-radius: 10px;\n"
"    margin-right: 10px;\n"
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
"    margin-right: 10px;\n"
"}")
        self.btnBrowse.setObjectName("btnBrowse")
        self.horizontalLayout_4.addWidget(self.btnBrowse)
        self.verticalLayout.addLayout(self.horizontalLayout_4)
        self.horizontalLayout_3 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_3.setObjectName("horizontalLayout_3")
        self.btnCompress = QtWidgets.QPushButton(self.centralwidget)
        self.btnCompress.setEnabled(True)
        self.btnCompress.setMinimumSize(QtCore.QSize(200, 55))
        self.btnCompress.setMaximumSize(QtCore.QSize(200, 55))
        font = QtGui.QFont()
        font.setFamily("Satoshi")
        font.setPointSize(17)
        font.setBold(True)
        font.setWeight(75)
        self.btnCompress.setFont(font)
        self.btnCompress.setStyleSheet(":enabled {\n"
"    /*background-color: #F75D59;*/\n"
"    background-color: white;\n"
"    color: black;\n"
"    border-radius: 20px;\n"
"}\n"
"\n"
"::hover {\n"
"    background-color: #EF8A17;\n"
"    color: white;\n"
"}\n"
"\n"
":disabled {\n"
"    background-color: lightgray;\n"
"    border-radius: 20px;\n"
"}\n"
"\n"
"::checked {\n"
"    background-color: #7a4052;\n"
"    color: #fbcedc;\n"
"}")
        self.btnCompress.setObjectName("btnCompress")
        self.horizontalLayout_3.addWidget(self.btnCompress)
        self.verticalLayout.addLayout(self.horizontalLayout_3)
        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

        self.dropHere.fileDropped.connect(self.fileDropped)

        self.startScript()

        self.w.lnEdit_decKey.textChanged.connect(self.updateOptions)
        self.w.lnEdit_decKey_2.textChanged.connect(self.updateOptions)
        self.w.lnEdit_decKey_3.textChanged.connect(self.updateOptions)
        self.w.lnEdit_decKey_2.editingFinished.connect(self.valEditFinished)
        self.w.lnEdit_decKey_3.editingFinished.connect(self.valEditFinished)

        self.btnOptions.clicked.connect(self.ShowOptions)
        self.btnBrowse.clicked.connect(self.browseFile)
        self.btnCompress.clicked.connect(self.startCompression)

    def startScript(self):
        self.w = Ui_Options()
        self.w.setupUi(self.w)
        self.w.lbl_pathInvalid.setVisible(False)
        self.config = configparser.ConfigParser()
        self.compressing = False

        self.validPath = False
        self.selectedFile = ""

        self.validate()

        self.readOptions()

    def fileDropped(self, filepath):
        self.dropHere.setText(filepath)
        self.selectedFile = filepath
        self.updateStatus("File selected")

        self.validate()

    def browseFile(self):
        options = QFileDialog.Options()

        file_filter = "Video files (*.mp4 *.mkv *.avi *.mov *.flv *.wmv *.m4v)"
        selected_file, _ = QFileDialog.getOpenFileName(self, "Select Video File", "", file_filter, options=options)
        print(selected_file)

        self.fileDropped(selected_file)

    def updateStatus(self, text):
        self.lbl_Status.setText(f'Status: {text}')

    def ShowOptions(self):
        self.setOptions()

        if not self.w.isVisible():
            self.g = self.pos().x()
            self.w.move(self.pos().x() + int(self.width() / 2) - int(self.w.width() / 2),
                        self.pos().y() + int(self.height() / 2) - int(self.w.height() / 2))
        self.w.show()
        self.w.raise_()
        self.w.activateWindow()
        self.w.showNormal()

    def isInt(self, value):
        try:
            int(value)
            return True
        except ValueError:
            return False

    def setValidPath(self, value):
        self.w.lbl_pathInvalid.setVisible(not value)
        self.validPath = value

        self.validate()

    def validate(self):
        correct = False
        if self.validPath and os.path.isfile(self.selectedFile):
            correct = True

        if self.compressing:
            correct = False

        self.btnCompress.setDisabled(not correct)

    def startCompression(self):
        self.compressing = True

        self.w.lnEdit_decKey.setDisabled(True)
        self.w.lnEdit_decKey_2.setDisabled(True)
        self.w.lnEdit_decKey_3.setDisabled(True)
        self.w.pushButton_6.setDisabled(True)
        self.btnCompress.setDisabled(True)
        self.btnBrowse.setDisabled(True)

        self.updateStatus("Compressing...")

        self.thread = threading.Thread(target=self.compress)
        self.thread.daemon = True
        self.thread.start()

    def compress(self):
        splitFilename = os.path.splitext(os.path.basename(self.selectedFile))
        outputFilepath = (os.path.join(self.config["Options"]["save_dir"], f"{splitFilename[0]}_{int(time.time())}{splitFilename[1]}").replace("\\", "/"))

        try:
            min_audio_bitrate = int(self.config["Options"]["min_bitrate"])
            max_audio_bitrate = 256000
            target_size = int(self.config["Options"]["target_size"]) * 1024

            cmd_ffprobe = [
                ffprobe_path,
                '-v', 'error',
                '-print_format', 'json',
                '-show_format',
                '-show_streams',
                self.selectedFile
            ]

            startupinfo = subprocess.STARTUPINFO()
            startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW
            startupinfo.wShowWindow = subprocess.SW_HIDE

            result = subprocess.run(cmd_ffprobe, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                    startupinfo=startupinfo, creationflags=subprocess.CREATE_NO_WINDOW)

            probe = json.loads(result.stdout)

            duration = float(probe['format']['duration'])

            audio_bitrate = float(next((s for s in probe['streams'] if s['codec_type'] == 'audio'), None)['bit_rate'])

            target_total_bitrate = (target_size * 1024 * 8) / (1.073741824 * duration)

            if 10 * audio_bitrate > target_total_bitrate:
                audio_bitrate = target_total_bitrate / 10
                if audio_bitrate < min_audio_bitrate < target_total_bitrate:
                    audio_bitrate = min_audio_bitrate
                elif audio_bitrate > max_audio_bitrate:
                    audio_bitrate = max_audio_bitrate

            video_bitrate = target_total_bitrate - audio_bitrate

            cmd_pass1 = [
                ffmpeg_path,
                '-i', self.selectedFile,
                '-c:v', 'libx264',
                '-b:v', str(video_bitrate),
                '-pass', '1',
                '-f', 'mp4',
                'NUL'  # Output to null device (os.devnull equivalent on Windows)
            ]

            cmd_pass2 = [
                ffmpeg_path,
                '-i', self.selectedFile,
                '-c:v', 'libx264',
                '-b:v', str(video_bitrate),
                '-pass', '2',
                '-c:a', 'aac',
                '-b:a', str(audio_bitrate),
                outputFilepath
            ]

            subprocess.run(cmd_pass1, stdout=subprocess.PIPE, stderr=subprocess.PIPE, startupinfo=startupinfo, creationflags=subprocess.CREATE_NO_WINDOW)
            subprocess.run(cmd_pass2, stdout=subprocess.PIPE, stderr=subprocess.PIPE, startupinfo=startupinfo, creationflags=subprocess.CREATE_NO_WINDOW)
            self.updateStatus("Success!")
        except Exception as e:
            print(e)
            self.updateStatus("Error occurred")

        self.w.lnEdit_decKey.setDisabled(False)
        self.w.lnEdit_decKey_2.setDisabled(False)
        self.w.lnEdit_decKey_3.setDisabled(False)
        self.w.pushButton_6.setDisabled(False)
        self.btnCompress.setDisabled(False)
        self.btnBrowse.setDisabled(False)

        self.compressing = False

    def updateOptions(self):
        try:
            val = int(self.w.lnEdit_decKey_2.text())
            err = False
        except ValueError:
            err = True
            val = 1

        if not err:
            if val < 1:
                val = 1
            if val > 256000:
                val = 256000
            self.w.lnEdit_decKey_2.setText(str(val))
            self.config["Options"]["min_bitrate"] = str(val)

        try:
            val2 = int(self.w.lnEdit_decKey_3.text())
            err2 = False
        except ValueError:
            err2 = True
            val2 = 1

        if not err2:
            if val2 < 1:
                val2 = 1
            self.w.lnEdit_decKey_3.setText(str(val2))
            self.config["Options"]["target_size"] = str(val2)

        path = self.w.lnEdit_decKey.text()
        if not os.path.isdir(path):
            self.setValidPath(False)
        else:
            self.setValidPath(True)

        self.config['Options']['save_dir'] = path
        with open('options.ini', 'w') as configfile:
            self.config.write(configfile)
            configfile.close()

    def valEditFinished(self):
        if int(self.w.lnEdit_decKey_2.text()) < 1:
            self.w.lnEdit_decKey_2.setText('1')

        if int(self.w.lnEdit_decKey_3.text()) < 1:
            self.w.lnEdit_decKey_3.setText('1')

    def readOptions(self):
        if not os.path.isfile("options.ini"):
            self.createOptions()
        else:
            self.config.read('options.ini')
            if not (self.config.has_section('Options')
                    and self.config.has_option('Options', 'min_bitrate')
                    and self.config.has_option('Options', 'save_dir')
                    and self.config.has_option('Options', 'target_size')):
                self.createOptions()
                return

            fixes = False

            if not self.isInt(self.config["Options"]["min_bitrate"]):
                fixes = True
                self.config['Options']['min_bitrate'] = '48000'
            else:
                if int(self.config['Options']['min_bitrate']) < 1:
                    fixes = True
                    self.config['Options']['min_bitrate'] = '1'
                if int(self.config['Options']['min_bitrate']) > 256000:
                    fixes = True
                    self.config['Options']['min_bitrate'] = '256000'

            if not self.isInt(self.config["Options"]["target_size"]):
                fixes = True
                self.config['Options']['target_size'] = '25'
            else:
                if int(self.config['Options']['target_size']) < 1:
                    fixes = True
                    self.config['Options']['target_size'] = '1'

            if fixes:
                with open('options.ini', 'w') as configfile:
                    self.config.write(configfile)
                    configfile.close()
                self.readOptions()
            else:
                self.setOptions()

    def setOptions(self):
        self.w.lnEdit_decKey_2.setText(f'{self.config["Options"]["min_bitrate"]}')
        self.w.lnEdit_decKey_3.setText(f'{self.config["Options"]["target_size"]}')
        self.w.lnEdit_decKey.setText(f'{self.config["Options"]["save_dir"]}')

        if not os.path.isdir(self.config['Options']['save_dir']):
            self.setValidPath(False)
        else:
            self.setValidPath(True)

    def createOptions(self):
        self.config = configparser.ConfigParser()
        self.config['Options'] = {
            'min_bitrate': '48000',
            'target_size': '25',
            'save_dir': f'{str(get_script_directory()).replace("\\", "/")}',
        }

        with open('options.ini', 'w') as configfile:
            self.config.write(configfile)
            configfile.close()

    def closeEvent(self, event):
        self.w.close()

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Video compressor"))
        self.label.setText(_translate("MainWindow", "Video compressor"))
        self.btnOptions.setText(_translate("MainWindow", "Options"))
        self.dropHere.setText(_translate("MainWindow", "-- Drop File Here --"))
        self.lbl_Status.setText(_translate("MainWindow", "Status: Idling"))
        self.btnBrowse.setText(_translate("MainWindow", "Browse"))
        self.btnCompress.setText(_translate("MainWindow", "Compress"))

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    ui = Ui_MainWindow()
    ui.setupUi(ui)
    ui.show()
    sys.exit(app.exec_())
