from random import randint
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QPushButton, QLabel, QVBoxLayout, QWidget

nums = []
def showwinner():
    num = randint(0,100)
    while num in nums:
        num = randint(0, 100)
    nums.append(num)

    text2.setText(str(num))
    text1.setText("Qalib:")
app = QApplication([])
win = QWidget()
win.setWindowTitle("Qalib")
text1 = QLabel("Qalibi öyrənmək üçün klikləyin")
text2 = QLabel("?")
button = QPushButton("Generasiya etmək")
button.clicked.connect(showwinner)

line1 = QVBoxLayout()
line1.addWidget(text1, alignment = Qt.AlignCenter)
line1.addWidget(text2, alignment = Qt.AlignCenter)
line1.addWidget(button, alignment = Qt.AlignCenter)
win.setLayout(line1)
win.show()
app.exec()
