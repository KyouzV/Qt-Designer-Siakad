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
