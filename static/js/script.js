// Materi: event-driven JavaScript dan validasi antarmuka.
// Tidak ada class OOP buatan sendiri; validasi utama tetap pada backend.
const formAkhir = document.querySelector('#form-akhir');
if (formAkhir) {
  const kamar = formAkhir.elements.nomor;
  const tanggal = formAkhir.elements.tanggal;
  // [EVENT] Membatasi tanggal keluar berdasarkan tanggal masuk di UI.
  kamar.addEventListener('change', () => {
    tanggal.min = kamar.selectedOptions[0]?.dataset.masuk || '';
  });
  formAkhir.addEventListener('submit', (event) => {
    if (!confirm('Yakin ingin mengakhiri penyewaan ini?')) event.preventDefault();
  });
}

// Pesan validasi browser dalam bahasa Indonesia.
document.querySelectorAll('input, select').forEach((el) => {
  el.addEventListener('invalid', () => {
    const v = el.validity;
    if (v.valueMissing) el.setCustomValidity('Kolom ini wajib diisi.');
    else if (v.rangeUnderflow) el.setCustomValidity('Nilai harus minimal ' + el.min + '.');
    else if (v.badInput || v.typeMismatch) el.setCustomValidity('Format isian tidak valid.');
    else if (v.stepMismatch) el.setCustomValidity('Masukkan bilangan bulat.');
  });
  el.addEventListener('input', () => el.setCustomValidity(''));
  el.addEventListener('change', () => el.setCustomValidity(''));
});

// Setelah submit gagal, gulir ke pesan error.
document.querySelector('[data-galat]')?.scrollIntoView({ block: 'center' });