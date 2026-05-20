from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QVBoxLayout
app = QApplication([])
main_win = QWidget()
main_win.setWindowTitle("Qalib müəyyən edən")
main_win.resize(400,200)


line = QVBoxLayout()
main_win.setLayout(line)

main_win.show()
app.exec_()