const searchForm = document.querySelector("#search-form");
const areaSearch = document.querySelector("#area-search");
const priceFilter = document.querySelector("#price-filter");
const listingCards = [...document.querySelectorAll(".listing-card")];
const resultSummary = document.querySelector("#result-summary");
const emptyState = document.querySelector("#empty-state");
const menuToggle = document.querySelector(".menu-toggle");
const mainNav = document.querySelector("#primary-nav");

function filterListings() {
  const query = areaSearch.value.trim().toLocaleLowerCase("id");
  const maxPrice = priceFilter.value === "all" ? Infinity : Number(priceFilter.value);
  let visibleCount = 0;

  listingCards.forEach((card) => {
    const matchesArea = !query || card.dataset.area.includes(query);
    const matchesPrice = Number(card.dataset.price) <= maxPrice;
    const isVisible = matchesArea && matchesPrice;

    card.hidden = !isVisible;
    if (isVisible) visibleCount += 1;
  });

  emptyState.hidden = visibleCount > 0;
  resultSummary.textContent = query || maxPrice !== Infinity
    ? `${visibleCount} kost cocok dengan pencarianmu.`
    : "Temukan ruang nyaman untuk memulai harimu.";
}

searchForm.addEventListener("submit", (event) => {
  event.preventDefault();
  filterListings();
  document.querySelector("#kost-populer").scrollIntoView({ behavior: "smooth" });
});

priceFilter.addEventListener("change", filterListings);

document.querySelectorAll(".favorite-button").forEach((button) => {
  button.addEventListener("click", (event) => {
    event.preventDefault();
    const isSaved = button.getAttribute("aria-pressed") === "true";
    button.setAttribute("aria-pressed", String(!isSaved));
    button.textContent = isSaved ? "♡" : "♥";
  });
});

document.querySelectorAll(".listing-photo").forEach((link) => {
  link.addEventListener("click", (event) => {
    event.preventDefault();
    const listingName = link.closest(".listing-card").querySelector("h3").textContent;
    resultSummary.textContent = `${listingName} — hubungi pemilik untuk cek jadwal survei.`;
    document.querySelector("#kost-populer").scrollIntoView({ behavior: "smooth" });
  });
});

document.querySelector(".next-button").addEventListener("click", () => {
  const firstCard = [...document.querySelector("#listing-grid").children].find((card) => !card.hidden);
  if (firstCard) firstCard.parentElement.append(firstCard);
});

document.querySelector(".prev-button").addEventListener("click", () => {
  const lastCard = [...document.querySelector("#listing-grid").children].reverse().find((card) => !card.hidden);
  if (lastCard) lastCard.parentElement.prepend(lastCard);
});

menuToggle.addEventListener("click", () => {
  const isExpanded = menuToggle.getAttribute("aria-expanded") === "true";
  menuToggle.setAttribute("aria-expanded", String(!isExpanded));
  mainNav.classList.toggle("is-open", !isExpanded);
});

mainNav.querySelectorAll("a").forEach((link) => {
  link.addEventListener("click", () => {
    menuToggle.setAttribute("aria-expanded", "false");
    mainNav.classList.remove("is-open");
  });
});

// ---------- Terhubung ke API Flask ----------
const pesanAdmin = document.querySelector("#admin-pesan");

// Mengamankan teks dari pengguna sebelum dimasukkan ke HTML
const esc = (t) =>
  String(t).replace(/[&<>"']/g, (c) =>
    ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

function tampilPesan(teks, gagal = false) {
  pesanAdmin.textContent = teks;
  pesanAdmin.style.color = gagal ? "#c0392b" : "#1e8449";
}

async function kirim(url, data) {
  const res = await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });
  const hasil = await res.json();
  if (!res.ok) throw new Error(hasil.error || "Terjadi kesalahan.");
  return hasil;
}

async function muatSemua() {
  const [kamar, penghuni, laporan] = await Promise.all([
    fetch("/api/kamar").then((r) => r.json()),
    fetch("/api/penghuni").then((r) => r.json()),
    fetch("/api/laporan").then((r) => r.json()),
  ]);

  document.querySelector("#daftar-kamar").innerHTML = kamar.map((k) => `
    <article class="listing-card">
      <h3>Kamar ${esc(k.nomor_kamar)} (${esc(k.tipe)})</h3>
      <p>Rp${k.harga_sewa.toLocaleString("id-ID")} / bulan</p>
      <p>Status: ${esc(k.status)}${k.penghuni ? " - " + esc(k.penghuni) : ""}</p>
    </article>`).join("") || "<p>Belum ada kamar.</p>";

  document.querySelector("#daftar-penghuni").innerHTML = penghuni.map((p) => `
    <li>${esc(p.id_penghuni)} - ${esc(p.nama)} (${esc(p.no_telpon)})
        ${p.kamar_aktif ? "- kamar " + esc(p.kamar_aktif) : ""}</li>`).join("")
    || "<li>Belum ada penghuni.</li>";

  document.querySelector("#tabel-laporan tbody").innerHTML = laporan.map((s) => `
    <tr>
      <td>${esc(s.nama)}</td><td>${esc(s.nomor_kamar)}</td>
      <td>${esc(s.tanggal_masuk)}</td><td>${s.tanggal_keluar ? esc(s.tanggal_keluar) : "Aktif"}</td>
    </tr>`).join("");
}

document.querySelectorAll(".admin-form").forEach((form) => {
  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    try {
      await kirim(form.dataset.url, Object.fromEntries(new FormData(form)));
      tampilPesan(form.dataset.sukses);
      form.reset();
      muatSemua();
    } catch (err) {
      tampilPesan(err.message, true);   // pesan error dari models/ tampil di sini
    }
  });
});

muatSemua();