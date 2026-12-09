from layanan.repository import RepositoryKost

# [CLASS, SRP] Koordinasi use case, tidak menulis SQL atau HTML.
class AplikasiKost:
    # [DIP, DEPENDENCY INJECTION] Menerima kontrak repository dari luar.
    def __init__(self, repository: RepositoryKost):
        # [ENKAPSULASI] Dependensi disimpan sebagai atribut private.
        self.__repository = repository

    # [ABSTRAKSI] Service menggunakan API repository tanpa mengetahui SQL.
    def baca(self):
        return self.__repository.baca()

    def tambah_kamar(self, nomor, tipe, harga):
        if len(nomor.strip()) > 30 or len(tipe.strip()) > 60:
            raise ValueError('Nomor atau tipe kamar terlalu panjang.')
        # [INTERAKSI OBJEK] Service memakai kontrak sesi; commit/rollback ditangani repository.
        with self.__repository.transaksi() as sesi:
            kamar = sesi.baca().tambah_kamar(nomor, tipe, harga)
            sesi.tambah_kamar(kamar)

    def daftar_penghuni(self, nama, telepon):
        if len(nama.strip()) > 120:
            raise ValueError('Nama terlalu panjang.')
        with self.__repository.transaksi() as sesi:
            data = sesi.baca()
            identitas = data.daftar_penghuni(nama, telepon)
            penghuni = next(p for p in data.penghuni if p.id_penghuni == identitas)
            sesi.tambah_penghuni(penghuni)
            return identitas

    def sewa_kamar(self, identitas, nomor, tanggal, jam):
        # Sewa baru wajib mencatat jam; data lama boleh tanpa jam.
        if not jam.strip():
            raise ValueError('Jam masuk wajib diisi.')
        with self.__repository.transaksi() as sesi:
            transaksi = sesi.baca().sewa_kamar(identitas, nomor, tanggal, jam)
            sesi.mulai_sewa(transaksi)

    def ubah_penghuni(self, identitas, nama, telepon):
        if len(nama.strip()) > 120:
            raise ValueError('Nama terlalu panjang.')
        with self.__repository.transaksi() as sesi:
            penghuni = sesi.baca().ubah_penghuni(identitas, nama, telepon)
            sesi.ubah_penghuni(penghuni)

    def ubah_jadwal_sewa(self, id_penyewaan, tanggal_masuk, jam_masuk, tanggal_keluar):
        with self.__repository.transaksi() as sesi:
            transaksi = sesi.baca().ubah_jadwal_sewa(id_penyewaan, tanggal_masuk, jam_masuk, tanggal_keluar)
            sesi.ubah_penyewaan(transaksi)

    def akhiri_sewa(self, nomor, tanggal):
        with self.__repository.transaksi() as sesi:
            transaksi = sesi.baca().akhiri_sewa(nomor, tanggal)
            sesi.akhiri_sewa(transaksi)
