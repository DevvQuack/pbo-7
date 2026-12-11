from layanan.repository import RepositoryKost

# SRP
class AplikasiKost:
    def __init__(self, repository: RepositoryKost):
        # ENKAPSULASI
        self.__repository = repository

    def baca(self):
        return self.__repository.baca()

    def tambah_kamar(self, nomor, tipe, harga):
        if len(nomor.strip()) > 30 or len(tipe.strip()) > 60:
            raise ValueError('Nomor atau tipe kamar terlalu panjang.')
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

    def sewa_kamar(self, identitas, nomor, tanggal):
        with self.__repository.transaksi() as sesi:
            transaksi = sesi.baca().sewa_kamar(identitas, nomor, tanggal)
            sesi.mulai_sewa(transaksi)

    def akhiri_sewa(self, nomor, tanggal):
        with self.__repository.transaksi() as sesi:
            transaksi = sesi.baca().akhiri_sewa(nomor, tanggal)
            sesi.akhiri_sewa(transaksi)
