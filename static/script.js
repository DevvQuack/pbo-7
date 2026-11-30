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