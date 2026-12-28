import sys
from pathlib import Path
from PyQt5 import QtCore, QtWidgets, uic

BASE = Path(__file__).resolve().parent


class ResponsivePage(QtWidgets.QWidget):
    """Fit legacy absolute-position pages while keeping their original UI files."""
    def __init__(self, page, sidebar_width=0):
        super().__init__()
        self.page = page
        self.offset = sidebar_width
        self.original = page.size()
        self.items = []
        # Record geometry before resizing. These legacy pages use absolute layouts.
        for widget in page.findChildren(QtWidgets.QWidget):
            self.items.append((widget, QtCore.QRect(widget.geometry())))
        page.setParent(self)
        page.setMinimumSize(0, 0)
        page.setMaximumSize(16777215, 16777215)
        self.setMinimumSize(int((self.original.width() - self.offset) * 0.8),
                            int(self.original.height() * 0.8))
        page.show()

    def resizeEvent(self, event):
        super().resizeEvent(event)
        w = self.original.width() - self.offset
        h = self.original.height()
        sx = self.width() / max(1, w)
        sy = self.height() / max(1, h)
        self.page.setGeometry(-round(self.offset * sx), 0,
                              round(self.original.width() * sx), self.height())
        for widget, rect in self.items:
            # Layout-managed children are handled by Qt itself.
            parent = widget.parentWidget()
            if parent is not None and parent.layout() is not None:
                continue
            widget.setGeometry(round(rect.x() * sx), round(rect.y() * sy),
                               round(rect.width() * sx), round(rect.height() * sy))


def load_page(filename, sidebar_width=0):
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
    if filename == "dashboard.ui":
        return page  # dashboard already uses Qt layouts
    scroll = QtWidgets.QScrollArea()
    scroll.setFrameShape(QtWidgets.QFrame.NoFrame)
    scroll.setWidgetResizable(True)
    scroll.setWidget(ResponsivePage(page, sidebar_width))
    return scroll


# Temporary sample data. Replace with a database later.
COURSES = [
    ("TI301", "Basis Data", 3),
    ("TI302", "Pemrograman Web", 3),
    ("TI303", "Jaringan Komputer", 3),
    ("TI304", "Interaksi Manusia Komputer", 2),
]


class SearchPage(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        layout = QtWidgets.QVBoxLayout(self)
        layout.setContentsMargins(28, 24, 28, 24)
        title = QtWidgets.QLabel("Pencarian Mata Kuliah")
        title.setStyleSheet("font-size:26px; font-weight:bold;")
        layout.addWidget(title)
        self.search = QtWidgets.QLineEdit()
        self.search.setPlaceholderText("Cari kode atau nama mata kuliah...")
        layout.addWidget(self.search)
        self.table = QtWidgets.QTableWidget(0, 3)
        self.table.setHorizontalHeaderLabels(["Kode", "Mata Kuliah", "SKS"])
        self.table.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)
        self.table.setEditTriggers(QtWidgets.QAbstractItemView.NoEditTriggers)
        layout.addWidget(self.table)
        self.search.textChanged.connect(self.refresh)
        self.refresh("")

    def refresh(self, query):
        rows = [r for r in COURSES if query.lower() in (r[0] + " " + r[1]).lower()]
        self.table.setRowCount(len(rows))
        for i, row in enumerate(rows):
            for j, value in enumerate(row):
                self.table.setItem(i, j, QtWidgets.QTableWidgetItem(str(value)))


class ReportPage(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        layout = QtWidgets.QVBoxLayout(self)
        layout.setContentsMargins(28, 24, 28, 24)
        title = QtWidgets.QLabel("Laporan Akademik")
        title.setStyleSheet("font-size:26px; font-weight:bold;")
        layout.addWidget(title)
        self.summary = QtWidgets.QLabel(
            f"Total mata kuliah contoh: {len(COURSES)}\\n"
            f"Total SKS: {sum(r[2] for r in COURSES)}"
        )
        layout.addWidget(self.summary)
        layout.addStretch()


class MainWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi(str(BASE / "mainwindow.ui"), self)
        pages = [
            (load_page("dashboard.ui"), self.btnDashboard),
            (load_page("profil_mahasiswa (1).ui", 245), self.btnMahasiswa),
            (load_page("manajemenfinal.ui", 219), self.btnMatkul),
            (load_page("krs_view.ui"), self.btnKrs),
            (SearchPage(), self.btnCari),
            (ReportPage(), self.btnLaporan),
        ]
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
