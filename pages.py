from pathlib import Path
from PyQt5 import QtWidgets, uic

BASE = Path(__file__).resolve().parent


class UiPage(QtWidgets.QWidget):
    filename = ""

    def __init__(self, parent=None):
        super().__init__(parent)
        form = uic.loadUi(str(BASE / self.filename))
        if isinstance(form, QtWidgets.QMainWindow):
            page = form.takeCentralWidget()
            page.setStyleSheet(form.styleSheet())
        else:
            page = form

        sidebar = page.findChild(QtWidgets.QFrame, "sidebar")
        if sidebar is not None:
            sidebar.hide()

        layout = QtWidgets.QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        scroll = QtWidgets.QScrollArea()
        scroll.setFrameShape(QtWidgets.QFrame.NoFrame)
        scroll.setWidgetResizable(True)
        scroll.setWidget(page)
        layout.addWidget(scroll)


class DashboardPage(UiPage):
    filename = "dashboard.ui"


class MahasiswaPage(UiPage):
    filename = "profil_mahasiswa (1).ui"


class MatkulPage(UiPage):
    filename = "manajemenfinal.ui"


class KrsPage(UiPage):
    filename = "krs_view.ui"


class SearchPage(UiPage):
    filename = "pencarian.ui"


class ReportPage(UiPage):
    filename = "laporan.ui"
