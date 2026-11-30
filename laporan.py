# LAPORAN PROGRES DESAIN DAN IMPLEMENTASI

## PEMROGRAMAN BERORIENTASI OBJEK (PYTHON)

### MILESTONE 2

Judul Proyek:

Perancangan Sistem Manajemen Kost Berbasis Python Menggunakan Pendekatan Object-Oriented Programming

Disusun oleh:

Kelompok 1

Meisyta Marsha Winola — F1E125025

Muhammad Faisol Hakim — F1E125027

Ahmad Alfaro Edro Ramadhan — F1E125063

Devy Melisa Putri — F1E125075

Dosen Pengampu:

Edi Saputra, S.T., M.Sc.

Pariyadi, S.Kom., M.Kom.

Hamzah Alghifari, S.Kom., M.Kom.

Muhammad Damas Fatih, S.Kom., M.Kom.

JURUSAN TEKNIK ELEKTRO DAN INFORMATIKA

FAKULTAS SAINS DAN TEKNOLOGI

UNIVERSITAS JAMBI

TAHUN 2026

## KELENGKAPAN BERKAS YANG DISIAPKAN

| No. | Berkas/Bukti | Status |
| --- | --- | --- |
| 1 | Laporan Milestone 2 (dokumen ini) | Ada |
| 2 | Diagram kelas dan alur sistem versi terbaru (Gambar 1–5) | Ada |
| 3 | Source code Python dan bedah bagian kode penting (Bab 5–7) | Ada |
| 4 | Bukti eksekusi dan pengujian fitur inti (Bab 8–9) | Ada |
| 5 | Catatan refactoring, kontribusi dan rencana finalisasi (Bab 6, 10–12) | Ada; kontribusi anggota (Bab 11) perlu dilengkapi |

## 1. IDENTITAS PROYEK DAN ACUAN MILESTONE 1

Judul Proyek	: Perancangan Sistem Manajemen Kost Berbasis Python Menggunakan Pendekatan Object-Oriented Programming (sama dengan Milestone 1)

Nomor Kelompok	: Kelompok 1

Nama / NIM anggota	: Meisyta Marsha Winola — F1E125025  
Muhammad Faisol Hakim — F1E125027  
Ahmad Alfaro Edro Ramadhan — F1E125063  
Devy Melisa Putri — F1E125075

Dosen pengampu	: Edi Saputra, S.T., M.Sc.  
Pariyadi, S.Kom., M.Kom.  
Hamzah Alghifari, S.Kom., M.Kom.  
Muhammad Damas Fatih, S.Kom., M.Kom.

Tanggal laporan	: 29 November 2026

Bentuk aplikasi	: Web berbasis Python (Flask) dengan penyimpanan MySQL

Tautan repositori	: Berkas proyek: Kost_Flask_MySQL_Revisi_OOP_2.zip (folder Kost_Flask_MySQL). URL repositori Git: [isi URL repositori kelompok]

## 1.1 Ringkasan Rancangan Awal

Pada Milestone 1, kelompok merancang sistem manajemen kost untuk mengatasi pencatatan manual data kamar, data penghuni, dan penyewaan yang rawan salah catat serta berpotensi menimbulkan penyewaan ganda. Sasaran penggunanya adalah pengelola (pemilik) kost yang perlu memantau ketersediaan kamar secara teratur. Fitur utama dirumuskan dalam lima kebutuhan fungsional, yaitu data kamar (F01), data penghuni (F02), penyewaan (F03), pengakhiran sewa (F04), dan validasi penolakan sewa pada kamar yang tidak tersedia (F05). Desain awal memodelkan empat class, yaitu PemilikKost, Kamar, Penghuni, dan Penyewaan, dengan atribut bersifat private (enkapsulasi) yang diakses melalui method agar validitas data terjaga. Alur kerja dirancang sebagai program konsol dengan enam fitur menu, sedangkan database, antarmuka grafis, dan autentikasi belum diwajibkan pada tahap tersebut. Rencana struktur file memisahkan class, fungsi validasi, dan titik masuk program (main.py).

## 1.2 Target Progres pada Milestone 2

| No. | Target desain/fitur | Kondisi awal (M1) | Target saat M2 |
| --- | --- | --- | --- |
| 1 | Model class utama (Kamar, Penghuni, Penyewaan, PemilikKost) | Tabel atribut–method dan class diagram | Diimplementasi di folder models/ dan lolos uji unit |
| 2 | Proses transaksi utama (sewa, akhiri sewa, validasi F05) | Flowchart konsol dengan enam menu | Kode dapat dieksekusi melalui aplikasi web Flask dan diuji |
| 3 | Penyimpanan data | Belum diwajibkan (rancangan konsol) | Repository MySQL dengan schema.sql, transaksi, dan constraint |
| 4 | Penerapan OOP dan SOLID | Ide desain: enkapsulasi dan validasi | Bukti struktur: abstract class, dependency injection, polimorfisme, refactoring |
| 5 | Pengujian | Skenario uji pada tabel 8.3 M1 | Uji otomatis dengan hasil aktual dan bukti |

## 2. RINGKASAN PROGRES IMPLEMENTASI

| Aspek | Status | Bukti / Keterangan singkat |
| --- | --- | --- |
| Analisis kebutuhan | Revisi | F01–F05 tetap; aturan bisnis diperketat (Bab 3.1) |
| Class diagram terbaru | Selesai | Gambar 1–3 (domain, layanan/penyimpanan, laporan) |
| Class dan object inti | Selesai | models/kamar.py, penghuni.py, penyewaan.py, pemilik_kost.py |
| Konsep OOP | Selesai | Class/object, enkapsulasi, inheritance, abstraction, polimorfisme (Bab 5) |
| Prinsip SOLID | Proses | SRP, OCP, DIP terbukti; ISP dan LSP baru terbukti terbatas (Bab 6) |
| Alur fitur utama | Selesai | Tambah kamar, daftar penghuni, sewa, akhiri sewa, laporan berjalan (Gambar 6–9; uji T01–T19) |
| Penyimpanan MySQL | Proses | schema.sql dan RepositoryMySQL tersedia; uji pada server MySQL nyata belum didokumentasikan |
| Pengujian | Proses | 29 uji otomatis: 29 lulus, 0 gagal; 1 uji manual belum sesuai (M01, Bab 9); MySQL nyata belum diuji |

### 2.1 Capaian Paling Penting

- F05 tegak di tingkat model. Kamar yang sudah terisi tidak dapat disewa kembali; ditunjukkan oleh uji T08 dan test_ganda serta Gambar 7.

- Seluruh alur Milestone 1 berjalan pada aplikasi web Flask: tambah kamar, daftar penghuni, sewa, akhiri sewa, dan laporan (Gambar 6–9).

- Arsitektur berlapis dengan DIP. AplikasiKost bergantung pada RepositoryKost (abstrak); implementasi MySQL dan repository uji di memori saling menggantikan tanpa mengubah service.

- 29 uji otomatis lulus, termasuk pemetaan delapan skenario tabel 8.3 Milestone 1 (T01–T10).

### 2.2 Perbedaan Lingkup dari Milestone 1

- Tetap: empat class domain dan tanggung jawabnya; kebutuhan F01–F05; atribut private dengan validasi; penolakan sewa pada kamar yang tidak tersedia.

- Berubah: (a) bentuk aplikasi dari konsol menjadi web Flask, sehingga menu 1–6 menjadi rute HTTP; (b) data kini disimpan di MySQL melalui repository, sedangkan M1 belum mewajibkan database; (c) struktur file dari berkas datar menjadi paket models/, layanan/, database/, templates/, static/, tests/; (d) PemilikKost tidak lagi memiliki nama_pemilik dan no_telpon, melainkan menjadi pengelola koleksi dan aturan bisnis; (e) pelaporan dipindah ke class LaporanPenyewaan. Alasan utamanya adalah pemisahan tanggung jawab (SRP) dan agar data tidak hilang ketika program ditutup.

- Ditunda: autentikasi pengguna dan proteksi CSRF (sama seperti M1, aplikasi ini prototipe lokal untuk satu pengelola); pengubahan dan penghapusan data kamar/penghuni.

- Dikeluarkan: menu konsol pada main.py dan identitas pemilik pada PemilikKost.

## 3. KETERTELUSURAN KEBUTUHAN DAN FITUR

Tabel berikut menelusuri kebutuhan fungsional Milestone 1 (F01–F05) hingga class/method dan bukti pengujiannya, sebagai praktik ketertelusuran kebutuhan [3]. Bukti uji merujuk pada ID di Bab 9.

| ID | Kebutuhan dari M1 | Class / method terkait | Status + bukti |
| --- | --- | --- | --- |
| F01 | Menyimpan dan menampilkan informasi kamar (nomor, tipe, harga sewa, status) | Kamar (properti, tersedia()); PemilikKost.tambah_kamar(); AplikasiKost.tambah_kamar(); SesiMySQL.tambah_kamar() | Berjalan; T01, T03, T04, Gambar 6. Penyimpanan MySQL belum diuji pada server nyata |
| F02 | Menyimpan informasi penghuni | PemilikKost.daftar_penghuni(); Penghuni; nomor_telepon_valid() | Berjalan; T05, T06 |
| F03 | Penghuni dapat menyewa kamar yang tersedia | Penghuni.sewa_kamar(); Penyewaan.proses_penyewaan(); PemilikKost.sewa_kamar() | Berjalan; T07, T12, Gambar 6 |
| F04 | Memproses penghuni keluar dan mengembalikan status kamar menjadi tersedia | Penghuni.keluar_kamar(); Penyewaan.proses_pengakhiran(); Kamar.kosongkan(); PemilikKost.akhiri_sewa() | Berjalan; T09, T11, T14 |
| F05 | Menolak penyewaan jika kamar tidak tersedia | Penyewaan.proses_penyewaan() (memeriksa Kamar.tersedia()); Kamar.tempati(); UNIQUE kamar_aktif pada schema.sql | Berjalan di kode; T08, test_ganda, Gambar 7. UNIQUE di MySQL belum diuji pada server nyata |
| – | Laporan penyewaan (menu 6 pada flowchart M1) | LaporanPenyewaan.buat(); LaporanDetail; LaporanRingkas | Berjalan; T10, T16, Gambar 9 |

### 3.1 Revisi Kebutuhan atau Aturan Bisnis

| Item | Sebelum (M1) | Sesudah (M2) | Alasan / dampak |
| --- | --- | --- | --- |
| F01 harga sewa | Harga negatif ditolak (flowchart); harus positif (validasi.py) | Harus bilangan bulat > 0, nol juga ditolak; nomor kamar ≤ 30 dan tipe ≤ 60 karakter | Selaras dengan CHECK (harga_sewa > 0) dan panjang kolom pada schema.sql |
| F01 nomor kamar | Ditolak jika sudah ada | Diubah ke huruf besar sebelum diperiksa (a01 menjadi A01); PRIMARY KEY di database | Mencegah A01 dan a01 tercatat sebagai dua kamar |
| F01 status | Atribut yang disimpan pada objek Kamar | Pada database tidak ada kolom status; status diturunkan dari penyewaan aktif | Menghindari status ganda yang tidak sinkron dengan transaksi |
| F02 penghuni | Data diperiksa kevalidannya | Nama tidak kosong (≤ 120); telepon berformat 08… atau +628…; ID otomatis P001, P002, … | Aturan dirinci agar dapat diuji |
| F03 penyewaan | Ditolak jika kamar tidak tersedia | Ditambah: satu penghuni hanya satu sewa aktif; tanggal berformat YYYY-MM-DD; UNIQUE kamar_aktif dan penghuni_aktif | Menutup penyewaan ganda oleh penghuni yang sama dan pada level database |
| F04 pengakhiran | Mencatat tanggal keluar | Tanggal keluar tidak boleh lebih awal dari tanggal masuk (juga CHECK di database) | Mencegah tanggal tidak logis (risiko pada M1) |
| Laporan | Satu riwayat penyewaan | Dua format: LaporanDetail dan LaporanRingkas | Menunjukkan polimorfisme dan OCP |
| Batasan teknologi | Tanpa database, GUI, autentikasi | Web Flask dan MySQL ditambahkan; autentikasi tetap belum ada | Menyesuaikan lingkup Milestone 2 |

## 4. PENYEMPURNAAN ANALISIS DAN DESAIN SISTEM

### 4.1 Class Diagram yang Diperbarui

Class diagram disusun dengan notasi UML [1], [2] dan dibagi tiga gambar agar terbaca. Gambar 1 memperbarui model domain pada Milestone 1; teks biru menandai elemen yang ditambahkan atau diubah. Gambar 2 memperlihatkan lapisan layanan dan penyimpanan yang baru, dan Gambar 3 hierarki laporan.

![gambar_1.png](assets/gambar_1.png)

*Gambar 1. Class diagram model domain hasil revisi pada Milestone 2 (berkas Gambar_1_Class_Diagram_Domain.png)*

![gambar_2.png](assets/gambar_2.png)

*Gambar 2. Class diagram lapisan layanan dan penyimpanan (berkas Gambar_2_Class_Diagram_Layanan.png)*

![gambar_3.png](assets/gambar_3.png)

*Gambar 3. Class diagram hierarki laporan (berkas Gambar_3_Class_Diagram_Laporan.png)*

### 4.2 Analisis Perubahan Desain

| Elemen desain | M1 | M2 | Alasan perubahan |
| --- | --- | --- | --- |
| PemilikKost | Pemilik dengan nama_pemilik, no_telpon; method tambah_kamar, tambah_penghuni, lihat_laporan_penyewaan | Pengelola koleksi kamar, penghuni, penyewaan; method tambah_kamar, daftar_penghuni, sewa_kamar, akhiri_sewa, ringkasan | SRP: identitas pemilik tidak dipakai fitur mana pun; pelaporan dipisah |
| Penghuni | Method daftar_penghuni() pada Penghuni | Pendaftaran dipindah ke PemilikKost.daftar_penghuni(); Penghuni menyimpan referensi sewa aktif | Penghuni tidak perlu mengetahui koleksi seluruh penghuni |
| Hubungan antarclass | Kamar 1–* Penyewaan; Penghuni 1–* Penyewaan; PemilikKost 1–* ketiganya | Penyewaan → Kamar dan → Penghuni (searah); Penghuni → Penyewaan (0..1, sewa aktif); PemilikKost beragregasi | Referensi searah lebih sederhana; Kamar tidak perlu menyimpan daftar transaksi |
| Pelaporan | lihat_laporan_penyewaan() di PemilikKost | LaporanPenyewaan (abstrak) dengan LaporanDetail dan LaporanRingkas | OCP dan polimorfisme: format baru tanpa mengubah class lama |
| Penyimpanan | Tidak ada | AplikasiKost → RepositoryKost → RepositoryMySQL/SesiMySQL; Database untuk koneksi | DIP: aturan bisnis tidak bergantung pada MySQL dan dapat diuji tanpa server |
| Alur transaksi | Menu konsol: input, pemeriksaan, ubah objek di memori | Request web → service → transaksi repository (lock, snapshot, commit/rollback) → model → INSERT/UPDATE | Data persisten; kegagalan memicu rollback tanpa mengubah status |
| Validasi | validasi.py dan getter/setter | Tetap, ditambah constraint database (CHECK, UNIQUE, FOREIGN KEY) | Berlapis: model sebagai sumber aturan, database sebagai pengaman terakhir |

### 4.3 Flowchart / Activity Diagram Terbaru

Menu konsol pada Milestone 1 kini menjadi rute HTTP. Pemetaannya sebagai berikut.

| Menu M1 | Rute M2 | Fungsi controller | Pemanggilan service |
| --- | --- | --- | --- |
| 1 Tambah kamar | POST /kamar | tambah_kamar() | AplikasiKost.tambah_kamar() |
| 2 Lihat daftar kamar | GET / | index() | AplikasiKost.baca() |
| 3 Daftarkan penghuni | POST /penghuni | daftar_penghuni() | AplikasiKost.daftar_penghuni() |
| 4 Sewa kamar | POST /sewa | sewa() | AplikasiKost.sewa_kamar() |
| 5 Akhiri sewa | POST /akhiri | akhiri() | AplikasiKost.akhiri_sewa() |
| 6 Laporan penyewaan | GET /?laporan=detail\|ringkas | index() | LaporanPenyewaan.buat() |
| 0 Keluar | – | – | Server dihentikan manual (Ctrl+C) |

![gambar_4.png](assets/gambar_4.png)

*Gambar 4. Alur proses utama: sewa kamar (F03 dan F05) pada Milestone 2*

![gambar_5.png](assets/gambar_5.png)

*Gambar 5. Alur proses akhiri sewa (F04) pada Milestone 2*

### 4.4 Narasi Hubungan antarobjek

Contoh alur sewa kamar. Ketika pengelola mengirim form Penyewaan, fungsi sewa() pada main.py (controller) memanggil AplikasiKost.sewa_kamar(). Service membuka transaksi melalui RepositoryKost.transaksi(); pada RepositoryMySQL, metode ini membuat koneksi baru lewat Database.koneksi(), mengambil named lock agar operasi tulis tidak bertabrakan, lalu mengembalikan objek SesiKost. Service membaca snapshot data sebagai objek PemilikKost (sesi.baca() memanggil PemilikKost.dari_database()) dan memanggil PemilikKost.sewa_kamar().

PemilikKost mencari objek Penghuni dan Kamar, lalu meminta Penghuni.sewa_kamar() membuat objek Penyewaan. Penyewaan.proses_penyewaan() memeriksa Kamar.tersedia() dan Penghuni.penyewaan_aktif, kemudian memanggil Kamar.tempati() dan Penghuni._pasang_penyewaan(). Jika semua pemeriksaan lolos, service menyimpan transaksi melalui SesiKost.mulai_sewa() dan repository melakukan commit. Jika muncul ValueError, repository melakukan rollback dan controller menampilkan pesan melalui flash.

Pembagian tanggung jawab: Kamar menjaga status dan atribut kamar; Penyewaan menjaga siklus transaksi; Penghuni menjaga relasi sewa aktif; PemilikKost mengoordinasi koleksi; AplikasiKost mengatur use case dan batas transaksi; repository mengurus SQL. Dengan pembagian ini, perubahan skema SQL hanya menyentuh layanan/repository.py, sedangkan aturan sewa tetap di model. Karena setiap permintaan web membangun ulang objek domain dari database, objek tidak menyimpan keadaan antarpermintaan.

## 5. IMPLEMENTASI KONSEP OOP

Penamaan class, method, dan variabel mengikuti konvensi PEP 8 [6]; konsep OOP Python mengacu pada [4], [5].

| Konsep OOP | Lokasi dalam kode | Penjelasan penerapan + bukti |
| --- | --- | --- |
| Class & object | models/kamar.py (Kamar); penghuni.py; penyewaan.py; pemilik_kost.py | Objek dibuat dalam alur nyata: PemilikKost.tambah_kamar() membuat Kamar(nomor, tipe, int(harga)); Penghuni.sewa_kamar() membuat Penyewaan(self, kamar, tanggal_masuk); main.py membuat AplikasiKost(RepositoryMySQL()). Bukti: T01, T05, T07. |
| Enkapsulasi | Kamar, Penghuni, Penyewaan, PemilikKost, Database | Atribut private (__harga_sewa, __status, dll.) diakses lewat @property; setter tipe dan harga_sewa memvalidasi; nomor_kamar tanpa setter; PemilikKost mengembalikan tuple. Bukti T18: akses __harga_sewa dan penetapan nomor_kamar menghasilkan AttributeError, harga −1 ditolak ValueError. |
| Inheritance | LaporanDetail, LaporanRingkas → LaporanPenyewaan; RepositoryMySQL → RepositoryKost; SesiMySQL → SesiKost; KesalahanPenyimpanan → RuntimeError | Hubungan is-a: setiap laporan adalah LaporanPenyewaan; RepositoryMySQL adalah RepositoryKost. Class domain sengaja tidak memakai inheritance (Penghuni berdiri sendiri) karena tidak ada perilaku bersama. |
| Abstraction | RepositoryKost, SesiKost, LaporanPenyewaan (ABC + @abstractmethod) | Kontrak: baca() dan transaksi(); lima operasi sesi; buat(transaksi) -> str. Bukti T17: instansiasi langsung ketiganya menghasilkan TypeError. |
| Polimorfisme | LaporanPenyewaan.buat(); method pada SesiKost | main.py memanggil laporan.get(jenis, ...).buat(kost.penyewaan) tanpa mengetahui subclass konkret. AplikasiKost memakai RepositoryMySQL maupun RepoUji lewat antarmuka yang sama. Bukti: T10, T16. |
| Asosiasi & agregasi | PemilikKost; Penyewaan; Penghuni.__penyewaan_aktif | PemilikKost menyimpan referensi kamar, penghuni, penyewaan; Penyewaan menyimpan referensi (bukan salinan) Penghuni dan Kamar. Bukti: T19, test_mulai. |

### 5.1 Potongan Kode OOP

(a) Enkapsulasi dan validasi — models/kamar.py (dipersingkat)

| # Nama file: models/kamar.py<br>class Kamar:<br>    def __init__(self, nomor_kamar: str, tipe: str, harga_sewa: int) -> None:<br>        self.__nomor_kamar = teks_wajib(nomor_kamar, "Nomor kamar").upper()<br>        self.__tipe = teks_wajib(tipe, "Tipe kamar")<br>        self.__harga_sewa = harga_valid(harga_sewa)<br>        self.__status = "tersedia"<br>    ...<br>    @harga_sewa.setter<br>    def harga_sewa(self, nilai: int) -> None:<br>        self.__harga_sewa = harga_valid(nilai)<br>    ...<br>    def tempati(self) -> None:<br>        if not self.tersedia():<br>            raise ValueError(f"Kamar {self.nomor_kamar} tidak tersedia (sudah terisi).")<br>        self.__status = "terisi" |
| --- |

Penjelasan: atribut private dibuat dan divalidasi saat objek dibuat; harga_sewa hanya berubah lewat setter yang menolak nilai tidak sah, dan status hanya berubah lewat tempati()/kosongkan(). Method dipanggil oleh Penyewaan, sehingga aturan F05 berada di dekat datanya (F01, F05).

(b) Interaksi antarobjek dan F05 — models/penghuni.py dan models/penyewaan.py (dipersingkat)

| # Nama file: models/penghuni.py<br>    def sewa_kamar(self, kamar: Kamar, tanggal_masuk: str \| date) -> Penyewaan:<br>        from .penyewaan import Penyewaan<br>        transaksi = Penyewaan(self, kamar, tanggal_masuk)<br>        transaksi.proses_penyewaan()<br>        return transaksi<br> <br># Nama file: models/penyewaan.py<br>    def proses_penyewaan(self) -> None:<br>        if self.__sudah_dimulai:<br>            raise ValueError("Transaksi sudah pernah diproses.")<br>        if not self.kamar.tersedia():<br>            raise ValueError(f"Kamar {self.kamar.nomor_kamar} tidak tersedia.")<br>        if self.penghuni.penyewaan_aktif is not None:<br>            raise ValueError(f"Penghuni {self.penghuni.id_penghuni} masih menyewa.")<br>        self.kamar.tempati()<br>        self.penghuni._pasang_penyewaan(self)<br>        self.__sudah_dimulai = True |
| --- |

Penjelasan: Penghuni.sewa_kamar() membuat transaksi lalu memanggil proses_penyewaan(), yang menolak sewa bila kamar tidak tersedia atau penghuni masih menyewa, dan baru kemudian mengubah status kamar dan relasi penghuni. Urutan ini menjamin status tidak berubah ketika pemeriksaan gagal (F03, F05; uji T08, T12).

(c) Abstraksi dan polimorfisme — layanan/laporan.py dan main.py

| # Nama file: layanan/laporan.py<br>class LaporanPenyewaan(ABC):<br>    @abstractmethod<br>    def buat(self, transaksi) -> str:<br>        pass<br> <br>class LaporanRingkas(LaporanPenyewaan):<br>    def buat(self, transaksi) -> str:<br>        data = tuple(transaksi)<br>        aktif = sum(s.aktif for s in data)<br>        return f'Total: {len(data)} \| Aktif: {aktif} \| Selesai: {len(data) - aktif}'<br> <br># Nama file: main.py<br>    laporan = {'detail': LaporanDetail(), 'ringkas': LaporanRingkas()}<br>    def index():<br>        jenis = request.args.get('laporan', 'detail')<br>        kost = layanan.baca()<br>        return render_template('index.html', kost=kost,<br>                               laporan=laporan.get(jenis, laporan['detail']).buat(kost.penyewaan),<br>                               jenis=jenis) |
| --- |

Penjelasan: index() pada controller memilih objek laporan berdasarkan parameter ?laporan= dan memanggil buat(); LaporanDetail menghasilkan baris riwayat, LaporanRingkas menghasilkan total, aktif, dan selesai. Fitur ini menjawab kebutuhan laporan penyewaan pada Milestone 1 (menu 6).

## 6. BUKTI INTEGRASI PRINSIP SOLID

Prinsip SOLID mengacu pada [7], dan pola Repository pada [8]. Matriks berikut disusun dari keputusan desain nyata pada kode.

| Prinsip | Class / modul / method | Alasan desain dan bukti |
| --- | --- | --- |
| SRP – Single Responsibility | Kamar, Penyewaan, AplikasiKost, RepositoryMySQL/SesiMySQL, Database, LaporanDetail/LaporanRingkas, validasi.py, main.py | Satu alasan berubah per class: Kamar → aturan status kamar; Penyewaan → siklus transaksi; AplikasiKost → koordinasi use case dan transaksi (tanpa SQL/HTML); repository → SQL; Database → konfigurasi dan koneksi; main.py → HTTP. Bukti: modul models/ tidak mengimpor Flask maupun MySQL. |
| OCP – Open/Closed | LaporanPenyewaan + subclass; RepositoryKost | Format laporan baru berupa subclass baru. Bukti T16: LaporanAktifSaja pada tes dipakai tanpa mengubah kode produksi. Catatan: mendaftarkan jenis laporan baru masih memerlukan satu entri pada dict laporan di main.py (belum sepenuhnya tertutup). |
| LSP – Liskov Substitution | LaporanDetail/LaporanRingkas sebagai LaporanPenyewaan; RepoUji sebagai RepositoryKost | Semua subclass laporan menerima koleksi transaksi dan mengembalikan str, termasuk koleksi kosong (T16). RepoUji menggantikan RepositoryMySQL pada seluruh uji service. Batasan: RepoUji tidak memodelkan rollback, sehingga kesetaraan dengan MySQL hanya terbukti terbatas. |
| ISP – Interface Segregation | RepositoryKost (2 method) terpisah dari SesiKost (5 operasi) | Pemanggil repository hanya melihat baca() dan transaksi(); operasi sesi hanya tersedia di dalam blok transaksi, dan controller hanya memakai AplikasiKost. Status: sebagian, karena SesiKost masih satu kontrak lima method. |
| DIP – Dependency Inversion | AplikasiKost(repository); buat_app(repository=None); RepositoryMySQL(koneksi=None) | Service bergantung pada abstraksi dan menerima dependensi lewat constructor; main.py merakit objek konkret. Bukti: RepoUji menggantikan MySQL (29 uji tanpa server); test_injeksi_koneksi menyuntikkan factory koneksi tiruan. Catatan: abstraksi dan implementasi MySQL masih satu modul (repository.py). |

### 6.1 Refactoring: Masalah → Perubahan → Dampak

| Temuan / code smell | Prinsip | Tindakan refactoring | Bukti setelah perbaikan |
| --- | --- | --- | --- |
| Desain M1: PemilikKost menanggung identitas, koleksi, aturan bisnis, dan pelaporan sekaligus | SRP | Identitas dihapus; pelaporan dipindah ke LaporanPenyewaan; SQL ke repository; koneksi ke Database | models/pemilik_kost.py, layanan/laporan.py, database/koneksi.py; T10, T19 |
| Risiko: format laporan baru memaksa percabangan if/else pada satu method | OCP | Abstraksi LaporanPenyewaan dengan subclass per format | T16 menambah subclass baru tanpa mengubah kode lama |
| Risiko: service yang langsung memakai MySQL tidak dapat diuji tanpa server | DIP | AplikasiKost menerima RepositoryKost lewat constructor | 29 uji berjalan memakai RepoUji, tanpa server MySQL |
| Temuan uji M01: harga non-angka menampilkan pesan bawaan Python (int() pada PemilikKost.tambah_kamar()) | SRP / validasi | Belum dikerjakan; direncanakan memindahkan konversi ke fungsi validasi dengan pesan berbahasa Indonesia | Belum ada; tercatat pada backlog (Bab 12.2) |

### 6.2 Bukti Before–After

Sebelum: pada desain Milestone 1 (tabel bab 7), PemilikKost memuat atribut nama_pemilik dan no_telpon serta tiga method yang mencakup penambahan data dan pelaporan, sehingga satu class memiliki beberapa alasan untuk berubah. Pada M1 desain ini belum berupa kode.

Sesudah: PemilikKost hanya mengelola koleksi dan aturan bisnis, sedangkan pelaporan berada di hierarki LaporanPenyewaan. Perilaku fitur tetap sama atau lebih benar karena aturan (misalnya penolakan sewa ganda) kini diuji otomatis.

| # SEBELUM (desain M1, tabel bab 7; bukan kode)<br>PemilikKost: atribut nama_pemilik, no_telpon<br>             method  tambah_kamar(), tambah_penghuni(), lihat_laporan_penyewaan()<br> <br># SESUDAH (kode M2) - models/pemilik_kost.py<br>class PemilikKost:<br>    def __init__(self):<br>        self.__kamar = {}<br>        self.__penghuni = {}<br>        self.__penyewaan = []<br>    def tambah_kamar(self, nomor, tipe, harga):<br>    def daftar_penghuni(self, nama, telepon):<br>    def sewa_kamar(self, identitas, nomor, tanggal):<br>    def akhiri_sewa(self, nomor, tanggal):<br>    def ringkasan(self):<br> <br># SESUDAH (kode M2) - layanan/laporan.py<br>class LaporanPenyewaan(ABC): ...   # LaporanDetail dan LaporanRingkas mewarisinya |
| --- |

## 7. STRUKTUR FILE DAN PROGRES IMPLEMENTASI PYTHON

Pohon direktori aktual proyek (berkas test_skenario_m2.py ditambahkan pada Milestone 2):

| Kost_Flask_MySQL/<br>├── main.py<br>├── requirements.txt<br>├── README.md<br>├── database/<br>│   ├── __init__.py<br>│   ├── koneksi.py<br>│   └── schema.sql<br>├── models/<br>│   ├── __init__.py<br>│   ├── kamar.py<br>│   ├── pemilik_kost.py<br>│   ├── penghuni.py<br>│   ├── penyewaan.py<br>│   └── validasi.py<br>├── layanan/<br>│   ├── __init__.py<br>│   ├── aplikasi.py<br>│   ├── laporan.py<br>│   └── repository.py<br>├── templates/<br>│   └── index.html<br>├── static/<br>│   ├── css/style.css<br>│   └── js/script.js<br>└── tests/<br>    ├── test_database.py<br>    ├── test_kost.py<br>    └── test_skenario_m2.py   (baru pada M2) |
| --- |

| Modul/file yang sudah ada | Peran / class utama | Status implementasi | Cara menguji |
| --- | --- | --- | --- |
| main.py | Controller Flask: buat_app() dan rute | Berjalan | python main.py (butuh MySQL) atau test client pada test_skenario_m2.py |
| models/kamar.py, penghuni.py, penyewaan.py, pemilik_kost.py | Entity dan aturan bisnis | Berjalan | T01–T19, test_kost.py |
| models/validasi.py | Fungsi validasi input | Berjalan | T03, T06, T13 |
| layanan/aplikasi.py | Service AplikasiKost | Berjalan | test_kost.py, test_skenario_m2.py |
| layanan/laporan.py | Hierarki laporan | Berjalan | T10, T16 |
| layanan/repository.py | Kontrak repository/sesi dan implementasi MySQL | Proses: SQL berparameter teruji, eksekusi MySQL nyata belum | test_sql_parameter, test_database.py (mock) |
| database/koneksi.py, schema.sql | Class Database; DDL tabel dan constraint | Kode teruji dengan mock; DDL belum dijalankan dalam pengujian ini | test_database.py; jalankan schema.sql di MySQL |
| templates/, static/ | View HTML, CSS, JavaScript | Berjalan | Gambar 6–9 |
| tests/ | Pengujian otomatis | Berjalan | python -m unittest discover -s tests -v |

### 7.1 Petunjuk Menjalankan Aplikasi

Kebutuhan: Python 3.10 atau lebih baru; MySQL Server 8.0.16 atau lebih baru (disarankan 8.4); pustaka Flask 3.x dan mysql-connector-python 8.4 s.d. <10 (requirements.txt). Pengujian pada laporan ini dijalankan dengan Python 3.12.3 dan Flask 3.1.3.

| python --version<br>python -m pip install -r requirements.txt<br> <br># Jalankan database/schema.sql di MySQL Workbench (membuat db_kost), lalu (PowerShell):<br>$env:DB_HOST = "127.0.0.1"<br>$env:DB_PORT = "3306"<br>$env:DB_USER = "root"<br>$env:DB_PASSWORD = "<password MySQL lokal>"<br>$env:DB_NAME = "db_kost"<br>python main.py            # buka http://127.0.0.1:5000<br> <br># Pengujian (tanpa server MySQL):<br>python -m unittest discover -s tests -v |
| --- |

## 8. PROGRES FITUR INTI DAN BUKTI EKSEKUSI

| Fitur / skenario | Kondisi saat ini | Bukti / lokasi | Rencana bila belum selesai |
| --- | --- | --- | --- |
| Menampilkan data kamar, penghuni, statistik | Selesai | Gambar 6; T04 | – |
| Tambah kamar dan daftar penghuni | Selesai | T01, T05; Gambar 6 | – |
| Proses sewa dan akhiri sewa | Selesai | T07, T09; Gambar 6, 9 | – |
| Validasi input tidak sah dan sewa ganda (F05) | Selesai | Gambar 7, 8; T02, T03, T06, T08, T11–T15 | – |
| Laporan detail dan ringkas | Selesai | Gambar 9; T10, T16 | – |
| Pesan kesalahan untuk harga non-angka | Proses | Uji manual M01 (Bab 9) | Validasi harga dengan pesan berbahasa Indonesia pada Milestone 3 |
| Persistensi pada MySQL nyata | Proses | RepositoryMySQL, schema.sql; uji mock | Uji end-to-end pada MySQL dan dokumentasi sebelum Milestone 3 |

Catatan bukti: tangkapan layar diambil dari aplikasi Flask yang berjalan dengan repository berbasis memori (RepoUji) yang disuntikkan menggantikan MySQL melalui dependency injection. Teks “tersimpan di MySQL” pada halaman adalah teks bawaan antarmuka. Perilaku pada MySQL nyata masih perlu didokumentasikan (Bab 12.2).

![gambar_6.png](assets/gambar_6.png)

*Gambar 6. Bukti eksekusi fitur inti sewa kamar: pesan berhasil, statistik, dan status A01 menjadi “terisi”*

![gambar_7.png](assets/gambar_7.png)

*Gambar 7. Bukti validasi F05: sewa kamar A02 yang sudah terisi ditolak (formulir dari halaman yang sudah usang dikirim)*

![gambar_8.png](assets/gambar_8.png)

*Gambar 8. Bukti penanganan kasus negatif: nomor kamar duplikat (a01) ditolak*

![gambar_9.png](assets/gambar_9.png)

*Gambar 9. Laporan penyewaan format detail (atas) dan ringkas (bawah)*

## 9. PENGUJIAN DAN EVALUASI SEMENTARA

Skenario T01–T19 berada pada tests/test_skenario_m2.py dan memetakan tabel 8.3 Milestone 1 (T01–T10) serta aturan bisnis hasil penyempurnaan (T11–T19). Pengujian web memakai Flask test client dengan RepoUji; MySQL nyata tidak diuji.

| ID | Skenario uji | Input / kondisi | Hasil diharapkan | Hasil aktual + status |
| --- | --- | --- | --- | --- |
| T01 | Tambah kamar valid | a01, AC, 800000 | Pesan sukses; A01 tampil “tersedia”, Rp800.000 | Sesuai; Lulus |
| T02 | Nomor kamar duplikat | a01 setelah A01 ada | Ditolak; kamar tetap 1 | Pesan “Nomor kamar sudah terdaftar.”; Lulus |
| T03 | Harga negatif dan nol | −5 dan 0 | Ditolak; tidak tersimpan | Pesan “Harga sewa harus bilangan bulat lebih dari nol.”; Lulus |
| T04 | Lihat daftar kamar | Dua kamar terdaftar | Nomor, tipe, harga, status tampil | Kedua baris tampil; Lulus |
| T05 | Daftar penghuni valid | Budi, Sari (telepon valid) | ID unik P001, P002 | Sesuai; Lulus |
| T06 | Penghuni tidak valid | Telepon abc; nama kosong | Pesan error spesifik | Sesuai; Lulus |
| T07 | Sewa kamar tersedia | P001, A01, 2026-11-24 | Pesan sukses; A01 “terisi” | Sesuai; Lulus |
| T08 | Sewa kamar terisi (F05) | P002 menyewa A01 | Ditolak; status tidak berubah | “Kamar A01 tidak tersedia.”; Lulus |
| T09 | Akhiri sewa | A01, 2026-11-25 | Tanggal keluar tercatat; A01 “tersedia” | Sesuai; Lulus |
| T10 | Laporan detail dan ringkas | Satu sewa selesai, satu aktif | Riwayat dan total sesuai | “Total: 2 \| Aktif: 1 \| Selesai: 1”; Lulus |
| T11 | Tanggal keluar sebelum masuk | Keluar 2026-11-23, masuk 11-24 | Ditolak | Pesan sesuai; Lulus |
| T12 | Satu penghuni satu sewa aktif | P001 menyewa A02 saat masih menyewa A01 | Ditolak | “Penghuni P001 masih menyewa.”; Lulus |
| T13 | Format tanggal salah | 24-11-2026 | Ditolak | Pesan format YYYY-MM-DD; Lulus |
| T14 | Akhiri kamar tanpa sewa aktif | A02 | Ditolak | Pesan sesuai; Lulus |
| T15 | Penghuni/kamar tidak ada | P999 | Ditolak | Pesan sesuai; Lulus |
| T16 | Polimorfisme/OCP/LSP laporan | Tiga subclass, termasuk subclass baru | Semua mengembalikan str | Sesuai; Lulus |
| T17 | Abstraksi | Instansiasi ABC langsung | TypeError | TypeError; Lulus |
| T18 | Enkapsulasi Kamar | Akses atribut private, ubah nomor, harga −1 | AttributeError/ValueError | Sesuai; Lulus |
| T19 | Rekonstruksi dari data tersimpan | Sewa lalu baca ulang repository | Status [terisi, tersedia]; sewa aktif 1 | Sesuai; Lulus |
| M01 | Harga non-angka (uji manual) | abc dan 12.5 | Pesan error ramah berbahasa Indonesia | Pesan bawaan Python “invalid literal for int()…”; Tidak sesuai |

Sepuluh uji unit awal kelompok (test_kost.py dan test_database.py) seluruhnya lulus: test_kamar, test_penghuni, test_mulai, test_ganda, test_akhiri, test_laporan, test_sql_parameter, test_konfigurasi_dan_koneksi, test_repository_memakai_database, dan test_injeksi_koneksi.

### 9.1 Ringkasan Hasil Pengujian

Jumlah skenario yang dijalankan: 30 (29 otomatis: 10 uji awal + 19 skenario T01–T19; 1 manual: M01)

Jumlah lulus: 29 skenario

Jumlah gagal / belum diuji: 1 tidak sesuai (M01); integrasi MySQL nyata belum diuji

Masalah terpenting: pengujian belum menyentuh server MySQL, sehingga GET_LOCK, kolom UNIQUE bangkitan, dan CHECK baru terbukti lewat desain, mock, dan test double. Selain itu M01: pesan bawaan Python tampil kepada pengguna bila harga dikirim bukan angka.

Uji kepekaan: ketika pemeriksaan ketersediaan kamar sengaja dihapus pada salinan kode, dua uji gagal (test_ganda dan T08), sehingga uji F05 terbukti mampu mendeteksi kerusakan aturan.

### 9.2 Bukti Pengujian

| > python -m unittest discover -s tests -v<br>test_database.TestDatabase.test_injeksi_koneksi ... ok<br>test_database.TestDatabase.test_konfigurasi_dan_koneksi ... ok<br>test_database.TestDatabase.test_repository_memakai_database ... ok<br>test_kost.TestKost.test_akhiri ... ok<br>test_kost.TestKost.test_ganda ... ok<br>test_kost.TestKost.test_kamar ... ok<br>test_kost.TestKost.test_laporan ... ok<br>test_kost.TestKost.test_mulai ... ok<br>test_kost.TestKost.test_penghuni ... ok<br>test_kost.TestKost.test_sql_parameter ... ok<br>test_skenario_m2.TestSkenarioM2.test_t01_tambah_kamar_valid ... ok<br>test_skenario_m2.TestSkenarioM2.test_t02_kamar_duplikat_ditolak ... ok<br>test_skenario_m2.TestSkenarioM2.test_t03_harga_negatif_dan_nol_ditolak ... ok<br>test_skenario_m2.TestSkenarioM2.test_t04_lihat_daftar_kamar ... ok<br>test_skenario_m2.TestSkenarioM2.test_t05_daftar_penghuni_valid_id_unik ... ok<br>test_skenario_m2.TestSkenarioM2.test_t06_penghuni_tidak_valid_ditolak ... ok<br>test_skenario_m2.TestSkenarioM2.test_t07_sewa_kamar_tersedia ... ok<br>test_skenario_m2.TestSkenarioM2.test_t08_sewa_kamar_terisi_ditolak_f05 ... ok<br>test_skenario_m2.TestSkenarioM2.test_t09_akhiri_sewa ... ok<br>test_skenario_m2.TestSkenarioM2.test_t10_laporan_detail_dan_ringkas ... ok<br>test_skenario_m2.TestSkenarioM2.test_t11_tanggal_keluar_sebelum_masuk_ditolak ... ok<br>test_skenario_m2.TestSkenarioM2.test_t12_satu_penghuni_satu_sewa_aktif ... ok<br>test_skenario_m2.TestSkenarioM2.test_t13_format_tanggal_salah_ditolak ... ok<br>test_skenario_m2.TestSkenarioM2.test_t14_akhiri_kamar_tanpa_sewa_aktif_ditolak ... ok<br>test_skenario_m2.TestSkenarioM2.test_t15_penghuni_atau_kamar_tidak_ada ... ok<br>test_skenario_m2.TestSkenarioM2.test_t16_polimorfisme_dan_ocp_laporan ... ok<br>test_skenario_m2.TestSkenarioM2.test_t17_abstraksi_tidak_dapat_diinstansiasi ... ok<br>test_skenario_m2.TestSkenarioM2.test_t18_enkapsulasi_kamar ... ok<br>test_skenario_m2.TestSkenarioM2.test_t19_status_kamar_dibaca_ulang_dari_data_tersimpan ... ok<br> <br>----------------------------------------------------------------------<br>Ran 29 tests in 0.258s<br> <br>OK |
| --- |

*Gambar 10. Keluaran pengujian (nama test disederhanakan dari keluaran asli unittest)*

## 10. KENDALA, DEBUGGING, DAN MITIGASI

| Masalah/error | Penyebab / analisis | Solusi atau upaya | Status |
| --- | --- | --- | --- |
| ImportError: cannot import name 'Penghuni' from partially initialized module (impor melingkar) | penghuni.py memerlukan Penyewaan untuk membuat transaksi, sedangkan penyewaan.py memerlukan Penghuni untuk validasi tipe | Anotasi memakai from __future__ import annotations dan TYPE_CHECKING; impor Penyewaan ditunda ke dalam sewa_kamar() | Selesai (semua uji lulus) |
| Status kamar berisiko tidak sinkron dengan transaksi | Status yang disimpan terpisah dapat berbeda dari penyewaan aktif | Tabel kamar tanpa kolom status; objek direkonstruksi dari data lewat PemilikKost.dari_database() | Selesai (T19) |
| Risiko penyewaan ganda pada akses bersamaan | Pemeriksaan di aplikasi dapat terlewat bila dua permintaan berjalan paralel | Operasi tulis diserialkan oleh GET_LOCK; kolom UNIQUE kamar_aktif/penghuni_aktif; IntegrityError diubah menjadi ValueError | Proses (belum diuji paralel di MySQL) |
| Pesan error harga non-angka (M01) | int(harga) pada PemilikKost.tambah_kamar() meneruskan ValueError bawaan Python | Belum diperbaiki; konversi akan dipindah ke validasi dengan pesan berbahasa Indonesia | Proses |
| Perbedaan konfigurasi MySQL antar komputer anggota | Versi server, akun, dan password berbeda | Konfigurasi lewat variabel lingkungan DB_*; README Windows; syarat MySQL 8.0.16+ agar CHECK berlaku | Berjalan |

### 10.1 Refleksi Teknik Debugging

Contoh konkret: kesalahan impor melingkar antara Penghuni dan Penyewaan. Untuk mendokumentasikan penyebabnya, kesalahan direproduksi pada salinan kode dengan memindahkan baris from .penyewaan import Penyewaan ke tingkat modul di models/penghuni.py, lalu menjalankan python -c "from models.pemilik_kost import PemilikKost". Traceback (path dipersingkat) menunjukkan rantai pemilik_kost → penghuni → penyewaan → penghuni: ketika penyewaan.py meminta Penghuni, modul penghuni baru setengah dimuat sehingga namanya belum ada.

| Traceback (most recent call last):<br>  File "models/pemilik_kost.py", line 3, in <module><br>    from models.penghuni import Penghuni<br>  File "models/penghuni.py", line 8, in <module><br>    from .penyewaan import Penyewaan<br>  File "models/penyewaan.py", line 7, in <module><br>    from .penghuni import Penghuni<br>ImportError: cannot import name 'Penghuni' from partially initialized module<br>'models.penghuni' (most likely due to a circular import) |
| --- |

Penyebab diisolasi dengan membaca urutan impor pada traceback. Perbaikan yang berlaku di kode saat ini: penghuni.py hanya mengimpor Penyewaan di bawah TYPE_CHECKING untuk anotasi dan mengimpornya di dalam sewa_kamar() saat benar-benar dibutuhkan. Hasilnya, seluruh 29 uji lulus (Gambar 10).

## 11. PEMBAGIAN PEKERJAAN DAN CATATAN PROGRES

| Anggota / NIM | Pekerjaan yang ditangani | Hasil/bukti kontribusi | Tindak lanjut |
| --- | --- | --- | --- |
| Meisyta Marsha Winola / F1E125025 | [Isi modul/fungsi yang dikerjakan pada M2] | [File/commit/screenshot] | [Target lanjut] |
| Muhammad Faisol Hakim / F1E125027 | [Isi modul/fungsi yang dikerjakan pada M2] | [File/commit/screenshot] | [Target lanjut] |
| Ahmad Alfaro Edro Ramadhan / F1E125063 | [Isi modul/fungsi yang dikerjakan pada M2] | [File/commit/screenshot] | [Target lanjut] |
| Devy Melisa Putri / F1E125075 | [Isi modul/fungsi yang dikerjakan pada M2] | [File/commit/screenshot] | [Target lanjut] |

### 11.1 Log Progres / Git (jika tersedia)

| Tanggal | Kegiatan / perubahan | Pelaksana | Bukti |
| --- | --- | --- | --- |
| 26/11/26 | Berkas proyek Kost_Flask_MySQL_Revisi_OOP_2 tersusun (cap waktu berkas pada arsip) | [Nama] | Berkas .zip; [commit hash] |
| 29/11/26 | Penambahan tests/test_skenario_m2.py dan penyusunan laporan Milestone 2 | [Nama] | test_skenario_m2.py; [commit hash] |

## 12. EVALUASI MANDIRI DAN RENCANA MILESTONE 3

### 12.1 Evaluasi atas Desain dan Implementasi

1. Bagian desain yang paling berhasil ditingkatkan sejak Milestone 1 adalah pemisahan tanggung jawab: PemilikKost yang semula multifungsi kini terpisah menjadi model domain, service, repository, dan laporan (Gambar 1–3). Buktinya, 29 uji berjalan tanpa server MySQL.

1. Prinsip yang paling kuat adalah DIP pada AplikasiKost yang menerima RepositoryKost, dibuktikan oleh RepoUji yang menggantikan RepositoryMySQL; SRP juga kuat karena models/ bebas dari Flask dan MySQL.

1. ISP perlu perbaikan karena SesiKost masih satu kontrak lima method; LSP karena RepoUji tidak memodelkan rollback dan uji laporan baru memeriksa tipe str; OCP karena jenis laporan baru masih perlu didaftarkan manual pada main.py.

1. Risiko teknis terbesar jika dipresentasikan sekarang adalah integrasi MySQL nyata (GET_LOCK, kolom UNIQUE bangkitan, CHECK, versi MySQL 8.0.16+) yang belum diuji end-to-end, serta pesan error harga non-angka (M01) dan belum adanya autentikasi/CSRF.

### 12.2 Backlog Prioritas sampai Milestone 3

| Prioritas | Pekerjaan tersisa | PIC | Target / bukti selesai |
| --- | --- | --- | --- |
| Tinggi | Uji integrasi pada MySQL nyata: jalankan schema.sql, sewa–akhiri–sewa ulang, sewa ganda, restart server dan cek data tetap ada | [Nama] | Tangkapan layar dan catatan uji sebelum P16 |
| Tinggi | Perbaiki validasi harga non-angka (M01) dan tambahkan uji otomatis | [Nama] | Uji lulus |
| Sedang | Regresi dan refactoring ISP/LSP; batas maksimum harga sesuai tipe BIGINT; uji kontrak untuk setiap implementasi repository | [Nama] | Tabel tes dan kode |
| Rendah | Dokumentasi, slide presentasi, dan opsional autentikasi/CSRF | [Nama] | Slide/demo terbarui |

Pada pertemuan 15, proyek dibimbing menuju finalisasi; pada pertemuan 16, kelompok menyajikan hasil implementasi final dan presentasi sebagai Milestone 3 (bobot 20% sesuai RPS).

## 13. PENUTUP

Pada Milestone 2, rancangan Milestone 1 telah diwujudkan menjadi aplikasi web Python yang menjalankan seluruh alur utama: pengelolaan kamar dan penghuni, penyewaan, pengakhiran sewa, serta laporan. Aturan F05 tegak pada model dan teruji, sehingga kamar yang terisi tidak dapat disewa ulang. Desain disempurnakan menjadi arsitektur berlapis dengan abstraksi repository dan hierarki laporan, dan 29 uji otomatis lulus.

Penerapan OOP (enkapsulasi, inheritance, abstraction, polimorfisme) dan SOLID (SRP, OCP, DIP kuat; ISP dan LSP masih terbatas) telah dibuktikan pada kode. Prioritas berikutnya adalah menguji integrasi pada MySQL nyata, memperbaiki pesan error harga non-angka, dan menyempurnakan ISP/LSP sebelum finalisasi dan presentasi pada Milestone 3.

## DAFTAR PUSTAKA

[1] G. Booch, R. A. Maksimchuk, M. W. Engel, B. J. Young, J. Conallen, and K. A. Houston, Object-Oriented Analysis and Design with Applications, 3rd ed. Boston, MA, USA: Addison-Wesley, 2007.

[2] M. Fowler, UML Distilled: A Brief Guide to the Standard Object Modeling Language, 3rd ed. Boston, MA, USA: Addison-Wesley, 2004.

[3] I. Sommerville, Software Engineering, 10th ed. Harlow, U.K.: Pearson, 2016.

[4] M. Lutz, Learning Python, 5th ed. Sebastopol, CA, USA: O'Reilly Media, 2013.

[5] Python Software Foundation, "Classes," The Python Tutorial, Python 3 Documentation. [Online]. Available: https://docs.python.org/3/tutorial/classes.html. [Accessed: Oct. 30, 2026].

[6] G. van Rossum, B. Warsaw, and A. Coghlan, "PEP 8 – Style Guide for Python Code," Python Enhancement Proposals, 2001. [Online]. Available: https://peps.python.org/pep-0008/. [Accessed: Oct. 30, 2026].

[7] R. C. Martin, Agile Software Development: Principles, Patterns, and Practices. Upper Saddle River, NJ, USA: Prentice Hall, 2003.

[8] M. Fowler, Patterns of Enterprise Application Architecture. Boston, MA, USA: Addison-Wesley, 2002.

## LAMPIRAN

| Lampiran | Isi | Lokasi berkas |
| --- | --- | --- |
| A | Diagram class dan flowchart resolusi penuh (Gambar 1–5) | Gambar_1…5_*.png |
| B | Tangkapan layar hasil eksekusi (Gambar 6–9) | Gambar_6…9_*.png |
| C | Source code proyek dan uji skenario baru | Kost_Flask_MySQL_Revisi_OOP_2.zip; tests/test_skenario_m2.py |
| D | Log pengujian | Bab 9.2 (Gambar 10) |
| E | Dokumentasi kontribusi / tangkapan commit | [Sisipkan tautan atau tangkapan commit] |
| F | Petunjuk menjalankan aplikasi | Bab 7.1 |
| G | Tangkapan layar aplikasi pada MySQL nyata | [Sisipkan setelah uji integrasi MySQL] |

## CHECKLIST SEBELUM DIKUMPULKAN

| Aspek yang dicek | Ya / Belum |
| --- | --- |
| Judul dan kelompok konsisten dengan Milestone 1 | Ya |
| Perubahan rancangan dari Milestone 1 dijelaskan (Bab 2.2, 3.1, 4.2) | Ya |
| Diagram class dan alur terbaru disertakan | Ya |
| Ada bukti class/object dan relevansi prinsip SOLID | Ya |
| Ada source code awal yang dapat dijalankan/diperiksa | Ya |
| Ada tabel pengujian dengan hasil aktual dan bukti | Ya |
| Ada catatan refactoring, kendala, kontribusi, dan target finalisasi | Ya; kontribusi anggota belum diisi |

