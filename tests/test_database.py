import unittest
from contextlib import contextmanager
from datetime import date
from models.pemilik_kost import PemilikKost
from models.data_kost import DataKost
from layanan.filter import FilterKamar, bangun_filter, terapkan
from layanan.aplikasi import AplikasiKost
from layanan.laporan import LaporanDetail, LaporanRingkas
from layanan.repository import RepositoryKost, SesiMySQL, SesiKost, KesalahanPenyimpanan

class SesiUji(SesiKost):
    """Double untuk menguji service tanpa mengaku menjalankan MySQL."""
    def __init__(self, repo):
        self.repo = repo

    def baca(self):
        return self.repo.baca()

    def tambah_kamar(self, k):
        self.repo.kamar.append(dict(nomor_kamar=k.nomor_kamar, tipe=k.tipe, harga_sewa=k.harga_sewa))

    def ubah_kamar(self, k):
        next(x for x in self.repo.kamar if x['nomor_kamar'] == k.nomor_kamar).update(
            tipe=k.tipe, harga_sewa=k.harga_sewa)

    def hapus_kamar(self, nomor):
        self.repo.kamar[:] = [k for k in self.repo.kamar if k['nomor_kamar'] != nomor]

    def tambah_penghuni(self, p):
        self.repo.penghuni.append(dict(id_penghuni=p.id_penghuni, nama=p.nama, no_telpon=p.no_telpon))

    def mulai_sewa(self, s):
        self.repo.sewa.append(dict(id_penyewaan=len(self.repo.sewa)+1, id_penghuni=s.penghuni.id_penghuni, nomor_kamar=s.kamar.nomor_kamar, tanggal_masuk=s.tanggal_masuk, tanggal_keluar=None))

    def akhiri_sewa(self, s):
        next(x for x in self.repo.sewa if x['nomor_kamar']==s.kamar.nomor_kamar and x['tanggal_keluar'] is None)['tanggal_keluar'] = s.tanggal_keluar

class RepoUji(RepositoryKost):
    def __init__(self):
        self.kamar, self.penghuni, self.sewa = [], [], []

    def baca(self):
        return DataKost.dari_database(self.kamar, self.penghuni, self.sewa)

    @contextmanager
    def transaksi(self):
        yield SesiUji(self)

class TestKost(unittest.TestCase):
    def setUp(self):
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
        for laporan in (LaporanDetail(), LaporanRingkas()):
            self.assertIsInstance(laporan.buat(self.app.baca().penyewaan), str)

    def test_sql_parameter(self):
        class Cursor:
            def execute(self, sql, params): self.sql, self.params = sql, params
        c = Cursor()
        SesiMySQL(c).tambah_kamar(self.app.baca().kamar[0])
        self.assertIn('%s', c.sql)
        self.assertEqual(c.params, ('A01', 'AC', 800000))

    def test_ubah_kamar(self):
        self.app.ubah_kamar('a01', 'Non AC', '650000')
        k = self.app.baca().kamar[0]
        self.assertEqual((k.tipe, k.harga_sewa), ('Non AC', 650000))
        for nomor, tipe, harga in [('a01','AC','-5'), ('a01','','5'), ('z99','AC','5'),
                                    ('a01','AC',True), ('a01','AC',5.5)]:
            with self.assertRaises(ValueError):
                self.app.ubah_kamar(nomor, tipe, harga)
        data = self.app.baca()
        with self.assertRaises(ValueError):
            data.ubah_kamar('a01','AC','abc')
        self.assertEqual((data.kamar[0].tipe, data.kamar[0].harga_sewa), ('Non AC', 650000))
        self.assertEqual((self.app.baca().kamar[0].tipe, self.app.baca().kamar[0].harga_sewa), ('Non AC', 650000))
        self.app.ubah_kamar('a01','Non AC','650000')  # no-op tidak gagal

    def test_hapus_kamar(self):
        self.app.hapus_kamar('A02')
        self.assertEqual([k.nomor_kamar for k in self.app.baca().kamar], ['A01'])
        with self.assertRaises(ValueError): self.app.hapus_kamar('A02')

    def test_hapus_ditolak_pernah_disewa(self):
        self.app.sewa_kamar('P001','A01','2026-11-24')
        self.assertFalse(self.app.baca().bisa_hapus_kamar('A01'))
        with self.assertRaises(ValueError): self.app.hapus_kamar('A01')
        self.app.akhiri_sewa('A01','2026-11-25')
        with self.assertRaises(ValueError): self.app.hapus_kamar('A01')
        self.assertEqual(len(self.app.baca().kamar), 2)
        self.assertEqual(len(self.app.baca().penyewaan), 1)

    def test_filter_kamar(self):
        self.app.sewa_kamar('P001','A01','2026-11-24')
        kamar = self.app.baca().kamar
        for status, tipe, kata, hasil in [('terisi','','',['A01']), ('','non ac','',['A02']),
            ('','','a0',['A01','A02']), ('tersedia','AC','',[]), ('asal','','',['A01','A02'])]:
            with self.subTest(status=status, tipe=tipe, kata=kata):
                self.assertEqual([k.nomor_kamar for k in terapkan(kamar, bangun_filter(status,tipe,kata))], hasil)

    def test_filter_ocp(self):
        class FilterHargaMaks(FilterKamar):
            def lolos(self, kamar): return kamar.harga_sewa <= 500000
        self.assertEqual([k.nomor_kamar for k in terapkan(self.app.baca().kamar,[FilterHargaMaks()])], ['A02'])
        with self.assertRaises(TypeError): FilterKamar()

    def test_sql_ubah_hapus(self):
        class Cursor:
            rowcount = 1
            def execute(self, sql, params): self.sql, self.params = sql, params
        c = Cursor()
        sesi = SesiMySQL(c)
        k = self.app.baca().kamar[0]
        sesi.ubah_kamar(k)
        self.assertEqual(c.params, ('AC',800000,'A01'))
        self.assertIn('UPDATE kamar', c.sql)
        self.assertEqual(c.sql.count('%s'), 3)
        sesi.hapus_kamar('A01')
        self.assertEqual(c.params, ('A01',))
        self.assertIn('DELETE FROM kamar WHERE nomor_kamar = %s',c.sql)
        c.rowcount = 0
        with self.assertRaises(KesalahanPenyimpanan): sesi.hapus_kamar('A01')
        with self.assertRaises(KesalahanPenyimpanan): sesi.ubah_kamar(k)

    def test_pemilik_kost(self):
        p = PemilikKost(' pk01 ', ' Bu Rina ', '081234567890')
        self.assertEqual((p.id_pemilik,p.nama),('PK01','Bu Rina'))
        p.nama = 'Rina Baru'
        p.no_telpon = '+6281234567890'
        self.assertEqual((p.nama,p.no_telpon),('Rina Baru','+6281234567890'))
        with self.assertRaises(AttributeError): p.id_pemilik = 'PK02'
        self.assertIn('PK01',p.informasi())

    def test_pemilik_kost_validasi(self):
        with self.assertRaises(ValueError): PemilikKost('', 'Rina','081234567890')
        with self.assertRaises(ValueError): PemilikKost('PK01','', '081234567890')
        with self.assertRaises(ValueError): PemilikKost('PK01','Rina','12345')
        p = PemilikKost('PK01','Rina','081234567890')
        with self.assertRaises(ValueError): p.nama = ''
        with self.assertRaises(ValueError): p.no_telpon = '12345'
        self.assertEqual((p.nama,p.no_telpon),('Rina','081234567890'))
