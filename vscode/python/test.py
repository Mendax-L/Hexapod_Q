import sys
from PyQt5.QtWidgets import QMainWindow,QApplication
from PyQt5.QtCore import pyqtSignal, QObject
from Ui_test import Ui_MainWindow

class MyWindow(QMainWindow,Ui_MainWindow):

    signal_clicked = pyqtSignal()

    def __init__(self,parent =None):
        super(MyWindow,self).__init__(parent)
        self.setupUi(self)

        self.signal_clicked.connect(self.slot_clicked)
        
        
        self.pushButton_2.clicked.connect(self.slot_clicked_2)

    
    def on_pushButton_clicked(self):
        self.signal_clicked.emit()

    def slot_clicked(self):
        value = self.spinBox.value()
        self.spinBox.setValue(value+1)
    
    def slot_clicked_2(self):
        value = self.spinBox.value()
        self.spinBox.setValue(value+10)

if __name__ == "__main__":
    
    app = QApplication(sys.argv)
    myWin = MyWindow()
    myWin.show()
    sys.exit(app.exec_())
