# Materi PBO: instansiasi, enkapsulasi, agregasi/asosiasi, konsolidasi data, abstraksi, SRP.
from models.kamar import Kamar
from models.penghuni import Penghuni


# [CLASS, SRP] Mengelola koleksi dan aturan bisnis kost.
class PemilikKost:

    def __init__(self):
        # [ENKAPSULASI, AGREGASI] Koleksi private menyimpan referensi objek domain.
        self.__kamar = {}
        self.__penghuni = {}
        self.__penyewaan = []

    # [ENKAPSULASI] Tuple mencegah perubahan langsung struktur koleksi (objeknya tetap mutable).
    @property
    def kamar(self):
        return tuple(self.__kamar.values())

    @property
    def penghuni(self):
        return tuple(self.__penghuni.values())

    @property
    def penyewaan(self):
        return tuple(self.__penyewaan)

    def tambah_kamar(self, nomor, tipe, harga):
        # [INSTANSIASI] Membuat objek Kamar.
        kamar = Kamar(nomor, tipe, int(harga))
        if kamar.nomor_kamar in self.__kamar:
            raise ValueError('Nomor kamar sudah terdaftar.')
        self.__kamar[kamar.nomor_kamar] = kamar
        return kamar

    def daftar_penghuni(self, nama, telepon):
        nomor = max((int(i[1:]) for i in self.__penghuni if i.startswith('P') and i[1:].isdigit()), default=0) + 1
        identitas = f'P{nomor:03d}'
        # [INSTANSIASI] Membuat objek Penghuni.
        penghuni = Penghuni(identitas, nama, telepon)
        self.__penghuni[identitas] = penghuni
        return identitas

    def sewa_kamar(self, identitas, nomor, tanggal, jam=None):
        penghuni = self.__penghuni.get(identitas.strip().upper())
        kamar = self.__kamar.get(nomor.strip().upper())
        if penghuni is None or kamar is None:
            raise ValueError('Kamar atau penghuni tidak ditemukan.')
        # [INTERAKSI OBJEK] Meminta penghuni membuat transaksi.
        transaksi = penghuni.sewa_kamar(kamar, tanggal, jam)
        self.__penyewaan.append(transaksi)
        return transaksi

    # [ENKAPSULASI] Perubahan data lewat setter Penghuni yang memvalidasi isian.
    def ubah_penghuni(self, identitas, nama, telepon):
        penghuni = self.__penghuni.get(identitas.strip().upper())
        if penghuni is None:
            raise ValueError('Penghuni tidak ditemukan.')
        penghuni.nama = nama
        penghuni.no_telpon = telepon
        return penghuni

    # [INTERAKSI OBJEK] Transaksi memeriksa bentrok terhadap riwayat lain.
    def ubah_jadwal_sewa(self, id_penyewaan, tanggal_masuk, jam_masuk, tanggal_keluar):
        try:
            dicari = int(id_penyewaan)
        except (TypeError, ValueError):
            raise ValueError('Penyewaan tidak ditemukan.') from None
        transaksi = next((s for s in self.__penyewaan if s.id_penyewaan == dicari), None)
        if transaksi is None:
            raise ValueError('Penyewaan tidak ditemukan.')
        transaksi.ubah_jadwal(tanggal_masuk, jam_masuk, tanggal_keluar, self.__penyewaan)
        return transaksi

    def akhiri_sewa(self, nomor, tanggal):
        for transaksi in self.__penyewaan:
            if transaksi.aktif and transaksi.kamar.nomor_kamar == nomor.strip().upper():
                transaksi.penghuni.keluar_kamar(tanggal)
                return transaksi
        raise ValueError('Kamar tidak memiliki penyewaan aktif.')

    # [CLASS METHOD, ABSTRAKSI] Merekonstruksi objek dari baris data SQL.
    @classmethod
    def dari_database(cls, kamar, penghuni, penyewaan):
        # [INSTANSIASI] Membuat instance class melalui cls.
        data = cls()
        for k in kamar:
            data.tambah_kamar(k['nomor_kamar'], k['tipe'], k['harga_sewa'])
        for p in penghuni:
            orang = Penghuni(p['id_penghuni'], p['nama'], p['no_telpon'])
            data.__penghuni[orang.id_penghuni] = orang
        # Sewa selesai dimuat sebelum sewa aktif agar status akhir konsisten.
        # Urutan riwayat dikembalikan sesuai id transaksi setelah rekonstruksi.
        riwayat = {}
        for s in sorted(penyewaan, key=lambda x: (x['tanggal_keluar'] is None, x['id_penyewaan'])):
            transaksi = data.sewa_kamar(s['id_penghuni'], s['nomor_kamar'], s['tanggal_masuk'], s.get('jam_masuk'))
            transaksi._tetapkan_id(s['id_penyewaan'])
            if s['tanggal_keluar'] is not None:
                data.akhiri_sewa(s['nomor_kamar'], s['tanggal_keluar'])
            riwayat[s['id_penyewaan']] = transaksi
        data.__penyewaan = [riwayat[i] for i in sorted(riwayat)]
        return data

    # [KONSOLIDASI DATA] Menggabungkan informasi kamar, penghuni, dan transaksi.
    def ringkasan(self):
        return {
            'Total kamar': len(self.kamar),
            'Kamar tersedia': sum(k.tersedia() for k in self.kamar),
            'Kamar terisi': sum(not k.tersedia() for k in self.kamar),
            'Penghuni terdaftar': len(self.penghuni),
            'Sewa aktif': sum(s.aktif for s in self.penyewaan),
        }
