from models.kamar import Kamar
from models.penghuni import Penghuni
from models.validasi import harga_valid, teks_wajib


# [CLASS, SRP] Mengelola koleksi dan aturan bisnis kost.
class PemilikKost:
    """Mengelola koleksi objek dan aturan bisnis kost, tanpa identitas pemilik."""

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

    # [REFACTORING M3, DRY] Konversi harga dari input form dipakai bersama oleh tambah_kamar() dan ubah_kamar().
    @staticmethod
    def _harga_bulat(harga):
        try:
            return int(str(harga).strip())
        except ValueError:
            raise ValueError('Harga sewa harus berupa angka bulat, contoh: 750000.') from None

    def tambah_kamar(self, nomor, tipe, harga):
        # [INSTANSIASI] Membuat objek Kamar.
        Kamar(nomor, tipe, 1)  # periksa nomor dan tipe lebih dulu agar urutan pesan error sesuai form
        kamar = Kamar(nomor, tipe, self._harga_bulat(harga))
        if kamar.nomor_kamar in self.__kamar:
            raise ValueError('Nomor kamar sudah terdaftar.')
        self.__kamar[kamar.nomor_kamar] = kamar
        return kamar

    # [M3, ENKAPSULASI] Perubahan data kamar lewat setter bervalidasi; nilai diperiksa dulu agar tidak berubah setengah jalan.
    def ubah_kamar(self, nomor, tipe, harga):
        kamar = self.__kamar.get(str(nomor).strip().upper())
        if kamar is None:
            raise ValueError('Kamar tidak ditemukan.')
        tipe = teks_wajib(tipe, 'Tipe kamar')
        harga = harga_valid(self._harga_bulat(harga))
        kamar.tipe = tipe
        kamar.harga_sewa = harga
        return kamar

    # [M3] Kamar yang pernah muncul di riwayat penyewaan tidak boleh dihapus agar riwayat tetap utuh.
    def bisa_hapus_kamar(self, nomor):
        kunci = str(nomor).strip().upper()
        return kunci in self.__kamar and all(s.kamar.nomor_kamar != kunci for s in self.__penyewaan)

    def hapus_kamar(self, nomor):
        kunci = str(nomor).strip().upper()
        if kunci not in self.__kamar:
            raise ValueError('Kamar tidak ditemukan.')
        if not self.bisa_hapus_kamar(kunci):
            raise ValueError(f'Kamar {kunci} sudah pernah disewa sehingga tidak dapat dihapus.')
        return self.__kamar.pop(kunci)

    def daftar_penghuni(self, nama, telepon):
        nomor = max((int(i[1:]) for i in self.__penghuni if i.startswith('P') and i[1:].isdigit()), default=0) + 1
        identitas = f'P{nomor:03d}'
        # [INSTANSIASI] Membuat objek Penghuni.
        penghuni = Penghuni(identitas, nama, telepon)
        self.__penghuni[identitas] = penghuni
        return identitas

    def sewa_kamar(self, identitas, nomor, tanggal):
        penghuni = self.__penghuni.get(identitas.strip().upper())
        kamar = self.__kamar.get(nomor.strip().upper())
        if penghuni is None or kamar is None:
            raise ValueError('Kamar atau penghuni tidak ditemukan.')
        # [INTERAKSI OBJEK] Meminta penghuni membuat transaksi.
        transaksi = penghuni.sewa_kamar(kamar, tanggal)
        self.__penyewaan.append(transaksi)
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
        """Rekonstruksi objek dengan relasi dan validasi domain yang sama."""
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
            transaksi = data.sewa_kamar(s['id_penghuni'], s['nomor_kamar'], s['tanggal_masuk'])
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

