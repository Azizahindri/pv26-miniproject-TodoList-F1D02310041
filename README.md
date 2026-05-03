# To-Do List App — TaskFlow Pro

Aplikasi TaskFlow merupakan aplikasi manajemen tugas yang bermanfaat untuk mencatat To-Do List. Aplikasi ini memungkinkan pengguna untuk mencatat, mengelola, dan memantau progress tugas sehari-hari secara terstruktur. Aplikasi dibangun menggunakan Python dengan framework antarmuka PySide6. Data tersimpan secara permanen menggunakan SQLite sehingga tidak hilang meskipun aplikasi ditutup.

---

## Identitas

| | |
|---|---|
| Nama | Azizah Indriani Putri |
| NIM | F1D02310041 |
| Mata Kuliah | Pemrograman Visual |

---

## Struktur Project

```
PV26-MINIPROJECT-TODOLIST-F1D02310041/
│
├── main.py              # Entry point, jalankan ini untuk membuka aplikasi
├── style.qss            # Semua styling tampilan (warna, font, layout visual)
│
├── db/
│   └── database.py      # Koneksi SQLite dan operasi CRUD
│
├── logic/
│   └── logic.py         # Validasi input dan pemrosesan data
│
└── ui/
    ├── ui_main.py       # Jendela utama, tabel data, statistik, filter
    └── dialogs.py       # Dialog tambah/edit task dan dialog About
```

Struktur ini mengikuti prinsip **Separation of Concerns** — setiap file punya satu tanggung jawab dan tidak bercampur dengan urusan layer lain.

---

## Cara Menjalankan

**1. Install dependensi**
```bash
pip install PySide6
```

**2. Jalankan aplikasi dari folder root**
```bash
python main.py
```

> Pastikan dijalankan dari folder `PV26-MINIPROJECT-TODOLIST-F1D02310041/`, bukan dari dalam subfolder.

---

## Fitur

- Tambah, edit, dan hapus task
- Filter task berdasarkan status, kategori, dan prioritas
- Pencarian task berdasarkan judul
- Statistik ringkasan (total, selesai, berjalan, belum)
- Data tersimpan permanen di SQLite, tidak hilang setelah app ditutup
- Konfirmasi sebelum menghapus task

---

## Database

File: `db/todo_data.db` (dibuat otomatis saat pertama kali dijalankan)

Tabel `tasks`:

| Kolom | Tipe | Keterangan |
|---|---|---|
| id | INTEGER | Primary key, auto increment |
| title | TEXT | Judul task |
| description | TEXT | Deskripsi task |
| category | TEXT | Umum, Pekerjaan, Belajar, dll |
| priority | TEXT | Rendah, Sedang, Tinggi, Mendesak |
| due_date | TEXT | Tanggal deadline |
| status | TEXT | Belum Selesai, Sedang Berjalan, Selesai |
| created_at | TEXT | Waktu task dibuat |

---

## Komponen PySide6 yang Digunakan

- `QMainWindow`, `QDialog`, `QMessageBox`
- `QTableWidget` — menampilkan daftar task
- `QLineEdit`, `QTextEdit` — input teks
- `QComboBox` — dropdown kategori, prioritas, status
- `QDateEdit` — input tanggal deadline
- `QPushButton`, `QLabel`, `QGroupBox`
- `QVBoxLayout`, `QHBoxLayout`, `QGridLayout`, `QFormLayout`
- `QMenuBar`, `QStatusBar`

---

## Signals & Slots yang Digunakan

| Signal | Slot | Keterangan |
|---|---|---|
| `clicked` | `_on_tambah` | Tombol tambah diklik |
| `clicked` | `_on_edit` | Tombol edit diklik |
| `clicked` | `_on_hapus` | Tombol hapus diklik |
| `doubleClicked` | `_on_edit` | Baris tabel diklik dua kali |
| `textChanged` | `_on_filter_changed` | Teks pencarian berubah |
| `currentIndexChanged` | `_on_filter_changed` | Dropdown filter berubah |
