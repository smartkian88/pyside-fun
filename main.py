from PySide6.QtWidgets import QApplication, QWidget
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
import sys


class MyWindow:
    def __init__(self):
        loader = QUiLoader()
        file = QFile("inter.ui")
        file.open(QFile.OpenModeFlag.ReadOnly)
        self.ui = loader.load(file)
        file.close()

    def show(self):
        self.ui.show()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyWindow()
    window.show()
    sys.exit(app.exec())