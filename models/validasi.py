from datetime import date, datetime, time
import re

# VALIDASI. Menolak teks kosong atau bukan string
def teks_wajib(nilai: str, nama_field: str) -> str:
    if not isinstance(nilai, str) or not nilai.strip():
        raise ValueError(f"{nama_field} tidak boleh kosong.")
    return nilai.strip()


# VALIDASI. Memeriksa format telepon menggunakan regex
def nomor_telepon_valid(nomor: str) -> str:
    nomor = teks_wajib(nomor, "Nomor telepon")
    if not re.fullmatch(r"(?:\+62|62|0)8\d{8,11}", nomor):
        raise ValueError("Nomor telepon harus seperti 081234567890 atau +6281234567890.")
    return nomor


# VALIDASI. Menolak tipe boolean, selain integer, atau harga minus
def harga_valid(harga: int) -> int:
    if isinstance(harga, bool) or not isinstance(harga, int) or harga <= 0:
        raise ValueError("Harga sewa harus bilangan bulat lebih dari nol.")
    return harga


# VALIDASI. Memastikan tanggal valid dan formatnya konsisten
def tanggal_valid(nilai: str | date) -> date:
    if isinstance(nilai, datetime):
        raise ValueError("Tanggal tidak boleh mengandung jam.")
    if isinstance(nilai, date):
        return nilai
    if not isinstance(nilai, str):
        raise ValueError("Tanggal harus dalam format YYYY-MM-DD.")
    try:
        tanggal = date.fromisoformat(nilai.strip())
    except ValueError as error:
        raise ValueError("Tanggal tidak valid. Gunakan format YYYY-MM-DD.") from error
    # date.fromisoformat menerima beberapa format ISO lain, dan membatasi persis YYYY-MM-DD
    if tanggal.isoformat() != nilai.strip():
        raise ValueError("Tanggal harus dalam format YYYY-MM-DD.")
    return tanggal


# VALIDASI. Memastikan jam berformat HH:MM (detik dibuang)
def jam_valid(nilai: str | time) -> time:
    if isinstance(nilai, time):
        return nilai.replace(second=0, microsecond=0, tzinfo=None)
    if not isinstance(nilai, str) or not re.fullmatch(r"\d{2}:\d{2}(:\d{2})?", nilai.strip()):
        raise ValueError("Jam harus dalam format HH:MM, contoh 14:30.")
    try:
        return time.fromisoformat(nilai.strip()).replace(second=0)
    except ValueError as error:
        raise ValueError("Jam tidak valid. Gunakan 00:00 sampai 23:59.") from error


# Format tampilan nominal rupiah
def rupiah(nilai: int) -> str:
    return f"Rp{nilai:,}".replace(",", ".")
