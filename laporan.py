from abc import ABC, abstractmethod

# ABSTRAKSI
class LaporanPenyewaan(ABC):
    """Kontrak: menerima koleksi transaksi dan menghasilkan teks laporan."""

    # ABSTRACT METHOD. Subclass konkret wajib mengimplementasikan buat()
    @abstractmethod
    def buat(self, transaksi) -> str:
        pass


# INHERITANCE, SRP, OCP. Implementasi secara detail, format baru bisa menjadi subclass yang terpisah
class LaporanDetail(LaporanPenyewaan):
    # OVERRIDING, POLIMORFISME, LSP. Implementasi detail tetap memenuhi kontrak string
    def buat(self, transaksi) -> str:
        return '\n'.join(
            f'{s.penghuni.nama} | {s.kamar.nomor_kamar} | '
            f'{s.tanggal_masuk} | {s.tanggal_keluar or "Aktif"}'
            for s in transaksi
        ) or 'Belum ada transaksi.'


# INHERITANCE, SRP, OCP. Implementasi khusus laporan ringkas
class LaporanRingkas(LaporanPenyewaan):
    # OVERRIDING, POLIMORFISME, LSP. Inputnya sama, keluaran string dengan isi berbeda
    def buat(self, transaksi) -> str:
        data = tuple(transaksi)
        # KONSOLIDASI DATA. Menghitung transaksi aktif
        aktif = sum(s.aktif for s in data)
        return f'Total: {len(data)} | Aktif: {aktif} | Selesai: {len(data) - aktif}'
