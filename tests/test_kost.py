# Materi PBO: inheritance, overriding, instansiasi, polimorfisme, dependency injection.
# Test double ini bukan bukti penuh LSP untuk commit/rollback MySQL.
import unittest
from contextlib import contextmanager
from datetime import date
from models.pemilik_kost import PemilikKost
from layanan.aplikasi import AplikasiKost
from layanan.laporan import LaporanDetail, LaporanRingkas
from layanan.repository import RepositoryKost, SesiMySQL, SesiKost


# [INHERITANCE] Implementasi sesi pengganti untuk pengujian.
class SesiUji(SesiKost):
    """Double untuk menguji service tanpa mengaku menjalankan MySQL."""
    def __init__(self, repo):
        self.repo = repo

    def baca(self):
        return self.repo.baca()

    def tambah_kamar(self, k):
        self.repo.kamar.append(dict(nomor_kamar=k.nomor_kamar, tipe=k.tipe, harga_sewa=k.harga_sewa))

    def tambah_penghuni(self, p):
        self.repo.penghuni.append(dict(id_penghuni=p.id_penghuni, nama=p.nama, no_telpon=p.no_telpon))

    def mulai_sewa(self, s):
        self.repo.sewa.append(dict(id_penyewaan=len(self.repo.sewa)+1, id_penghuni=s.penghuni.id_penghuni, nomor_kamar=s.kamar.nomor_kamar, tanggal_masuk=s.tanggal_masuk, tanggal_keluar=None))

    def akhiri_sewa(self, s):
        next(x for x in self.repo.sewa if x['nomor_kamar']==s.kamar.nomor_kamar and x['tanggal_keluar'] is None)['tanggal_keluar'] = s.tanggal_keluar


# [INHERITANCE, OVERRIDING] Repository uji berbasis memori.
class RepoUji(RepositoryKost):
    def __init__(self):
        self.kamar, self.penghuni, self.sewa = [], [], []

    def baca(self):
        return PemilikKost.dari_database(self.kamar, self.penghuni, self.sewa)

    @contextmanager
    def transaksi(self):
        yield SesiUji(self)


# [INHERITANCE] Class uji mewarisi unittest.TestCase.
class TestKost(unittest.TestCase):
    def setUp(self):
        # [INSTANSIASI, DEPENDENCY INJECTION] Menguji service tanpa server database.
        self.repo = RepoUji()
        self.app = AplikasiKost(self.repo)
        self.app.tambah_kamar('a01', 'AC', '800000')
        self.app.tambah_kamar('a02', 'Non AC', '500000')
        self.app.daftar_penghuni('Budi', '081234567890')
        self.app.daftar_penghuni('Sari', '081234567891')

    def test_kamar(self):
        self.assertEqual(self.app.baca().kamar[0].nomor_kamar, 'A01')
        with self.assertRaises(ValueError): self.app.tambah_kamar('a01', 'AC', 1)
        with self.assertRaises(ValueError): self.app.tambah_kamar('a03', 'AC', -1)

    def test_penghuni(self):
        self.assertEqual([p.id_penghuni for p in self.app.baca().penghuni], ['P001', 'P002'])
        with self.assertRaises(ValueError): self.app.daftar_penghuni('Tono', 'abc')

    def test_mulai(self):
        self.app.sewa_kamar('P001', 'A01', '2026-11-24')
        data = self.app.baca()
        self.assertFalse(data.kamar[0].tersedia())
        self.assertTrue(data.penyewaan[0].aktif)
        self.assertIs(data.penghuni[0].penyewaan_aktif, data.penyewaan[0])

    def test_ganda(self):
        self.app.sewa_kamar('P001', 'A01', '2026-11-24')
        with self.assertRaises(ValueError): self.app.sewa_kamar('P002', 'A01', '2026-11-24')
        with self.assertRaises(ValueError): self.app.sewa_kamar('P001', 'A02', '2026-11-24')
        self.assertEqual(len(self.app.baca().penyewaan), 1)

    def test_akhiri(self):
        self.app.sewa_kamar('P001', 'A01', '2026-11-24')
        with self.assertRaises(ValueError): self.app.akhiri_sewa('A01', '2026-11-23')
        self.app.akhiri_sewa('A01', '2026-11-25')
        self.assertTrue(self.app.baca().kamar[0].tersedia())
        self.assertEqual(self.app.baca().penyewaan[0].tanggal_keluar, date(2026,11,25))
        self.app.sewa_kamar('P002', 'A01', '2026-11-26')
        self.assertEqual(self.app.baca().ringkasan()['Sewa aktif'], 1)

    def test_laporan(self):
        self.app.sewa_kamar('P001', 'A01', '2026-11-24')
        # [POLIMORFISME, UJI KONTRAK LSP] Dua jenis laporan menghasilkan string.
        for laporan in (LaporanDetail(), LaporanRingkas()):
            self.assertIsInstance(laporan.buat(self.app.baca().penyewaan), str)

    def test_sql_parameter(self):
        class Cursor:
            def execute(self, sql, params): self.sql, self.params = sql, params
        c = Cursor()
        SesiMySQL(c).tambah_kamar(self.app.baca().kamar[0])
        self.assertIn('%s', c.sql)
        self.assertEqual(c.params, ('A01', 'AC', 800000))


if __name__ == '__main__': unittest.main()
