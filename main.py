import sys
from pathlib import Path
from PyQt5 import QtCore, QtWidgets, uic

BASE = Path(__file__).resolve().parent


class MainWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi(str(BASE / "mainwindow.ui"), self)
        self.courses = [
            ("TI101", "Pemrograman Dasar", "Teknologi Informasi", "Semester 1"),
            ("TI102", "Komputer Grafis", "Teknologi Informasi", "Semester 2"),
        ]
        from types import SimpleNamespace
        self.course_page = SimpleNamespace(**{name: self.pageMataKuliah.findChild(QtWidgets.QWidget, name) for name in ("cardList", "txtCari", "btnSimpan", "btnUpdate", "btnHapus", "btnCetak", "txtKodeMK", "txtNamaMK", "cmbProdi", "cmbSemester")})
        self.setup_courses()
        self.setup_krs()
        for button, page in {
            "btnDashboard": "pageDashboard", "btnMahasiswa": "pageMahasiswa",
            "btnMataKuliah": "pageMataKuliah", "btnKRS": "pageKRS",
            "btnLaporan": "pageLaporan", "btnProfil": "pageProfil"
        }.items():
            b = self.findChild(QtWidgets.QPushButton, button)
            p = self.findChild(QtWidgets.QWidget, page)
            if b and p:
                b.clicked.connect(lambda checked=False, p=p: self.stackedPages.setCurrentWidget(p))
        self.stackedPages.setCurrentWidget(self.pageDashboard)

    def setup_courses(self):
        card = self.course_page.cardList
        for w in card.findChildren(QtWidgets.QWidget, options=QtCore.Qt.FindDirectChildrenOnly):
            if w.objectName() not in ("lblDaftar", "txtCari"):
                w.hide()
        self.course_table = QtWidgets.QTableWidget(card)
        self.course_table.setGeometry(24, 89, 815, 105)
        self.course_table.setColumnCount(4)
        self.course_table.setHorizontalHeaderLabels(["Kode MK", "Mata Kuliah", "Prodi", "Semester"])
        self.course_table.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)
        self.course_table.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)
        self.course_table.setEditTriggers(QtWidgets.QAbstractItemView.NoEditTriggers)
        self.course_table.cellClicked.connect(self.select_course)
        self.course_page.txtCari.textChanged.connect(self.filter_courses)
        self.course_page.btnSimpan.clicked.connect(self.add_course)
        self.course_page.btnUpdate.clicked.connect(self.update_course)
        self.course_page.btnHapus.clicked.connect(self.delete_course)
        self.course_page.btnCetak.clicked.connect(self.print_notice)
        self.refresh_courses()

    def print_notice(self):
        QtWidgets.QMessageBox.information(self, "Cetak", "Fitur cetak belum tersedia.")

    def refresh_courses(self):
        t = self.course_table
        t.setRowCount(len(self.courses))
        for row, course in enumerate(self.courses):
            for col, value in enumerate(course):
                t.setItem(row, col, QtWidgets.QTableWidgetItem(value))
        self.filter_courses(self.course_page.txtCari.text())
        if hasattr(self, "tblMataKuliah"):
            self.refresh_catalog()

    def filter_courses(self, query):
        for row, course in enumerate(self.courses):
            self.course_table.setRowHidden(row, query.lower() not in " ".join(course).lower())

    def select_course(self, row, col):
        if 0 <= row < len(self.courses):
            code, name, prodi, semester = self.courses[row]
            self.course_page.txtKodeMK.setText(code)
            self.course_page.txtNamaMK.setText(name)
            self.course_page.cmbProdi.setCurrentText(prodi)
            self.course_page.cmbSemester.setCurrentText(semester)

    def course_values(self):
        return (self.course_page.txtKodeMK.text().strip(), self.course_page.txtNamaMK.text().strip(),
                self.course_page.cmbProdi.currentText(), self.course_page.cmbSemester.currentText())

    def valid_course(self, ignore=-1):
        code, name, prodi, semester = self.course_values()
        if not code or not name or self.course_page.cmbProdi.currentIndex() == 0 or self.course_page.cmbSemester.currentIndex() == 0:
            QtWidgets.QMessageBox.warning(self, "Validasi", "Lengkapi semua data mata kuliah.")
            return False
        if any(c[0] == code for i, c in enumerate(self.courses) if i != ignore):
            QtWidgets.QMessageBox.warning(self, "Validasi", "Kode mata kuliah sudah ada.")
            return False
        return True

    def add_course(self):
        if self.valid_course():
            self.courses.append(self.course_values())
            self.refresh_courses()
            self.course_page.txtKodeMK.clear()
            self.course_page.txtNamaMK.clear()

    def update_course(self):
        row = self.course_table.currentRow()
        if 0 <= row < len(self.courses) and self.valid_course(row):
            self.courses[row] = self.course_values()
            self.refresh_courses()

    def delete_course(self):
        row = self.course_table.currentRow()
        if 0 <= row < len(self.courses):
            self.courses.pop(row)
            self.refresh_courses()

    def setup_krs(self):
        self.tblMataKuliah.setEditTriggers(QtWidgets.QAbstractItemView.NoEditTriggers)
        self.tblKRS.setEditTriggers(QtWidgets.QAbstractItemView.NoEditTriggers)
        self.tblMataKuliah.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)
        self.tblKRS.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)
        self.pageKRS.findChild(QtWidgets.QLineEdit, "txtCari").textChanged.connect(self.filter_catalog)
        self.pageKRS.findChild(QtWidgets.QPushButton, "btnTambah").clicked.connect(self.add_krs)
        self.pageKRS.findChild(QtWidgets.QPushButton, "btnBatal").clicked.connect(self.remove_krs)
        self.pageKRS.findChild(QtWidgets.QPushButton, "btnSimpan").clicked.connect(
            lambda: QtWidgets.QMessageBox.information(self, "KRS", "Data KRS tersedia selama aplikasi berjalan."))
        self.pageKRS.findChild(QtWidgets.QPushButton, "btnCetak").clicked.connect(self.print_notice)
        self.refresh_catalog()

    def refresh_catalog(self):
        t = self.tblMataKuliah
        t.setRowCount(len(self.courses))
        for row, c in enumerate(self.courses):
            for col, val in enumerate((c[0], c[1], "-")):
                t.setItem(row, col, QtWidgets.QTableWidgetItem(val))

    def filter_catalog(self, query):
        t = self.tblMataKuliah
        for row in range(t.rowCount()):
            value = " ".join(t.item(row, col).text() for col in range(t.columnCount()) if t.item(row, col))
            t.setRowHidden(row, query.lower() not in value.lower())

    def add_krs(self):
        src, dst = self.tblMataKuliah, self.tblKRS
        row = src.currentRow()
        if row < 0 or not src.item(row, 0):
            return
        code = src.item(row, 0).text()
        if any(dst.item(i, 0) and dst.item(i, 0).text() == code for i in range(dst.rowCount())):
            return
        n = dst.rowCount()
        dst.insertRow(n)
        for col in range(3):
            dst.setItem(n, col, QtWidgets.QTableWidgetItem(src.item(row, col).text() if src.item(row, col) else ""))
        dst.setItem(n, 3, QtWidgets.QTableWidgetItem("Dipilih"))

    def remove_krs(self):
        t = self.tblKRS
        if t.currentRow() >= 0:
            t.removeRow(t.currentRow())


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
