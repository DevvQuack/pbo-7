from abc import ABC, abstractmethod
from contextlib import contextmanager
from models.pemilik_kost import PemilikKost
from database.koneksi import Database


# INHERITANCE
class KesalahanPenyimpanan(RuntimeError):
    pass


# ABSTRACT CLASS, ABSTRAKSI, dan DIP
class RepositoryKost(ABC):

    # ABSTRACT METHOD
    @abstractmethod
    def baca(self):

    @abstractmethod
    def transaksi(self):


# ABSTRACT CLASS dan ISP
class SesiKost(ABC):
    @abstractmethod
    def baca(self): ...

    @abstractmethod
    def tambah_kamar(self, kamar): ...

    @abstractmethod
    def tambah_penghuni(self, penghuni): ...

    @abstractmethod
    def mulai_sewa(self, transaksi): ...

    @abstractmethod
    def akhiri_sewa(self, transaksi): ...


# INHERITANCE dan SRP
class SesiMySQL(SesiKost):
    def __init__(self, cursor):
        # ENKAPSULASI
        self._cursor = cursor

    # OVERRIDING dan ABSTRAKSI
    def baca(self):
        c = self._cursor
        c.execute('SELECT nomor_kamar, tipe, harga_sewa FROM kamar ORDER BY nomor_kamar')
        kamar = c.fetchall()
        c.execute('SELECT id_penghuni, nama, no_telpon FROM penghuni ORDER BY id_penghuni')
        penghuni = c.fetchall()
        c.execute('SELECT id_penyewaan, id_penghuni, nomor_kamar, tanggal_masuk, tanggal_keluar FROM penyewaan ORDER BY id_penyewaan')
        return PemilikKost.dari_database(kamar, penghuni, c.fetchall())

    # OVERRIDING
    def tambah_kamar(self, kamar):
        self._cursor.execute(
            'INSERT INTO kamar (nomor_kamar, tipe, harga_sewa) VALUES (%s, %s, %s)',
            (kamar.nomor_kamar, kamar.tipe, kamar.harga_sewa))

    def tambah_penghuni(self, penghuni):
        self._cursor.execute(
            'INSERT INTO penghuni (id_penghuni, nama, no_telpon) VALUES (%s, %s, %s)',
            (penghuni.id_penghuni, penghuni.nama, penghuni.no_telpon))

    def mulai_sewa(self, transaksi):
        self._cursor.execute(
            'INSERT INTO penyewaan (id_penghuni, nomor_kamar, tanggal_masuk) VALUES (%s, %s, %s)',
            (transaksi.penghuni.id_penghuni, transaksi.kamar.nomor_kamar, transaksi.tanggal_masuk))

    def akhiri_sewa(self, transaksi):
        self._cursor.execute(
            'UPDATE penyewaan SET tanggal_keluar = %s WHERE nomor_kamar = %s AND tanggal_keluar IS NULL',
            (transaksi.tanggal_keluar, transaksi.kamar.nomor_kamar))
        if self._cursor.rowcount != 1:
            raise KesalahanPenyimpanan('Transaksi aktif tidak ditemukan atau sudah berubah.')


# INHERITANCE, SRP, dan OCP
class RepositoryMySQL(RepositoryKost):
    # DEPENDENCY INJECTION
    def __init__(self, koneksi=None):
        # INSTANSIASI dan ABSTRAKSI
        self._koneksi = koneksi if koneksi is not None else Database().koneksi

    @contextmanager
    def _sesi(self, tulis=False):
        from mysql.connector import Error, IntegrityError
        db = cursor = None
        try:
            db = self._koneksi()
            cursor = db.cursor(dictionary=True)
            if tulis:
                cursor.execute("SELECT GET_LOCK(CONCAT(DATABASE(), ':kost_write'), 10) AS terkunci")
                if cursor.fetchone()['terkunci'] != 1:
                    raise KesalahanPenyimpanan('Database sedang sibuk. Coba lagi.')
            db.rollback()
            db.start_transaction(isolation_level='REPEATABLE READ', consistent_snapshot=True)
            yield SesiMySQL(cursor)
            db.commit()
        except IntegrityError as error:
            if db is not None:
                db.rollback()
            raise ValueError('Data bertentangan dengan aturan database (duplikat atau relasi tidak valid).') from error
        except Error as error:
            if db is not None:
                db.rollback()
            raise KesalahanPenyimpanan('Operasi MySQL gagal. Periksa koneksi dan konfigurasi database.') from error
        except Exception:
            if db is not None:
                db.rollback()
            raise
        finally:
            if cursor is not None:
                cursor.close()
            if db is not None:
                db.close()

    # OVERRIDING
    def baca(self):
        with self._sesi() as sesi:
            return sesi.baca()

    def transaksi(self):
        return self._sesi(tulis=True)
