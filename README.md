## Holaaaaaaa
# Sistem Manajemen Kost Berbasis OOP (Python)

Sistem manajemen kost berbasis web dengan **Python, Flask, dan MySQL**, dirancang dengan pendekatan **Object-Oriented Programming (OOP)**. Proyek ini dikerjakan untuk mata kuliah Pemrograman Berorientasi Objek, Program Studi S1 Sistem Informasi, Fakultas Sains dan Teknologi, Universitas Jambi.

## Latar Belakang
Pengelolaan kost secara manual rawan salah catat, sulit memantau ketersediaan kamar, dan datanya cenderung tidak teratur. Sistem ini memodelkan entitas seperti pemilik kost, kamar, penghuni, dan penyewaan sebagai class dan object agar pengelolaan data lebih rapi dan penyewaan ganda dapat dicegah.

## Tujuan
- Mengidentifikasi kebutuhan fungsional dan nonfungsional sistem.
- Merancang struktur class beserta atribut dan method-nya.
- Merancang hubungan dan interaksi antarobjek.
- Mengimplementasikan desain tersebut di Python sebagai aplikasi web.

## Fitur
Aplikasi berjalan di browser dengan menu di sidebar:
1. **Dashboard**: ringkasan jumlah kamar, kamar tersedia/terisi, sewa aktif, dan lima transaksi terbaru.
2. **Data Kamar**: tambah kamar, cari, dan filter berdasarkan status (tersedia/terisi) dan tipe (AC/Non AC).
3. **Data Penghuni**: daftarkan penghuni (ID dibuat otomatis) dan edit nama atau nomor telepon.
4. **Penyewaan**: mulai sewa dengan tanggal dan jam masuk, akhiri sewa, serta edit jadwal sewa jika salah catat.
5. **Laporan**: riwayat penyewaan dalam format detail atau ringkas, bisa dicetak.

## Kebutuhan Sistem
### Kebutuhan Fungsional
| Kode | Kebutuhan        | Deskripsi                                                                          |
|------|------------------|------------------------------------------------------------------------------------|
| F01  | Data Kamar       | Menyimpan dan menampilkan informasi kamar (nomor, tipe, harga sewa, status).       |
| F02  | Data Penghuni    | Menyimpan informasi penghuni kost dan memperbaikinya bila salah.                   |
| F03  | Penyewaan        | Penghuni dapat menyewa kamar yang tersedia, dicatat tanggal dan jam masuknya.      |
| F04  | Pengakhiran sewa | Memproses penghuni yang keluar dan mengembalikan status kamar menjadi tersedia.    |
| F05  | Validasi         | Menolak penyewaan jika kamar tidak tersedia atau jadwal sewa bentrok.              |

### Kebutuhan Nonfungsional
- Dikembangkan menggunakan Python.
- Menerapkan prinsip OOP.
- Data divalidasi untuk menghindari nilai yang tidak sesuai.
- Informasi dan pesan kesalahan mudah dipahami.
- Kode dibagi ke dalam modul agar mudah dipelihara.

## Cara Menjalankan

### Yang perlu disiapkan
- **Python 3.10 atau lebih baru.**
- **MySQL Server 8.0 atau lebih baru**, dan servernya harus sedang berjalan. MySQL Workbench hanya aplikasi client, bukan server. MariaDB dan XAMPP tidak didukung, karena `schema.sql` memakai collation `utf8mb4_0900_ai_ci` yang hanya ada di MySQL 8.

### macOS / Linux (Terminal)
1. Masuk ke folder proyek:
   ```bash
   cd pbo-7
   ```
2. Pasang paket Python:
   ```bash
   python3 -m pip install flask mysql-connector-python
   ```
3. Buat database dan tabel. Perintah ini menanyakan password MySQL:
   ```bash
   mysql -u root -p < database/schema.sql
   ```
   Jika akun root tidak memakai password, hapus `-p`.
4. Jika akun MySQL memakai password, isi variabelnya. Lewati langkah ini jika password-nya kosong.
   ```bash
   export DB_PASSWORD='password_mysql_kamu'
   ```
5. Jalankan aplikasi:
   ```bash
   python3 -m flask --app main run --port 5001
   ```
6. Buka http://127.0.0.1:5001 di browser. Hentikan server dengan **Ctrl+C**.

Di macOS, port 5000 dipakai oleh AirPlay Receiver, jadi gunakan port 5001.

### Windows (PowerShell)
1. Masuk ke folder proyek:
   ```powershell
   cd pbo-7
   ```
2. Pasang paket Python:
   ```powershell
   python -m pip install flask mysql-connector-python
   ```
3. Buat database dan tabel: buka `database/schema.sql` di MySQL Workbench, lalu jalankan seluruh isinya.
4. Jika akun MySQL memakai password, isi variabelnya. Lewati langkah ini jika password-nya kosong.
   ```powershell
   $env:DB_PASSWORD = "password_mysql_kamu"
   ```
5. Jalankan aplikasi:
   ```powershell
   python -m flask --app main run
   ```
6. Buka http://127.0.0.1:5000 di browser. Hentikan server dengan **Ctrl+C**.

### Pengaturan koneksi database
Koneksi dibaca dari variabel lingkungan di `database/koneksi.py`. Ubah hanya yang berbeda dari nilai bawaan.

| Variabel      | Nilai bawaan | Keterangan              |
|---------------|--------------|-------------------------|
| `DB_HOST`     | `127.0.0.1`  | Alamat server MySQL     |
| `DB_PORT`     | `3306`       | Port server MySQL       |
| `DB_USER`     | `root`       | Akun MySQL              |
| `DB_PASSWORD` | (kosong)     | Password akun MySQL     |
| `DB_NAME`     | `db_kost`    | Nama database           |

Variabel dari `export` (macOS/Linux) atau `$env:` (Windows) hanya berlaku di jendela terminal itu. Jika membuka terminal baru, isi lagi. Jangan menulis password langsung di `koneksi.py`, karena file itu ikut ter-push ke GitHub.

### Pembaruan database: jam masuk
Penyewaan kini mencatat jam masuk. Jika database `db_kost` dibuat sebelum pembaruan ini, jalankan migrasi **sekali**:
- macOS/Linux: `mysql -u root -p < database/migrasi_jam_masuk.sql`
- Windows: buka `database/migrasi_jam_masuk.sql` di MySQL Workbench, lalu jalankan.

Data lama tetap ada dengan jam kosong dan bisa dilengkapi lewat tombol Edit. Jika muncul `Duplicate column name 'jam_masuk'`, migrasi sudah pernah dijalankan.

### Jika terjadi masalah
| Pesan                                                              | Penyebab dan solusi |
|--------------------------------------------------------------------|---------------------|
| `Database tidak dapat diakses...`                                  | MySQL belum berjalan, `schema.sql` atau migrasi belum dijalankan, atau password salah. Lihat pesan lengkap di terminal. |
| `Access denied for user 'root'@'localhost' (using password: NO)`   | Akun MySQL memakai password, tetapi `DB_PASSWORD` belum diisi. |
| `Access denied ... (using password: YES)`                          | Isi `DB_PASSWORD` salah. Periksa lagi atau buka terminal baru. |
| `Unknown column 'jam_masuk'`                                       | Jalankan `database/migrasi_jam_masuk.sql`. |
| `No module named 'flask'`                                          | Paket belum terpasang di Python yang dipakai. Ulangi langkah 2 dengan perintah Python yang sama. |
| `Address already in use` / `Port 5000 is in use`                   | Port sudah dipakai program lain. Ganti dengan `--port 5001` atau port lain. |

## Desain Class
Semua atribut dirancang **private** (enkapsulasi) dan diakses lewat property atau method agar data tervalidasi.
| Class         | Tanggung Jawab                                         | Atribut                                          | Method                                                        |
|---------------|--------------------------------------------------------|--------------------------------------------------|---------------------------------------------------------------|
| `PemilikKost` | Pengelola koleksi kamar, penghuni, dan riwayat sewa    | `kamar`, `penghuni`, `penyewaan`                 | `tambah_kamar()`, `daftar_penghuni()`, `sewa_kamar()`, `akhiri_sewa()`, `ubah_penghuni()`, `ubah_jadwal_sewa()`, `ringkasan()` |
| `Kamar`       | Kamar kost yang dikelola                               | `nomor_kamar`, `tipe`, `harga_sewa`, `status`    | `tersedia()`, `tempati()`, `kosongkan()`                      |
| `Penghuni`    | Penghuni yang dapat menyewa kamar                      | `id_penghuni`, `nama`, `no_telpon`, `penyewaan_aktif` | `sewa_kamar()`, `keluar_kamar()`, `informasi()`          |
| `Penyewaan`   | Transaksi penyewaan kamar                              | `id_penyewaan`, `penghuni`, `kamar`, `tanggal_masuk`, `jam_masuk`, `tanggal_keluar` | `proses_penyewaan()`, `proses_pengakhiran()`, `ubah_jadwal()` |
| `AplikasiKost`| Service yang menjalankan setiap use case dalam transaksi database | `repository`                          | `baca()`, `tambah_kamar()`, `daftar_penghuni()`, `sewa_kamar()`, `akhiri_sewa()`, `ubah_penghuni()`, `ubah_jadwal_sewa()` |
| `RepositoryMySQL` | Penyimpanan data di MySQL (turunan `RepositoryKost`) | `koneksi`                                      | `baca()`, `transaksi()`                                       |
| `LaporanDetail`, `LaporanRingkas` | Format laporan (turunan `LaporanPenyewaan`, polimorfisme) | -                         | `buat()`                                                      |

## Alur Kerja Singkat
Aplikasi dijalankan dari `main.py`. Setiap form di browser dikirim ke route Flask, route meneruskannya ke `AplikasiKost`, lalu hasilnya disimpan ke MySQL lewat `RepositoryMySQL`. Jika berhasil, muncul notifikasi sukses. Jika gagal, pesan kesalahan tampil di form yang sama dan isian tidak hilang.
- **Tambah kamar:** ditolak jika nomor kamar sudah ada atau harga sewa tidak lebih dari nol. Kamar baru berstatus `tersedia`.
- **Daftarkan penghuni:** data divalidasi, lalu penghuni dibuat dengan ID unik (P001, P002, ...).
- **Edit penghuni:** nama dan nomor telepon dapat diperbaiki, juga saat penghuni sedang menyewa.
- **Sewa kamar:** penghuni harus sudah terdaftar, belum menyewa kamar lain, dan kamar harus tersedia. Tanggal dan jam masuk wajib diisi. Jika berhasil, status kamar menjadi `terisi`. Kamar yang sudah terisi ditolak (F05).
- **Akhiri sewa:** hanya berlaku untuk kamar dengan penyewaan aktif. Tanggal keluar tidak boleh lebih awal dari tanggal masuk, dan status kamar kembali `tersedia`.
- **Edit jadwal sewa:** tanggal dan jam masuk dapat diperbaiki. Tanggal keluar hanya bisa diubah untuk sewa yang sudah selesai. Perubahan ditolak jika jadwalnya bentrok dengan sewa lain di kamar atau penghuni yang sama.
- **Laporan penyewaan:** menampilkan riwayat (penghuni, kamar, tanggal dan jam masuk, tanggal keluar) dalam format detail atau ringkas.

## Struktur File
```
pbo-7/
├── main.py                   # Aplikasi Flask: route dan controller
├── models/                   # Class domain
│   ├── kamar.py              # Class Kamar
│   ├── penghuni.py           # Class Penghuni
│   ├── penyewaan.py          # Class Penyewaan (menghubungkan Penghuni dan Kamar)
│   ├── pemilik_kost.py       # Class PemilikKost (koleksi dan aturan bisnis)
│   └── validasi.py           # Validasi teks, telepon, harga, tanggal, dan jam
├── layanan/
│   ├── aplikasi.py           # Class AplikasiKost (service / use case)
│   ├── repository.py         # Kontrak repository dan implementasi MySQL
│   └── laporan.py            # Laporan detail dan ringkas
├── database/
│   ├── koneksi.py            # Class Database (konfigurasi koneksi MySQL)
│   ├── schema.sql            # Pembuatan database dan tabel
│   └── migrasi_jam_masuk.sql # Menambah kolom jam_masuk pada database lama
├── templates/
│   └── index.html            # Tampilan halaman
└── static/
    ├── css/style.css         # Gaya tampilan
    └── js/script.js          # Interaksi: modal, validasi form, cari dan filter
```

## Tim
**Kelompok 7** (Program Studi S1 Sistem Informasi, Universitas Jambi)
| Nama                          | NIM        | Pembagian Tugas                                   |
|-------------------------------|------------|---------------------------------------------------|
| Ahmad Alfaro Edro Ramadhan    | F1E125063  | main.py, pemilik_kost.py, aplikasi.py, laporan.py |
| Meisyta Marsha Winola         | F1E125025  | kamar.py, penghuni.py, penyewaan.py, validasi.py  |
| Devy Melisa Putri             | F1E125075  | index.html, style.css, script.js                  |
| Muhammad Faishol Hakim        | F1E125027  | koneksi.py, schema.sql, repository.py             |

**Dosen Pengampu:** Edi Saputra, S.T., M.Sc.; Pariyadi, S.Kom., M.Kom.; Hamzah Alghifari, M.Kom.; Muhammad Damas Fatih, S.Kom., M.Kom.
