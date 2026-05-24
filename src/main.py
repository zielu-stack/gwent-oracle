from PySide6.QtWidgets import QApplication
from src import gui

app = QApplication([])
window = gui.MainWindow()
window.show()
app.exec()
