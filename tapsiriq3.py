from PyQt5.QtCore import Qt 
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QVBoxLayout

app = QApplication([])
main_win = QWidget()
main_win.setWindowTitle("Pnecere tetbiqi")
main_win.resize(1000,600)
main_win.move(500,300)
 
main_win.show()
app.exec_()