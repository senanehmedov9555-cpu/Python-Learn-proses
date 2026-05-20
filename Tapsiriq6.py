from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication,QWidget,QPushButton , QLabel, QVBoxLayout
def changetexts():
    text1.setText("Siz öz tətbiqinizi yaratdınız")
    text2.setText("Təbrik edirik")
app = QApplication([])
win = QWidget()
win.setWindowTitle("Tapsiriq6")

text1 = QLabel("?")
text2 = QLabel("?")
button = QPushButton("Mətni göndər")
button.clicked.connect(changetexts)
line1 = QVBoxLayout()
line1.addWidget(text1, alignment = Qt.AlignCenter)
line1.addWidget(text2, alignment = Qt.AlignCenter)
line1.addWidget(button, alignment = Qt.AlignCenter)
win.setLayout(line1)
win.show()
app.exec_()