# Materi PBO: instansiasi, penggunaan objek, polimorfisme, SRP (controller), dependency injection.
# Routing tetap fungsi biasa; logika bisnis didelegasikan ke AplikasiKost.
from secrets import token_hex
import os
from flask import Flask, render_template, request, redirect, url_for, flash
from layanan.aplikasi import AplikasiKost
from layanan.repository import RepositoryMySQL, KesalahanPenyimpanan
from layanan.laporan import LaporanDetail, LaporanRingkas


# [FACTORY FUNCTION] Membuat aplikasi Flask; repository bisa diinjeksi untuk pengujian.
def buat_app(repository=None):
    # [INSTANSIASI] Objek aplikasi dari class Flask.
    app = Flask(__name__)
    app.secret_key = os.getenv("FLASK_SECRET_KEY") or token_hex(32)
    # [INSTANSIASI, DEPENDENCY INJECTION] Memasukkan repository ke service.
    layanan = AplikasiKost(repository if repository is not None else RepositoryMySQL())
    # [INSTANSIASI] Membuat dua objek laporan konkret.
    laporan = {'detail': LaporanDetail(), 'ringkas': LaporanRingkas()}

    # Menampilkan halaman; galat dan nilai dipakai template untuk membuka ulang
    # modal form yang gagal beserta isian sebelumnya.
    def tampilkan(galat=None, nilai=None, status=200):
        jenis = request.args.get('laporan', 'detail')
        kost = layanan.baca()
        # [POLIMORFISME] Memanggil buat() pada jenis laporan terpilih.
        return render_template('index.html', kost=kost,
                               laporan=laporan.get(jenis, laporan['detail']).buat(kost.penyewaan),
                               jenis=jenis, galat=galat or {}, nilai=nilai or {}), status

    # Sukses: flash 'sukses:<bagian>' lalu redirect (toast). Gagal: tampilkan
    # ulang halaman dengan pesan di modal <bagian> tanpa redirect.
    def proses(bagian, anchor, aksi):
        try:
            # [ABSTRAKSI, INTERAKSI OBJEK] Controller menyerahkan logika bisnis ke service.
            flash(aksi(), f'sukses:{bagian}')
        except ValueError as error:
            return tampilkan({bagian: str(error)}, request.form, 400)
        return redirect(url_for('index', _anchor=anchor))

    @app.get('/')
    def index():
        return tampilkan()

    @app.post('/kamar')
    def tambah_kamar():
        def aksi():
            layanan.tambah_kamar(request.form['nomor'], request.form['tipe'], request.form['harga'])
            return 'Kamar berhasil ditambahkan.'
        return proses('kamar', 'kamar', aksi)

    @app.post('/penghuni')
    def daftar_penghuni():
        def aksi():
            identitas = layanan.daftar_penghuni(request.form['nama'], request.form['telepon'])
            return f'Penghuni berhasil didaftarkan: {identitas}.'
        return proses('penghuni', 'penghuni', aksi)

    @app.post('/penghuni/edit')
    def ubah_penghuni():
        def aksi():
            layanan.ubah_penghuni(request.form['identitas'], request.form['nama'], request.form['telepon'])
            return 'Data penghuni berhasil diperbarui.'
        return proses('edit-penghuni', 'penghuni', aksi)

    @app.post('/sewa')
    def sewa():
        def aksi():
            layanan.sewa_kamar(request.form['identitas'], request.form['nomor'], request.form['tanggal'],
                               request.form.get('jam', ''))
            return 'Penyewaan berhasil.'
        return proses('sewa', 'sewa', aksi)

    @app.post('/sewa/edit')
    def ubah_sewa():
        def aksi():
            layanan.ubah_jadwal_sewa(request.form['id'], request.form['tanggal_masuk'],
                                     request.form.get('jam_masuk', ''), request.form.get('tanggal_keluar', ''))
            return 'Jadwal penyewaan berhasil diperbarui.'
        return proses('edit-sewa', 'sewa', aksi)

    @app.post('/akhiri')
    def akhiri():
        def aksi():
            layanan.akhiri_sewa(request.form['nomor'], request.form['tanggal'])
            return 'Penyewaan berhasil diakhiri.'
        return proses('akhiri', 'sewa', aksi)

    @app.errorhandler(KesalahanPenyimpanan)
    def database_gagal(error):
        app.logger.error('Database gagal: %s', error, exc_info=True)
        return 'Database tidak dapat diakses. Periksa server MySQL, schema.sql dan variabel DB.', 503

    return app


app = buat_app()

if __name__ == '__main__':
    # Server pengembangan lokal, bukan untuk produksi.
    app.run(debug=False)
