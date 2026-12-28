import sys
from pathlib import Path
from PyQt5 import QtWidgets, uic

BASE = Path(__file__).resolve().parent


class MainWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi(str(BASE / "mainwindow.ui"), self)

        # Navigasi sidebar ke halaman masing-masing
        navigation = {
            "btnDashboard": "pageDashboard",
            "btnMahasiswa": "pageMahasiswa",
            "btnMataKuliah": "pageMataKuliah",
            "btnKRS": "pageKRS",
            "btnLaporan": "pageLaporan",
            "btnProfil": "pageProfil",
        }

        for button_name, page_name in navigation.items():
            button = self.findChild(QtWidgets.QPushButton, button_name)
            page = self.findChild(QtWidgets.QWidget, page_name)

            if button is not None and page is not None:
                button.clicked.connect(
                    lambda checked=False, target=page: self.stackedPages.setCurrentWidget(target)
                )

        # Halaman awal
        self.stackedPages.setCurrentWidget(self.pageDashboard)


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
