from random import randint
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QPushButton, QLabel, QVBoxLayout, QWidget
colors = ['blue','white','green','yellow']
def givecolor():
    color = colors[randint(0,3)]
    text1.setText("Sənə uğur gətirəcək rəng")
    text2.setText(color)
def refresh():
    text1.setText("Rəngi öyrənmək üçün klikləyin")
    text2.setText("?")

app = QApplication([])
window = QWidget()

text1=QLabel("Rəngi öyrənmək üçün klikləyin")
text2=QLabel("?")
button1=QPushButton("Generasiya etmək")
button2=QPushButton("Yeniləmək")
button1.clicked.connect(givecolor)
button2.clicked.connect(refresh)

layout = QVBoxLayout()
window.setLayout(layout)
window.resize(800,600)
layout.addWidget(text1, alignment=Qt.AlignCenter)
layout.addWidget(text2, alignment=Qt.AlignCenter)
layout.addWidget(button1, alignment=Qt.AlignCenter)
layout.addWidget(button2, alignment=Qt.AlignCenter)
window.setWindowTitle("Reng reaktoru")
window.show()
app.exec_()