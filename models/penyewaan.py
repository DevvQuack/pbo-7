from __future__ import annotations
from collections.abc import Iterable
from datetime import date, time
from .kamar import Kamar
from .penghuni import Penghuni
from .validasi import jam_valid, tanggal_valid

# SRP. Menangani siklus transaksi penyewaan
class Penyewaan:
    def __init__(
        self, penghuni: Penghuni, kamar: Kamar, tanggal_masuk: str | date,
        jam_masuk: str | time | None = None,
    ) -> None:
        if not isinstance(penghuni, Penghuni) or not isinstance(kamar, Kamar):
            raise TypeError("Penyewaan membutuhkan objek Penghuni dan Kamar.")
        # ENKAPSULASI. Menyimpan referensi objek
        self.__penghuni = penghuni
        self.__kamar = kamar
        self.__tanggal_masuk = tanggal_valid(tanggal_masuk)
        # Jam boleh kosong untuk data lama yang dibuat sebelum ada kolom jam.
        self.__jam_masuk = jam_valid(jam_masuk) if jam_masuk else None
        self.__tanggal_keluar: date | None = None
        self.__sudah_dimulai = False
        self.__id_penyewaan: int | None = None

    # ENKAPSULASI. ID berasal dari database; None jika belum disimpan
    @property
    def id_penyewaan(self) -> int | None:
        return self.__id_penyewaan

    def _tetapkan_id(self, id_penyewaan: int) -> None:
        if self.__id_penyewaan is not None:
            raise ValueError("ID penyewaan sudah ditetapkan.")
        self.__id_penyewaan = int(id_penyewaan)

    # ENKAPSULASI. Getter untuk referensi penghuni
    @property
    def penghuni(self) -> Penghuni:
        return self.__penghuni

    @property
    def kamar(self) -> Kamar:
        return self.__kamar

    @property
    def tanggal_masuk(self) -> date:
        return self.__tanggal_masuk

    @property
    def jam_masuk(self) -> time | None:
        return self.__jam_masuk

    @property
    def tanggal_keluar(self) -> date | None:
        return self.__tanggal_keluar

    # ABSTRAKSI. Menentukan status transaksi dari keadaan internal
    @property
    def aktif(self) -> bool:
        return self.__sudah_dimulai and self.__tanggal_keluar is None

    # ABSTRAKSI. Menyembunyikan detail validasi dan perubahan objek
    def proses_penyewaan(self) -> None:
        if self.__sudah_dimulai:
            raise ValueError("Transaksi sudah pernah diproses.")
        if not self.kamar.tersedia():
            raise ValueError(f"Kamar {self.kamar.nomor_kamar} tidak tersedia.")
        if self.penghuni.penyewaan_aktif is not None:
            raise ValueError(f"Penghuni {self.penghuni.id_penghuni} masih menyewa.")
        # INTERAKSI OBJEK. Transaksi memanggil perilaku objek Kamar dan Penghuni.
        self.kamar.tempati()
        self.penghuni._pasang_penyewaan(self)
        self.__sudah_dimulai = True

    # INTERAKSI OBJEK. Mengakhiri transaksi dan memulihkan relasi/status
    def proses_pengakhiran(self, tanggal_keluar: str | date) -> None:
        keluar = tanggal_valid(tanggal_keluar)
        if not self.aktif:
            raise ValueError("Penyewaan tidak aktif atau sudah diakhiri.")
        if keluar < self.tanggal_masuk:
            raise ValueError("Tanggal keluar tidak boleh lebih awal dari tanggal masuk.")
        if self.kamar.tersedia() or self.penghuni.penyewaan_aktif is not self:
            raise ValueError("Status kamar/penghuni tidak konsisten.")
        self.kamar.kosongkan()
        self.penghuni._lepas_penyewaan(self)
        self.__tanggal_keluar = keluar

    # ENKAPSULASI, VALIDASI. Mengoreksi jadwal tanpa mengubah status sewa.
    # Sewa aktif hanya boleh diubah tanggal/jam masuknya; tanggal keluar diisi lewat
    # proses_pengakhiran. Jadwal tidak boleh bertumpuk dengan sewa lain pada kamar
    # atau penghuni yang sama (tanggal keluar = tanggal masuk berikutnya diizinkan).
    def ubah_jadwal(
        self, tanggal_masuk: str | date, jam_masuk: str | time | None,
        tanggal_keluar: str | date | None, penyewaan_lain: Iterable[Penyewaan] = (),
    ) -> None:
        if not self.__sudah_dimulai:
            raise ValueError("Transaksi belum diproses.")
        masuk = tanggal_valid(tanggal_masuk)
        jam = jam_valid(jam_masuk) if jam_masuk else None
        if self.aktif:
            if tanggal_keluar:
                raise ValueError('Sewa masih aktif. Gunakan "Akhiri Sewa" untuk mengisi tanggal keluar.')
            keluar = None
        else:
            if not tanggal_keluar:
                raise ValueError("Tanggal keluar wajib diisi untuk sewa yang sudah selesai.")
            keluar = tanggal_valid(tanggal_keluar)
            if keluar < masuk:
                raise ValueError("Tanggal keluar tidak boleh lebih awal dari tanggal masuk.")
        for lain in penyewaan_lain:
            if lain is self or (lain.kamar is not self.kamar and lain.penghuni is not self.penghuni):
                continue
            if masuk < (lain.tanggal_keluar or date.max) and lain.tanggal_masuk < (keluar or date.max):
                raise ValueError(
                    f"Jadwal bentrok dengan sewa {lain.penghuni.nama} di kamar {lain.kamar.nomor_kamar} "
                    f"({lain.tanggal_masuk} s.d. {lain.tanggal_keluar or 'sekarang'}).")
        self.__tanggal_masuk, self.__jam_masuk, self.__tanggal_keluar = masuk, jam, keluar

    def __str__(self) -> str:
        akhir = self.tanggal_keluar.isoformat() if self.tanggal_keluar else "Aktif"
        return f"{self.penghuni.nama} / {self.kamar.nomor_kamar}: {self.tanggal_masuk} - {akhir}"
