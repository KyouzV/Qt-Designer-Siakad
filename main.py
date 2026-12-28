import sys
from pathlib import Path
from PyQt5 import QtCore, QtWidgets, uic

BASE = Path(__file__).resolve().parent


def load_page(filename, sidebar_width=0):
    """Load an existing UI and remove its duplicate navigation sidebar."""
    form = uic.loadUi(str(BASE / filename))
    if isinstance(form, QtWidgets.QMainWindow):
        page = form.takeCentralWidget()
        page.setStyleSheet(form.styleSheet())
    else:
        page = form

    sidebar = page.findChild(QtWidgets.QFrame, "sidebar")
    if sidebar is not None:
        sidebar.hide()
        if page.layout() is not None:
            page.layout().removeWidget(sidebar)
        sidebar.setParent(None)
        sidebar.deleteLater()

    # The older pages use absolute coordinates. Crop their sidebar area
    # without changing the original UI files or moving their widgets.
    if sidebar_width:
        width, height = page.width(), page.height()
        viewport = QtWidgets.QWidget()
        viewport.setMinimumSize(width - sidebar_width, height)
        page.setParent(viewport)
        page.move(-sidebar_width, 0)
        page.show()
        page = viewport

    scroll = QtWidgets.QScrollArea()
    scroll.setFrameShape(QtWidgets.QFrame.NoFrame)
    scroll.setWidgetResizable(True)
    scroll.setWidget(page)
    return scroll


class MainWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi(str(BASE / "mainwindow.ui"), self)

        pages = [
            ("dashboard.ui", 0, self.btnDashboard),
            ("profil_mahasiswa (1).ui", 245, self.btnMahasiswa),
            ("manajemenfinal.ui", 219, self.btnMatkul),
            ("krs_view.ui", 0, self.btnKrs),
        ]
        self.nav_buttons = []
        for index, (filename, offset, button) in enumerate(pages):
            self.pageStack.addWidget(load_page(filename, offset))
            self.nav_buttons.append(button)
            button.clicked.connect(lambda checked=False, i=index: self.show_page(i))
        self.show_page(0)

    def show_page(self, index):
        self.pageStack.setCurrentIndex(index)
        for i, button in enumerate(self.nav_buttons):
            button.setChecked(i == index)


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
