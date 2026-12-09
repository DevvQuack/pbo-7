// Interaksi dashboard: navigasi halaman, sidebar, modal, validasi, toast, cari/filter.
// Validasi bisnis utama tetap di backend; di sini hanya bantuan antarmuka.
(() => {
  'use strict';

  const $ = (sel, root = document) => root.querySelector(sel);
  const $$ = (sel, root = document) => [...root.querySelectorAll(sel)];

  const app = $('#app');
  const layarKecil = window.matchMedia('(max-width: 900px)');

  /* ===================== Navigasi halaman ===================== */
  // Redirect Flask memakai anchor #kamar, #penghuni, #sewa, #akhiri, #laporan.
  const PETA_HASH = { dashboard: 'dashboard', kamar: 'kamar', penghuni: 'penghuni', sewa: 'sewa', akhiri: 'sewa', laporan: 'laporan' };

  function tampilkanHalaman(nama) {
    const halaman = $(`.halaman[data-halaman="${nama}"]`) || $('.halaman[data-halaman="dashboard"]');
    nama = halaman.dataset.halaman;
    $$('.halaman').forEach((h) => { h.hidden = h !== halaman; });
    $$('[data-nav]').forEach((a) => {
      const aktif = a.dataset.nav === nama;
      a.classList.toggle('aktif', aktif);
      if (aktif) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current');
    });
    $('#judul-halaman').textContent = halaman.dataset.judul;
    $('#sub-halaman').textContent = halaman.dataset.sub;
    document.title = `${halaman.dataset.judul} – KostKu`;
  }

  function halamanDariHash() {
    const kunci = location.hash.replace('#', '');
    if (PETA_HASH[kunci]) return PETA_HASH[kunci];
    return new URLSearchParams(location.search).has('laporan') ? 'laporan' : 'dashboard';
  }

  window.addEventListener('hashchange', () => {
    tampilkanHalaman(halamanDariHash());
    tutupMenuMobile();
    window.scrollTo({ top: 0 });
  });

  /* ===================== Sidebar ===================== */
  const overlay = $('#overlay');
  const btnMenu = $('#btn-menu');
  const btnCiut = $('#btn-ciut');

  function tutupMenuMobile() {
    app.classList.remove('menu-buka');
    overlay.hidden = true;
    btnMenu.setAttribute('aria-expanded', 'false');
  }

  btnMenu.addEventListener('click', () => {
    const buka = app.classList.toggle('menu-buka');
    overlay.hidden = !buka;
    btnMenu.setAttribute('aria-expanded', String(buka));
  });
  overlay.addEventListener('click', tutupMenuMobile);
  layarKecil.addEventListener('change', tutupMenuMobile);

  function aturCiut(ciut) {
    app.classList.toggle('ciut', ciut);
    btnCiut.setAttribute('aria-label', ciut ? 'Perluas sidebar' : 'Ciutkan sidebar');
    try { localStorage.setItem('sidebarCiut', ciut ? '1' : '0'); } catch (_) { /* abaikan */ }
  }
  btnCiut.addEventListener('click', () => aturCiut(!app.classList.contains('ciut')));
  try { if (localStorage.getItem('sidebarCiut') === '1') aturCiut(true); } catch (_) { /* abaikan */ }

  /* ===================== Toast ===================== */
  const wadahToast = $('#toast-wadah');

  function toast(pesan, jenis = 'sukses') {
    const el = document.createElement('div');
    el.className = `toast ${jenis === 'gagal' ? 'gagal' : ''}`;
    el.setAttribute('role', jenis === 'gagal' ? 'alert' : 'status');
    el.innerHTML = `<svg class="ikon" aria-hidden="true"><use href="#i-${jenis === 'gagal' ? 'alert' : 'check'}"/></svg><p></p>` +
      '<button type="button" aria-label="Tutup notifikasi"><svg class="ikon" aria-hidden="true"><use href="#i-x"/></svg></button>';
    $('p', el).textContent = pesan; // textContent: aman dari injeksi HTML
    const hapus = () => { el.classList.add('keluar'); setTimeout(() => el.remove(), 300); };
    $('button', el).addEventListener('click', hapus);
    wadahToast.appendChild(el);
    setTimeout(hapus, 5500);
  }

  /* ===================== Modal ===================== */
  function bersihkanForm(dialog) {
    const form = $('form', dialog);
    if (!form) return;
    delete form.dataset.terkonfirmasi;
    $$('input', form).forEach((i) => { i.value = ''; i.disabled = false; i.setCustomValidity(''); i.classList.remove('salah'); });
    $$('select', form).forEach((s) => { s.selectedIndex = 0; s.setCustomValidity(''); s.classList.remove('salah'); });
    $$('.pesan', dialog).forEach((p) => p.remove());
    const tgl = form.elements.tanggal;
    if (tgl) tgl.min = '';
  }

  // data-isi-tanggal-masuk="..." pada tombol -> field name="tanggal_masuk" di form modal.
  function isiForm(dialog, dataset) {
    const form = $('form', dialog);
    if (!form) return;
    Object.entries(dataset).forEach(([kunci, nilai]) => {
      if (!kunci.startsWith('isi') || kunci.length === 3) return;
      const nama = kunci.slice(3).replace(/^./, (c) => c.toLowerCase()).replace(/[A-Z]/g, (c) => `_${c.toLowerCase()}`);
      const field = form.elements[nama];
      if (!field) return;
      field.value = nilai;
      field.dispatchEvent(new Event('change', { bubbles: true }));
    });
  }

  function bukaModal(id, dataset = {}) {
    const dialog = document.getElementById(id);
    if (!dialog) return;
    tutupMenuMobile();
    if (!dialog.open) dialog.showModal();
    isiForm(dialog, dataset);
    const pertama = dialog.querySelector('input:not([type=hidden]), select');
    if (pertama && !layarKecil.matches) pertama.focus({ preventScroll: true });
  }

  document.addEventListener('click', (e) => {
    const buka = e.target.closest('[data-buka]');
    if (buka) { bukaModal(buka.dataset.buka, buka.dataset); return; }
    const tutup = e.target.closest('[data-tutup]');
    if (tutup) { tutup.closest('dialog').close(); return; }
    // Klik pada latar belakang (backdrop) menutup modal form.
    if (e.target instanceof HTMLDialogElement && e.target.id !== 'modal-konfirmasi') e.target.close();
  });

  $$('dialog.modal').forEach((d) => d.addEventListener('close', () => {
    if (d.id !== 'modal-konfirmasi') bersihkanForm(d);
  }));

  /* ===================== Validasi form (bahasa Indonesia) ===================== */
  function pesanValidasi(el) {
    const v = el.validity;
    if (v.valueMissing) return 'Kolom ini wajib diisi.';
    if (v.rangeUnderflow) {
      if (el.type === 'date') return `Tanggal keluar tidak boleh lebih awal dari tanggal masuk (${el.min}).`;
      return `Nilai harus minimal ${el.min}.`;
    }
    if (v.stepMismatch) return 'Masukkan bilangan bulat tanpa titik atau koma.';
    if (v.patternMismatch) return el.name === 'telepon'
      ? 'Nomor telepon harus seperti 081234567890 atau +6281234567890.'
      : 'Format isian tidak sesuai.';
    if (v.tooLong) return `Maksimal ${el.maxLength} karakter.`;
    if (v.badInput || v.typeMismatch) return 'Format isian tidak valid.';
    return '';
  }

  $$('dialog.modal input, dialog.modal select').forEach((el) => {
    el.addEventListener('invalid', () => {
      el.setCustomValidity(pesanValidasi(el) || 'Isian tidak valid.');
      el.classList.add('salah');
    });
    const bersih = () => {
      el.setCustomValidity('');
      // Validasi ulang agar pesan tanggal keluar langsung tampil benar.
      if (el.validity.valid) el.classList.remove('salah');
    };
    el.addEventListener('input', bersih);
    el.addEventListener('change', bersih);
  });

  /* ===================== Form akhiri sewa ===================== */
  const formAkhir = $('#form-akhir');
  const dialogKonfirmasi = $('#modal-konfirmasi');

  if (formAkhir) {
    const kamar = formAkhir.elements.nomor;
    const tanggal = formAkhir.elements.tanggal;
    const petunjuk = $('#petunjuk-keluar');
    const teksAwal = petunjuk ? petunjuk.textContent : '';

    // Tanggal keluar tidak boleh mendahului tanggal masuk.
    kamar.addEventListener('change', () => {
      const masuk = kamar.selectedOptions[0]?.dataset.masuk || '';
      tanggal.min = masuk;
      if (petunjuk) petunjuk.textContent = masuk ? `Tanggal masuk: ${masuk}. Tanggal keluar tidak boleh lebih awal.` : teksAwal;
    });
    if (kamar.value) kamar.dispatchEvent(new Event('change'));

    // Konfirmasi sebelum mengakhiri sewa.
    formAkhir.addEventListener('submit', (event) => {
      if (formAkhir.dataset.terkonfirmasi === '1') return;
      event.preventDefault();
      event.stopImmediatePropagation();
      const opsi = kamar.selectedOptions[0];
      $('#teks-konfirmasi').textContent =
        `Yakin ingin mengakhiri penyewaan ${opsi ? opsi.textContent.trim() : 'ini'} pada tanggal ${tanggal.value}? Kamar akan kembali tersedia.`;
      dialogKonfirmasi.showModal();
    }, true);

    $('#konfirmasi-batal').addEventListener('click', () => dialogKonfirmasi.close());
    $('#konfirmasi-ya').addEventListener('click', () => {
      dialogKonfirmasi.close();
      formAkhir.dataset.terkonfirmasi = '1';
      if (formAkhir.requestSubmit) formAkhir.requestSubmit(); else formAkhir.submit();
    });
  }

  /* ===================== Form edit jadwal sewa ===================== */
  // Sewa aktif: tanggal keluar dikunci (diisi lewat "Akhiri Sewa").
  // Sewa selesai: tanggal keluar wajib dan tidak boleh sebelum tanggal masuk.
  const formEditSewa = $('#form-edit-sewa');

  function aturFormEditSewa() {
    const { aktif, tanggal_masuk: masuk, tanggal_keluar: keluar } = formEditSewa.elements;
    const sewaAktif = aktif.value === '1';
    keluar.disabled = sewaAktif;
    keluar.required = !sewaAktif;
    keluar.min = masuk.value;
    if (sewaAktif) keluar.value = '';
    $('#petunjuk-edit-keluar').textContent = sewaAktif
      ? 'Sewa masih aktif. Gunakan "Akhiri Sewa" untuk mengisi tanggal keluar.'
      : 'Wajib diisi. Tidak boleh lebih awal dari tanggal masuk.';
  }

  if (formEditSewa) {
    formEditSewa.addEventListener('change', aturFormEditSewa);
    if (formEditSewa.elements.aktif.value) aturFormEditSewa();
  }

  /* ===================== Loading state saat submit ===================== */
  $$('dialog.modal form').forEach((form) => {
    form.addEventListener('submit', () => {
      const tombol = $('button[type="submit"]', form);
      if (!tombol) return;
      tombol.dataset.teks = tombol.textContent;
      tombol.textContent = 'Menyimpan…';
      tombol.classList.add('memuat');
      // Ditunda agar field form tetap terkirim sebelum tombol dinonaktifkan.
      setTimeout(() => { tombol.disabled = true; }, 0);
    });
  });

  // Pulihkan tombol jika halaman dimuat dari cache (tombol Kembali).
  window.addEventListener('pageshow', (e) => {
    if (!e.persisted) return;
    $$('dialog.modal form').forEach((f) => {
      delete f.dataset.terkonfirmasi;
      const t = $('button[type="submit"]', f);
      if (t && t.dataset.teks) { t.textContent = t.dataset.teks; t.disabled = false; t.classList.remove('memuat'); }
    });
  });

  /* ===================== Cari & filter tabel ===================== */
  function terapkanFilter(idTabel) {
    const tabel = document.getElementById(idTabel);
    if (!tabel) return;
    const input = $(`input[data-cari="${idTabel}"]`);
    const kata = (input ? input.value : '').trim().toLowerCase();
    // Tiap grup chip menyaring satu atribut baris: data-kolom="tipe" -> tr.dataset.tipe
    // (bawaan: status). Dicocokkan persis, jadi "AC" tidak ikut mencocokkan "Non AC".
    const syarat = $$(`.filter[data-filter="${idTabel}"]`).map((grup) => ({
      kolom: grup.dataset.kolom || 'status',
      nilai: $('.chip.aktif', grup)?.dataset.nilai || '',
    }));
    const baris = $$('tbody tr:not(.baris-kosong):not(.tidak-cocok)', tabel);
    let tampil = 0;
    baris.forEach((tr) => {
      const cocokKata = !kata || tr.textContent.toLowerCase().includes(kata);
      const cocokChip = syarat.every(({ kolom, nilai }) => !nilai || tr.dataset[kolom] === nilai);
      tr.hidden = !(cocokKata && cocokChip);
      if (!tr.hidden) tampil += 1;
    });
    let kosong = $('tr.tidak-cocok', tabel);
    if (!kosong && baris.length) {
      kosong = document.createElement('tr');
      kosong.className = 'tidak-cocok';
      const kolom = $$('thead th', tabel).length;
      kosong.innerHTML = `<td colspan="${kolom}"><div class="kosong"><svg class="ikon" aria-hidden="true"><use href="#i-search"/></svg><strong>Data tidak ditemukan</strong><p>Coba kata kunci atau filter lain.</p></div></td>`;
      $('tbody', tabel).appendChild(kosong);
    }
    if (kosong) kosong.hidden = tampil !== 0;
  }

  $$('input[data-cari]').forEach((i) => i.addEventListener('input', () => terapkanFilter(i.dataset.cari)));
  $$('.filter[data-filter]').forEach((grup) => {
    grup.addEventListener('click', (e) => {
      const chip = e.target.closest('.chip');
      if (!chip) return;
      $$('.chip', grup).forEach((c) => c.classList.toggle('aktif', c === chip));
      terapkanFilter(grup.dataset.filter);
    });
  });

  /* ===================== Lain-lain ===================== */
  $('#btn-cetak')?.addEventListener('click', () => window.print());

  /* ===================== Inisialisasi ===================== */
  tampilkanHalaman(halamanDariHash());

  // Pesan sukses dari Flask (flash) -> toast.
  $$('[data-toast]').forEach((el) => toast(el.textContent.trim(), 'sukses'));

  // Jika server menolak input: buka kembali modal terkait dengan isian tetap terisi.
  const dialogGalat = $('dialog[data-buka-otomatis]');
  if (dialogGalat) {
    tampilkanHalaman(dialogGalat.dataset.halaman);
    const pesanGalat = $('[data-galat]', dialogGalat);
    if (pesanGalat) toast(pesanGalat.textContent.replace(/^\s*Gagal:\s*/, '').trim(), 'gagal');
    dialogGalat.showModal();
  }
})();