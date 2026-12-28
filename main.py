import sys
from pathlib import Path
from PyQt5 import QtWidgets, uic

BASE = Path(__file__).resolve().parent


class MainWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi(str(BASE / "mainwindow.ui"), self)

        self.menu = [
            self.btnDashboard,
            self.btnMahasiswa,
            self.btnMatkul,
            self.btnKrs,
            self.btnCari,
            self.btnLaporan,
        ]

        for index, button in enumerate(self.menu):
            button.clicked.connect(lambda checked=False, i=index: self.show_page(i))

        dashboard = self.dashboardPage
        links = {
            "dashboardbtn": 0,
            "datamahasiswabtn": 1,
            "matkulbtn": 2,
            "krsbtn": 3,
            "srcandlaporbtn": 4,
        }
        for name, index in links.items():
            button = dashboard.findChild(QtWidgets.QPushButton, name)
            if button is not None:
                button.clicked.connect(lambda checked=False, i=index: self.show_page(i))

        self.show_page(0)

    def show_page(self, index):
        self.pageStack.setCurrentIndex(index)
        for i, button in enumerate(self.menu):
            button.setChecked(i == index)


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
