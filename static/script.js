const formAkhir = document.querySelector('#form-akhir');

if (formAkhir) {
  const { nomor: kamar, tanggal } = formAkhir.elements;

  // [EVENT] Membatasi tanggal keluar berdasarkan tanggal masuk di UI.
  kamar.addEventListener('change', () => {
    const masuk = kamar.selectedOptions[0]?.dataset.masuk ?? '';
    tanggal.min = masuk;
    if (masuk && tanggal.value && tanggal.value < masuk) tanggal.value = '';
  });

  formAkhir.addEventListener('submit', (event) => {
    if (!confirm('Yakin ingin mengakhiri penyewaan ini?')) event.preventDefault();
  });
}