from pathlib import Path
from PyQt5 import QtWidgets, uic

BASE = Path(__file__).resolve().parent


class UiPage(QtWidgets.QWidget):
    filename = ""
    sidebar_width = 0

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
            if page.layout() is not None:
                page.layout().removeWidget(sidebar)
                sidebar.hide()
            else:
                sidebar.hide()

        layout = QtWidgets.QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        scroll = QtWidgets.QScrollArea()
        scroll.setFrameShape(QtWidgets.QFrame.NoFrame)
        scroll.setWidgetResizable(True)
        layout.addWidget(scroll)

        if self.sidebar_width:
            # The original forms use absolute positions. Keep their content
            # intact and scroll when the window is smaller than the form.
            width, height = page.width(), page.height()
            page.setMinimumSize(width, height)
            page.setMaximumSize(16777215, 16777215)
            viewport = QtWidgets.QWidget()
            viewport.setMinimumSize(width - self.sidebar_width, height)
            page.setParent(viewport)
            page.move(-self.sidebar_width, 0)
            scroll.setWidget(viewport)
        else:
            if self.filename == "krs_view.ui":
                page.setMinimumSize(page.size())
            scroll.setWidget(page)


class DashboardPage(UiPage):
    filename = "dashboard.ui"


class MahasiswaPage(UiPage):
    filename = "profil_mahasiswa (1).ui"
    sidebar_width = 245


class MatkulPage(UiPage):
    filename = "manajemenfinal.ui"
    sidebar_width = 219


class KrsPage(UiPage):
    filename = "krs_view.ui"


class SearchPage(UiPage):
    filename = "pencarian.ui"


class ReportPage(UiPage):
    filename = "laporan.ui"
