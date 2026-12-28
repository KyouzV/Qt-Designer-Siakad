import sys
from pathlib import Path
from PyQt5 import QtWidgets, uic

BASE = Path(__file__).resolve().parent


def load_page(filename, sidebar_width=0, layout_sidebar=False):
    form = uic.loadUi(str(BASE / filename))
    if isinstance(form, QtWidgets.QMainWindow):
        page = form.takeCentralWidget()
        page.setStyleSheet(form.styleSheet())
    else:
        page = form

    sidebar = page.findChild(QtWidgets.QFrame, "sidebar")
    if sidebar is not None:
        sidebar.hide()
        if layout_sidebar and page.layout() is not None:
            page.layout().removeWidget(sidebar)
        sidebar.setParent(None)
        sidebar.deleteLater()

    if layout_sidebar:
        return page

    # Keep the original UI size and crop only its old sidebar.
    # Scroll instead of stretching the widgets.
    width = page.width()
    height = page.height()
    page.setParent(None)
    page.setFixedSize(width, height)

    content = QtWidgets.QWidget()
    content.setFixedSize(width - sidebar_width, height)
    page.setParent(content)
    page.move(-sidebar_width, 0)
    page.show()

    scroll = QtWidgets.QScrollArea()
    scroll.setFrameShape(QtWidgets.QFrame.NoFrame)
    scroll.setWidget(content)
    return scroll


class MainWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi(str(BASE / "mainwindow.ui"), self)

        pages = [
            (load_page("dashboard.ui", layout_sidebar=True), self.btnDashboard),
            (load_page("profil_mahasiswa (1).ui", 245), self.btnMahasiswa),
            (load_page("manajemenfinal.ui", 219), self.btnMatkul),
            (load_page("krs_view.ui"), self.btnKrs),
        ]

        # Search and reports will be handled in the dashboard later.
        self.btnCari.hide()
        self.btnLaporan.hide()

        self.nav_buttons = []
        for index, (page, button) in enumerate(pages):
            self.pageStack.addWidget(page)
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
