import random,sys,string
from functools import partial
from PySide6.QtWidgets import QApplication,QMainWindow,QMessageBox
from ui_mainwindow import Ui_MainWindow

class Main(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.radioButton_standard.setChecked(True)
        self.ui.pushButton_generate.clicked.connect(partial(self.generate))
    
    def generate(self):
        if self.ui.radioButton_standard.isChecked():
            chars = string.ascii_letters
            length = 8
        elif self.ui.radioButton_extra.isChecked():
            chars = string.ascii_letters + string.digits
            length = 12
        else:
            chars = string.ascii_letters + string.digits + string.punctuation
            length = 20
        result = ''.join(random.choice(chars) for _ in range(length))
        self.ui.textEdit_result.setText(result)
        QApplication.clipboard().setText(result)
        QMessageBox.information(self, "Copied", "Password copied to clipboard!")

app = QApplication(sys.argv)
main = Main()
main.show()
app.exec()