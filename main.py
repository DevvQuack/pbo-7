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

    @app.get('/')
    def index():
        jenis = request.args.get('laporan', 'detail')
        kost = layanan.baca()
        # [POLIMORFISME] Memanggil buat() pada jenis laporan terpilih.
        return render_template('index.html', kost=kost,
                               laporan=laporan.get(jenis, laporan['detail']).buat(kost.penyewaan),
                               jenis=jenis)

    @app.post('/kamar')
    def tambah_kamar():
        try:
            # [ABSTRAKSI, INTERAKSI OBJEK] Controller menyerahkan logika bisnis ke service.
            layanan.tambah_kamar(request.form['nomor'], request.form['tipe'], request.form['harga'])
            flash('Kamar berhasil ditambahkan.', 'sukses')
        except ValueError as error:
            flash(str(error), 'gagal')
        return redirect(url_for('index', _anchor='kamar'))

    @app.post('/penghuni')
    def daftar_penghuni():
        try:
            identitas = layanan.daftar_penghuni(request.form['nama'], request.form['telepon'])
            flash(f'Penghuni berhasil didaftarkan: {identitas}.', 'sukses')
        except ValueError as error:
            flash(str(error), 'gagal')
        return redirect(url_for('index', _anchor='penghuni'))

    @app.post('/sewa')
    def sewa():
        try:
            layanan.sewa_kamar(request.form['identitas'], request.form['nomor'], request.form['tanggal'])
            flash('Penyewaan berhasil.', 'sukses')
        except ValueError as error:
            flash(str(error), 'gagal')
        return redirect(url_for('index', _anchor='sewa'))

    @app.post('/akhiri')
    def akhiri():
        try:
            layanan.akhiri_sewa(request.form['nomor'], request.form['tanggal'])
            flash('Penyewaan berhasil diakhiri.', 'sukses')
        except ValueError as error:
            flash(str(error), 'gagal')
        return redirect(url_for('index', _anchor='sewa'))

    @app.errorhandler(KesalahanPenyimpanan)
    def database_gagal(error):
        app.logger.error('Database gagal: %s', error, exc_info=True)
        return 'Database tidak dapat diakses. Periksa server MySQL, schema.sql dan variabel DB.', 503

    return app


app = buat_app()

if __name__ == '__main__':
    # Server pengembangan lokal, bukan untuk produksi.
    app.run(debug=False)
