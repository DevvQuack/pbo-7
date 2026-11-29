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
