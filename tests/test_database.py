import unittest
from main import buat_app
from test_kost import RepoUji
from layanan.repository import RepositoryKost, KesalahanPenyimpanan

class RepoRusak(RepositoryKost):
    def baca(self):
        raise KesalahanPenyimpanan('Simulasi koneksi gagal.')
    def transaksi(self):
        raise KesalahanPenyimpanan('Simulasi koneksi gagal.')

class TestWeb(unittest.TestCase):
    def setUp(self):
        self.repo = RepoUji()
        self.app = buat_app(self.repo)
        self.app.config['TESTING'] = True
        self.client = self.app.test_client()

    def post(self, url, **data):
        return self.client.post(url, data=data, follow_redirects=True)

    def isi(self):
        for nomor, tipe, harga in [('A01','AC','800000'),('A02','Non AC','500000')]:
            self.assertEqual(self.post('/kamar', nomor=nomor, tipe=tipe, harga=harga).status_code,200)
        for nama, telepon in [('Budi','081234567890'),('Sari','081234567891')]:
            self.assertEqual(self.post('/penghuni',nama=nama,telepon=telepon).status_code,200)

    def mulai(self):
        self.isi()
        return self.post('/sewa',identitas='P001',nomor='A01',tanggal='2026-11-24')

    def test_halaman_utama(self):
        r = self.client.get('/')
        self.assertEqual(r.status_code,200)
        self.assertIn('Dashboard Kost',r.get_data(as_text=True))

    def test_alur_sewa_dan_akhiri(self):
        r = self.mulai()
        self.assertEqual(r.status_code,200)
        self.assertIn('Penyewaan berhasil.',r.get_data(as_text=True))
        self.assertTrue(self.repo.baca().penyewaan[0].aktif)
        r = self.post('/akhiri',nomor='A01',tanggal='2026-11-25')
        self.assertEqual(r.status_code,200)
        self.assertIn('Penyewaan berhasil diakhiri.',r.get_data(as_text=True))
        self.assertTrue(self.repo.baca().kamar[0].tersedia())
        self.assertFalse(self.repo.baca().penyewaan[0].aktif)

    def test_sewa_ganda_ditolak(self):
        self.mulai()
        r = self.post('/sewa',identitas='P002',nomor='A01',tanggal='2026-11-24')
        self.assertEqual(r.status_code,400)
        self.assertIn('tidak tersedia',r.get_data(as_text=True))
        self.assertEqual(len(self.repo.sewa),1)

    def test_kamar_duplikat_ditolak(self):
        self.isi()
        r = self.post('/kamar',nomor='a01',tipe='AC',harga='1')
        self.assertEqual(r.status_code,400)
        self.assertIn('Nomor kamar sudah terdaftar.',r.get_data(as_text=True))
        self.assertEqual(len(self.repo.kamar),2)

    def test_ubah_kamar_route(self):
        self.isi()
        r = self.post('/kamar/ubah',nomor='A01',tipe='Non AC',harga='650000')
        self.assertEqual(r.status_code,200)
        self.assertIn('Data kamar berhasil diubah.',r.get_data(as_text=True))
        self.assertIn('Rp650.000',r.get_data(as_text=True))
        r = self.post('/kamar/ubah',nomor='A01',tipe='AC',harga='abc')
        self.assertEqual(r.status_code,400)
        self.assertEqual(self.repo.baca().kamar[0].harga_sewa,650000)
        self.assertEqual(self.repo.baca().kamar[0].tipe,'Non AC')
        self.assertIn('name="nomor" maxlength="30" required placeholder="A01" value=""',r.get_data(as_text=True))

    def test_hapus_kamar_route(self):
        self.mulai()
        r = self.post('/kamar/hapus',nomor='A01')
        self.assertEqual(r.status_code,400)
        r = self.post('/kamar/hapus',nomor='A02')
        self.assertEqual(r.status_code,200)
        self.assertIn('Kamar berhasil dihapus.',r.get_data(as_text=True))
        self.assertEqual([k.nomor_kamar for k in self.repo.baca().kamar],['A01'])

    def test_filter_query(self):
        self.mulai()
        r = self.client.get('/?status=terisi')
        self.assertEqual(r.status_code,200)
        self.assertIn('Menampilkan 1 dari 2 kamar.',r.get_data(as_text=True))
        r = self.client.get('/?q=zzz')
        self.assertIn('Tidak ada kamar yang cocok dengan filter.',r.get_data(as_text=True))

    def test_laporan_polimorfik(self):
        self.mulai()
        self.assertIn('Budi | A01 | 2026-11-24 | Aktif', self.client.get('/?laporan=detail').get_data(as_text=True))
        self.assertIn('Total: 1 | Aktif: 1 | Selesai: 0', self.client.get('/?laporan=ringkas').get_data(as_text=True))

    def test_database_gagal_503(self):
        app = buat_app(RepoRusak())
        app.config['TESTING'] = True
        app.logger.disabled = True
        try:
            self.assertEqual(app.test_client().get('/').status_code,503)
        finally:
            app.logger.disabled = False
