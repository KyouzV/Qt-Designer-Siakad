# SIAKAD Qt Designer

## Data Mahasiswa

File UI: `profil_mahasiswa (1).ui`  
Halaman: `mahasiswaPage` di `mainwindow.ui`.

Nama di bawah adalah **objectName** di Qt Designer, bukan teks yang tampil di layar. Gunakan ejaan dan kapitalisasi yang sama saat mengakses widget dari Python.

### Input form

| Data | objectName | Tipe Qt |
|---|---|---|
| Nama lengkap | `txtNama` | QLineEdit |
| NIM | `txtNim` | QLineEdit |
| Prodi | `txtProdi` | QLineEdit |
| Angkatan | `txtAngkatan` | QLineEdit |
| Tempat tanggal lahir | `txtTtl` | QLineEdit |
| Jenis kelamin | `txtJk` | QLineEdit |
| Agama | `txtAgama` | QLineEdit |
| Status | `txtStatus` | QLineEdit |
| Email | `txtEmail` | QLineEdit |
| Nomor HP | `txtHp` | QLineEdit |
| Desa | `txtDesa` | QLineEdit |
| RT/RW | `txtRtRw` | QLineEdit |
| Kelurahan | `txtKel` | QLineEdit |
| Kecamatan | `txtKec` | QLineEdit |
| Kabupaten | `txtKab` | QLineEdit |
| Provinsi | `txtProv` | QLineEdit |
| Kode pos | `txtKodePos` | QLineEdit |
| Nama ayah | `txtNamaAyah` | QLineEdit |
| HP ayah | `txtHpAyah` | QLineEdit |
| Nama ibu | `txtNamaIbu` | QLineEdit |
| HP ibu | `txtHpIbu` | QLineEdit |

### Tombol

| Fungsi | objectName | Tipe Qt |
|---|---|---|
| Edit | `btnEdit` | QPushButton |
| Hapus | `btnHapus` | QPushButton |
| Simpan | `btnSimpan` | QPushButton |
| Cetak | `cetak` | QPushButton |

### Label profil (output)

| Data | objectName | Tipe Qt |
|---|---|---|
| Nama di header | `lblHeaderNama` | QLabel |
| NIM di header | `lblHeaderNim` | QLabel |
| Nama di kartu profil | `lblProfilNama` | QLabel |
| NIM | `valNim` | QLabel |
| Prodi | `valProdi` | QLabel |
| Angkatan | `valAngkatan` | QLabel |
| Tempat tanggal lahir | `valTtl` | QLabel |
| Jenis kelamin | `valJk` | QLabel |
| Agama | `valAgama` | QLabel |
| Status | `valStatus` | QLabel |
| Email | `valEmail` | QLabel |
| Nomor HP | `valHp` | QLabel |
| Alamat gabungan | `valAlamat` | QLabel |

### Panel utama

| Bagian | objectName |
|---|---|
| Kartu profil | `cardProfil` |
| Form data mahasiswa | `formPanel` |
| Form data orang tua | `ortuPanel` |
| Header | `headerPanel` |

### Contoh akses dari Python

UI halaman dimuat melalui `pages.py`. Widget di dalam UI tidak otomatis menjadi atribut halaman. Gunakan `findChild` pada halaman yang sesuai, bukan pada seluruh main window, karena beberapa nama tombol dipakai juga di halaman lain.

```python
from PyQt5 import QtWidgets

page = self.mahasiswaPage
input_nama = page.findChild(QtWidgets.QLineEdit, "txtNama")
btn_simpan = page.findChild(QtWidgets.QPushButton, "btnSimpan")
nama = input_nama.text()
```

Untuk mengubah label, gunakan `setText()`. Untuk membaca input, gunakan `text()`. Tombol dapat dihubungkan melalui `clicked.connect()`.

Dokumentasi ini hanya mencatat nama komponen UI. Belum menambahkan database atau logika penyimpanan.


## Referensi komponen halaman lainnya

Nama berikut sesuai `objectName` pada file UI. Komponen dengan nama sama di halaman berbeda harus dicari melalui halaman masing-masing.

### Main Window

File: `mainwindow.ui`

| objectName | Tipe Qt | Keterangan |
|---|---|---|
| `MainWindow` | QMainWindow | Komponen UI |
| `centralwidget` | QWidget | Komponen UI |
| `rootLayout` | QHBoxLayout | Layout |
| `sidebar` | QFrame | Panel / pemisah |
| `sideLayout` | QVBoxLayout | Layout |
| `brand` | QLabel | Label tampilan |
| `menuLabel` | QLabel | Label tampilan |
| `btnDashboard` | QPushButton | Menu dashboard |
| `btnMahasiswa` | QPushButton | Menu mahasiswa |
| `btnMatkul` | QPushButton | Menu mata kuliah |
| `btnKrs` | QPushButton | Menu KRS |
| `btnCari` | QPushButton | Menu pencarian |
| `btnLaporan` | QPushButton | Menu laporan |
| `pageStack` | QStackedWidget | Stack halaman |
| `dashboardPage` | DashboardPage | Komponen UI |
| `mahasiswaPage` | MahasiswaPage | Komponen UI |
| `matkulPage` | MatkulPage | Komponen UI |
| `krsPage` | KrsPage | Komponen UI |
| `searchPage` | SearchPage | Komponen UI |
| `reportPage` | ReportPage | Komponen UI |

### Dashboard

File: `dashboard.ui`

| objectName | Tipe Qt | Keterangan |
|---|---|---|
| `SiakadDashboard` | QMainWindow | Komponen UI |
| `centralwidget` | QWidget | Komponen UI |
| `rootLayout` | QHBoxLayout | Layout |
| `sidebar` | QFrame | Panel / pemisah |
| `sidebarLayout` | QVBoxLayout | Layout |
| `brand` | QLabel | Label tampilan |
| `menuCaption` | QLabel | Label tampilan |
| `dashboardbtn` | QPushButton | Tombol |
| `datamahasiswabtn` | QPushButton | Tombol |
| `matkulbtn` | QPushButton | Tombol |
| `krsbtn` | QPushButton | Tombol |
| `srcandlaporbtn` | QPushButton | Tombol |
| `footer` | QLabel | Label tampilan |
| `contentLayout` | QVBoxLayout | Layout |
| `crumb` | QLabel | Label tampilan |
| `pageTitle` | QLabel | Label tampilan |
| `banner` | QFrame | Panel / pemisah |
| `bannerLayout` | QVBoxLayout | Layout |
| `bannerTitle` | QLabel | Label tampilan |
| `bannerText` | QLabel | Label tampilan |
| `metricsLayout` | QHBoxLayout | Layout |
| `metric1` | QFrame | Panel / pemisah |
| `metric1Layout` | QVBoxLayout | Layout |
| `m1c` | QLabel | Label tampilan |
| `m1v` | QLabel | Label tampilan |
| `m1h` | QLabel | Label tampilan |
| `metric2` | QFrame | Panel / pemisah |
| `metric2Layout` | QVBoxLayout | Layout |
| `m2c` | QLabel | Label tampilan |
| `m2v` | QLabel | Label tampilan |
| `m2h` | QLabel | Label tampilan |
| `metric3` | QFrame | Panel / pemisah |
| `metric3Layout` | QVBoxLayout | Layout |
| `m3c` | QLabel | Label tampilan |
| `m3v` | QLabel | Label tampilan |
| `m3h` | QLabel | Label tampilan |
| `metric4` | QFrame | Panel / pemisah |
| `metric4Layout` | QVBoxLayout | Layout |
| `m4c` | QLabel | Label tampilan |
| `m4v` | QLabel | Label tampilan |
| `m4h` | QLabel | Label tampilan |
| `lowerLayout` | QHBoxLayout | Layout |
| `schedulePanel` | QFrame | Panel / pemisah |
| `scheduleLayout` | QVBoxLayout | Layout |
| `scheduleHeading` | QHBoxLayout | Layout |
| `scheduleTitle` | QLabel | Label tampilan |
| `scheduleCount` | QLabel | Label tampilan |
| `daysLayout` | QHBoxLayout | Layout |
| `dayMon` | QPushButton | Tombol |
| `dayTue` | QPushButton | Tombol |
| `dayWed` | QPushButton | Tombol |
| `dayThu` | QPushButton | Tombol |
| `dayFri` | QPushButton | Tombol |
| `daySat` | QPushButton | Tombol |
| `daySun` | QPushButton | Tombol |
| `fixedRow` | QFrame | Panel / pemisah |
| `fixedRowLayout` | QHBoxLayout | Layout |
| `fixedTime` | QLabel | Label tampilan |
| `fixedDesc` | QLabel | Label tampilan |
| `fixedTag` | QLabel | Label tampilan |
| `row2` | QFrame | Panel / pemisah |
| `row2Layout` | QHBoxLayout | Layout |
| `time2` | QLabel | Label tampilan |
| `desc2` | QLabel | Label tampilan |
| `tag2` | QLabel | Label tampilan |
| `row3` | QFrame | Panel / pemisah |
| `row3Layout` | QHBoxLayout | Layout |
| `time3` | QLabel | Label tampilan |
| `desc3` | QLabel | Label tampilan |
| `tag3` | QLabel | Label tampilan |
| `row4` | QFrame | Panel / pemisah |
| `row4Layout` | QHBoxLayout | Layout |
| `time4` | QLabel | Label tampilan |
| `desc4` | QLabel | Label tampilan |
| `tag4` | QLabel | Label tampilan |
| `summaryPanel` | QFrame | Panel / pemisah |
| `summaryLayout` | QVBoxLayout | Layout |
| `summaryTitle` | QLabel | Label tampilan |
| `summaryValue` | QLabel | Label tampilan |
| `progressTrack` | QFrame | Panel / pemisah |
| `progressLayout` | QHBoxLayout | Layout |
| `progressFill` | QFrame | Panel / pemisah |
| `announcementTitle` | QLabel | Label tampilan |
| `notice1` | QLabel | Label tampilan |
| `notice2` | QLabel | Label tampilan |
| `notice3` | QLabel | Label tampilan |
| `notice4` | QLabel | Label tampilan |

### Data Mata Kuliah

File: `manajemenfinal.ui`

| objectName | Tipe Qt | Keterangan |
|---|---|---|
| `ManajemenForm` | QWidget | Komponen UI |
| `pageLayout` | QVBoxLayout | Layout |
| `rowLayout0` | QHBoxLayout | Layout |
| `iconHome` | QLabel | Label tampilan |
| `crumbHome` | QLabel | Label tampilan |
| `iconPanah` | QLabel | Label tampilan |
| `crumbPage` | QLabel | Label tampilan |
| `iconUser` | QLabel | Label tampilan |
| `lblUser` | QLabel | Nama pengguna |
| `banner` | QFrame | Panel / pemisah |
| `iconBuku` | QLabel | Label tampilan |
| `lblTitle` | QLabel | Judul |
| `lblSubtitle` | QLabel | Subjudul |
| `btnCetak` | QPushButton | Tombol cetak |
| `cardForm` | QFrame | Panel / pemisah |
| `lblTambah` | QLabel | Judul form tambah |
| `lblTambahSub` | QLabel | Subjudul form |
| `lblProdi` | QLabel | Program studi |
| `lblNama` | QLabel | Nama mahasiswa |
| `lblKode` | QLabel | Label tampilan |
| `lblSemester` | QLabel | Label tampilan |
| `cmbProdi` | QComboBox | Pilihan program studi |
| `txtNamaMK` | QLineEdit | Input nama mata kuliah |
| `txtKodeMK` | QLineEdit | Input kode mata kuliah |
| `cmbSemester` | QComboBox | Pilihan semester |
| `btnSimpan` | QPushButton | Tombol simpan |
| `barSimpan` | QFrame | Panel / pemisah |
| `btnUpdate` | QPushButton | Tombol update |
| `barUpdate` | QFrame | Panel / pemisah |
| `btnHapus` | QPushButton | Tombol hapus |
| `barHapus` | QFrame | Panel / pemisah |
| `cardList` | QFrame | Panel / pemisah |
| `lblDaftar` | QLabel | Judul daftar mata kuliah |
| `txtCari` | QLineEdit | Input pencarian |
| `tblHeader` | QFrame | Panel / pemisah |
| `h0` | QLabel | Label tampilan |
| `h1` | QLabel | Label tampilan |
| `h2` | QLabel | Label tampilan |
| `h3` | QLabel | Label tampilan |
| `h4` | QLabel | Label tampilan |
| `cell0_0` | QLabel | Label tampilan |
| `cell0_1` | QLabel | Label tampilan |
| `cell0_2` | QLabel | Label tampilan |
| `cell0_3` | QLabel | Label tampilan |
| `aksiEdit0` | QLabel | Label tampilan |
| `aksiSep0` | QLabel | Label tampilan |
| `aksiDel0` | QLabel | Label tampilan |
| `cell1_0` | QLabel | Label tampilan |
| `cell1_1` | QLabel | Label tampilan |
| `cell1_2` | QLabel | Label tampilan |
| `cell1_3` | QLabel | Label tampilan |
| `aksiEdit1` | QLabel | Label tampilan |
| `aksiSep1` | QLabel | Label tampilan |
| `aksiDel1` | QLabel | Label tampilan |

### KRS

File: `krs_view.ui`

| objectName | Tipe Qt | Keterangan |
|---|---|---|
| `KRSView` | QWidget | Komponen UI |
| `layoutUtama` | QVBoxLayout | Layout |
| `lblJudul` | QLabel | Judul halaman |
| `lblSubjudul` | QLabel | Label tampilan |
| `frameIdentitas` | QFrame | Panel / pemisah |
| `layoutIdentitas` | QHBoxLayout | Layout |
| `lblAvatar` | QLabel | Label tampilan |
| `gridIdentitas` | QGridLayout | Layout |
| `lblNamaKey` | QLabel | Label tampilan |
| `lblNama` | QLabel | Nama mahasiswa |
| `lblNIMKey` | QLabel | Label tampilan |
| `lblNIM` | QLabel | NIM mahasiswa |
| `lblProdiKey` | QLabel | Label tampilan |
| `lblProdi` | QLabel | Program studi |
| `lineIdentitas` | Line | Komponen UI |
| `layoutSemester` | QVBoxLayout | Layout |
| `lblSemester` | QLabel | Label tampilan |
| `cmbSemester` | QComboBox | Pilihan semester |
| `layoutPanel` | QHBoxLayout | Layout |
| `framePanelDaftar` | QFrame | Panel / pemisah |
| `layoutframePanelDaftar` | QVBoxLayout | Layout |
| `headerDaftar` | QFrame | Panel / pemisah |
| `layoutheaderDaftar` | QHBoxLayout | Layout |
| `lblJudulDaftar` | QLabel | Judul daftar mata kuliah |
| `txtCari` | QLineEdit | Input pencarian |
| `bodyDaftar` | QWidget | Komponen UI |
| `layoutBodyDaftar` | QVBoxLayout | Layout |
| `tblMataKuliah` | QTableWidget | Tabel mata kuliah tersedia |
| `layoutTombolDaftar` | QHBoxLayout | Layout |
| `btnTambah` | QPushButton | Tombol tambah |
| `framePanelKRS` | QFrame | Panel / pemisah |
| `layoutframePanelKRS` | QVBoxLayout | Layout |
| `headerKRS` | QFrame | Panel / pemisah |
| `layoutheaderKRS` | QHBoxLayout | Layout |
| `lblJudulKRS` | QLabel | Judul KRS |
| `bodyKRS` | QWidget | Komponen UI |
| `layoutBodyKRS` | QVBoxLayout | Layout |
| `lblStatus` | QLabel | Status KRS |
| `tblKRS` | QTableWidget | Tabel KRS |
| `layoutTotal` | QHBoxLayout | Layout |
| `lblTotalSKS` | QLabel | Total SKS |
| `btnBatal` | QPushButton | Tombol batal |
| `layoutAksi` | QHBoxLayout | Layout |
| `btnCetak` | QPushButton | Tombol cetak |
| `btnSimpan` | QPushButton | Tombol simpan |
| `frameCatatan` | QFrame | Panel / pemisah |
| `layoutCatatan` | QVBoxLayout | Layout |
| `lblCatatan` | QLabel | Catatan |

### Pencarian

File: `pencarian.ui`

| objectName | Tipe Qt | Keterangan |
|---|---|---|
| `Page` | QWidget | Komponen UI |
| `layout` | QVBoxLayout | Layout |
| `lblJudul` | QLabel | Judul halaman |
| `txtPencarian` | QLineEdit | Input pencarian |
| `tblPencarian` | QTableWidget | Tabel hasil pencarian |

### Laporan

File: `laporan.ui`

| objectName | Tipe Qt | Keterangan |
|---|---|---|
| `Page` | QWidget | Komponen UI |
| `layout` | QVBoxLayout | Layout |
| `lblJudul` | QLabel | Judul halaman |
| `lblKeterangan` | QLabel | Keterangan laporan |
| `tblLaporan` | QTableWidget | Tabel laporan |

## Akses widget untuk tim Python

Halaman dimuat oleh `pages.py`. Gunakan `findChild` agar widget diambil dari halaman yang tepat. Contoh di dalam MainWindow:

```python
from PyQt5 import QtWidgets

page = self.matkulPage
nama = page.findChild(QtWidgets.QLineEdit, "txtNamaMK")
simpan = page.findChild(QtWidgets.QPushButton, "btnSimpan")
prodi = page.findChild(QtWidgets.QComboBox, "cmbProdi")
# nama.text(), prodi.currentText()
# simpan.clicked.connect(fungsi_simpan)
```

Halaman: `dashboardPage`, `mahasiswaPage`, `matkulPage`, `krsPage`, `searchPage`, `reportPage`. Nama bersifat case-sensitive. Label menggunakan `setText()`, input QLineEdit menggunakan `text()`, QComboBox menggunakan `currentText()`.

Dokumentasi ini bukan implementasi database. `main.py` saat ini menangani navigasi halaman.

## Saran urutan pengerjaan backend

| Urutan | Bagian | Perkiraan waktu |
|---:|---|---|
| 1 | Siapkan database dan relasi tabel | 1–2 jam |
| 2 | CRUD mahasiswa | 1–2 jam |
| 3 | CRUD mata kuliah | 1–2 jam |
| 4 | KRS dan perhitungan SKS | 2–4 jam |
| 5 | Pencarian | 30–60 menit |
| 6 | Laporan dan cetak | 1–3 jam |
| 7 | Testing dan perbaikan | 2–4 jam |

Navigasi halaman sudah tersedia. KRS dan relasi database kemungkinan paling membutuhkan waktu. Dengan bantuan AI, target 1–3 hari untuk versi tugas kuliah cukup masuk akal, tergantung integrasi dan pengujian. Estimasi bukan jaminan.

Kerjakan CRUD terlebih dahulu sebelum menghubungkan KRS, lalu uji pencarian dan laporan menggunakan data dari database.
