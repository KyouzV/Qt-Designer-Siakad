import sys
from pathlib import Path
from PyQt5 import QtWidgets, QtCore, QtGui, uic

BASE = Path(__file__).resolve().parent


class MainWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi(str(BASE / "mainwindow.ui"), self)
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
            if button and page:
                button.clicked.connect(lambda checked=False, p=page: self.stackedPages.setCurrentWidget(p))
        self.stackedPages.setCurrentWidget(self.pageDashboard)
        self.setup_courses()
        self.setup_student()
        self.setup_krs()

    def widget(self, page, name, cls=QtWidgets.QWidget):
        return page.findChild(cls, name)

    def setup_courses(self):
        p = self.pageMataKuliah
        self.course_table = self.widget(p, "tblMataKuliah")
        self.course_table.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)
        self.course_table.setAlternatingRowColors(True)
        self.courses = []
        self.course_inputs = [self.widget(p, "courseInput" + k) for k in ("Kode", "Nama", "Prodi", "Semester", "SKS")]
        self.course_table.itemSelectionChanged.connect(self.load_course)
        self.widget(p, "btnSimpan").clicked.connect(self.add_course)
        self.widget(p, "btnUpdate").clicked.connect(self.update_course)
        self.widget(p, "btnHapus").clicked.connect(self.delete_course)
        self.widget(p, "txtCari").textChanged.connect(self.filter_courses)

    def course_values(self):
        values = [x.text().strip() for x in self.course_inputs]
        if not all(values) or not values[4].isdigit() or int(values[4]) < 1:
            QtWidgets.QMessageBox.warning(self, "Validasi", "Isi semua data dan masukkan SKS yang valid.")
            return None
        return values

    def refresh_courses(self):
        self.course_table.setRowCount(len(self.courses))
        for r, values in enumerate(self.courses):
            for c, value in enumerate(values):
                self.course_table.setItem(r, c, QtWidgets.QTableWidgetItem(value))
        self.filter_courses(self.widget(self.pageMataKuliah, "txtCari").text())
        self.refresh_krs()

    def add_course(self):
        values = self.course_values()
        if values:
            self.courses.append(values)
            self.refresh_courses()
            for x in self.course_inputs:
                x.clear()

    def load_course(self):
        row = self.course_table.currentRow()
        if 0 <= row < len(self.courses):
            for x, value in zip(self.course_inputs, self.courses[row]):
                x.setText(value)

    def update_course(self):
        row = self.course_table.currentRow()
        values = self.course_values()
        if values and 0 <= row < len(self.courses):
            self.courses[row] = values
            self.refresh_courses()

    def delete_course(self):
        row = self.course_table.currentRow()
        if 0 <= row < len(self.courses):
            del self.courses[row]
            self.refresh_courses()

    def filter_courses(self, query):
        for r in range(self.course_table.rowCount()):
            self.course_table.setRowHidden(r, not any(query.lower() in str(v).lower() for v in self.courses[r]))

    def setup_student(self):
        p = self.pageMahasiswa
        self.student_keys = ("Nama", "Nim", "Prodi", "Angkatan", "Ttl", "Jk", "Agama", "Hp", "Email", "Alamat")
        self.student_inputs = [self.widget(p, "txt" + k) for k in self.student_keys]
        self.widget(p, "btnSimpan").clicked.connect(self.save_student)
        self.widget(p, "btnBatal").clicked.connect(self.load_student)
        self.widget(p, "btnEdit").clicked.connect(lambda: self.student_inputs[0].setFocus())
        self.widget(p, "btnTambah").clicked.connect(self.clear_student)
        self.widget(p, "btnHapus").clicked.connect(self.clear_student)
        self.widget(p, "btnGantiFoto").clicked.connect(self.change_photo)
        self.student_data = [""] * len(self.student_keys)

    def load_student(self):
        for x, value in zip(self.student_inputs, self.student_data):
            x.setText(value)

    def clear_student(self):
        for x in self.student_inputs:
            x.clear()

    def save_student(self):
        self.student_data = [x.text().strip() for x in self.student_inputs]
        p = self.pageMahasiswa
        for k, value in zip(self.student_keys, self.student_data):
            self.widget(p, "val" + k).setText(k + " : " + (value or "-"))
        self.widget(p, "studentName").setText(self.student_data[0] or "NAMA LENGKAP")
        self.widget(self.pageKRS, "krsNama").setText(self.student_data[0] or "Nama Mahasiswa")
        self.widget(self.pageKRS, "krsNim").setText("NIM : " + (self.student_data[1] or "-"))

    def change_photo(self):
        path, _ = QtWidgets.QFileDialog.getOpenFileName(self, "Pilih Foto", "", "Images (*.png *.jpg *.jpeg)")
        if path:
            pix = QtGui.QPixmap(path)
            if not pix.isNull():
                self.widget(self.pageMahasiswa, "studentPhoto").setPixmap(pix.scaled(110, 110, QtCore.Qt.KeepAspectRatio, QtCore.Qt.SmoothTransformation))

    def setup_krs(self):
        p = self.pageKRS
        self.available = self.widget(p, "tblAvailable")
        self.selected = self.widget(p, "tblSelected")
        for table in (self.available, self.selected):
            table.horizontalHeader().setSectionResizeMode(QtWidgets.QHeaderView.Stretch)
        self.krs_choices = set()
        self.available.itemChanged.connect(self.update_krs)
        self.widget(p, "cmbSemester").currentIndexChanged.connect(self.refresh_krs)
        self.widget(p, "txtCari").textChanged.connect(self.filter_krs)
        self.widget(p, "btnBatal").clicked.connect(self.clear_krs)
        self.widget(p, "btnSimpan").clicked.connect(self.save_krs)
        self.refresh_krs()

    def refresh_krs(self):
        if not hasattr(self, "available"):
            return
        self.krs_choices.clear()
        self.available.blockSignals(True)
        self.available.setRowCount(0)
        semester = self.widget(self.pageKRS, "cmbSemester").currentText().split()[-1]
        self.krs_rows = [v for v in self.courses if v[3].strip().lower().replace("semester", "").strip() == semester]
        for r, v in enumerate(self.krs_rows):
            self.available.insertRow(r)
            item = QtWidgets.QTableWidgetItem()
            item.setFlags(QtCore.Qt.ItemIsEnabled | QtCore.Qt.ItemIsUserCheckable)
            item.setCheckState(QtCore.Qt.Unchecked)
            self.available.setItem(r, 0, item)
            for c, value in enumerate((v[0], v[1], v[4]), 1):
                self.available.setItem(r, c, QtWidgets.QTableWidgetItem(value))
        self.available.blockSignals(False)
        self.render_selected()
        self.filter_krs(self.widget(self.pageKRS, "txtCari").text())

    def update_krs(self, item):
        if item.column() != 0:
            return
        r = item.row()
        if item.checkState() == QtCore.Qt.Checked:
            total = sum(int(self.krs_rows[i][4]) for i in self.krs_choices)
            if total + int(self.krs_rows[r][4]) > 24:
                self.available.blockSignals(True)
                item.setCheckState(QtCore.Qt.Unchecked)
                self.available.blockSignals(False)
                QtWidgets.QMessageBox.warning(self, "KRS", "Batas 24 SKS terlampaui.")
                return
            self.krs_choices.add(r)
        else:
            self.krs_choices.discard(r)
        self.render_selected()

    def render_selected(self):
        rows = [self.krs_rows[i] for i in sorted(self.krs_choices)]
        self.selected.setRowCount(len(rows))
        for r, v in enumerate(rows):
            for c, value in enumerate((v[0], v[1], v[4])):
                self.selected.setItem(r, c, QtWidgets.QTableWidgetItem(value))
        total = sum(int(v[4]) for v in rows)
        p = self.pageKRS
        self.widget(p, "lblTotalSKS").setText(f"Total SKS: {total}")
        self.widget(p, "lblSisaSKS").setText(f"Sisa SKS: {24-total}")

    def filter_krs(self, query):
        for r, v in enumerate(self.krs_rows):
            self.available.setRowHidden(r, not any(query.lower() in x.lower() for x in v))

    def clear_krs(self):
        self.refresh_krs()

    def save_krs(self):
        if not self.krs_choices:
            QtWidgets.QMessageBox.warning(self, "KRS", "Pilih mata kuliah terlebih dahulu.")
            return
        self.saved_krs = [self.krs_rows[i][:] for i in sorted(self.krs_choices)]
        QtWidgets.QMessageBox.information(self, "KRS", "KRS berhasil disimpan selama aplikasi berjalan.")


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
