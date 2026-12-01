# Materi PBO: instansiasi, enkapsulasi konfigurasi, dependency injection.
# Mock memeriksa integrasi tanpa server atau paket MySQL sungguhan.
import os
import sys
import unittest
from types import ModuleType
from unittest.mock import Mock, patch

from database.koneksi import Database
from layanan.repository import RepositoryMySQL


class TestDatabase(unittest.TestCase):
    def test_konfigurasi_dan_koneksi(self):
        mysql = ModuleType('mysql')
        connector = ModuleType('mysql.connector')
        connector.connect = Mock()
        mysql.connector = connector
        env = {
            'DB_HOST': 'localhost', 'DB_PORT': '3307',
            'DB_USER': 'uji', 'DB_PASSWORD': 'contoh_uji',
            'DB_NAME': 'db_kost_uji',
        }
        with patch.dict(os.environ, env, clear=True):
            database = Database()  # [INSTANSIASI]
        with patch.dict(sys.modules, {'mysql': mysql, 'mysql.connector': connector}):
            self.assertIs(database.koneksi(), connector.connect.return_value)
            connector.connect.assert_called_once_with(
                host='localhost', port=3307, user='uji',
                password='contoh_uji', database='db_kost_uji',
                connection_timeout=5, autocommit=False,
            )

    def test_repository_memakai_database(self):
        # Uji bahwa factory default terhubung ke method class Database.
        with patch.object(Database, 'koneksi', autospec=True) as koneksi:
            repo = RepositoryMySQL()
            self.assertIs(repo._koneksi(), koneksi.return_value)
            self.assertIsInstance(koneksi.call_args.args[0], Database)

    def test_injeksi_koneksi(self):
        # [DEPENDENCY INJECTION] Factory pengganti masih dapat digunakan.
        factory = Mock()
        repo = RepositoryMySQL(koneksi=factory)
        self.assertIs(repo._koneksi(), factory.return_value)
        factory.assert_called_once_with()
