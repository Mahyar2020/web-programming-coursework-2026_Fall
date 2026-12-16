const tr = document.documentElement.lang === "tr";
const events = [
  { title: "Campus Robotics", open: true },
  { title: "Campus Concert", open: false },
  { title: "Web Workshop", open: true },
];
const form = document.querySelector("#event-filters");
const query = document.querySelector("#query");
const openOnly = document.querySelector("#open-only");
const keepEdits = document.querySelector("#keep-edits");
const results = document.querySelector("#results");
const before = document.querySelector("#before");
const during = document.querySelector("#during");
const after = document.querySelector("#after");
const applied = document.querySelector("#applied");
const status = document.querySelector("#status");
let readEarly = false;
let cancelled = false;
let appliedFilters;

function readFilters() {
  return { query: query.value, openOnly: openOnly.checked };
}

function describe(filters) {
  const on = tr ? "açık" : "on";
  const off = tr ? "kapalı" : "off";
  return `q = ${JSON.stringify(filters.query)} · open = ${filters.openOnly ? on : off}`;
}

function render(filters) {
  appliedFilters = filters;
  const term = filters.query.trim().toLowerCase();
  const matches = events.filter((event) =>
    event.title.toLowerCase().includes(term) && (!filters.openOnly || event.open));
  const items = matches.map((event) => {
    const li = document.createElement("li");
    const availability = event.open ? (tr ? "Boş yer var" : "Seats open") : (tr ? "Dolu" : "Full");
    li.textContent = `${event.title} · ${availability}`;
    return li;
  });
  results.replaceChildren(...items);
  applied.textContent = describe(filters);
}

function readAndRender() {
  render(readFilters());
}

form.addEventListener("input", () => {
  readAndRender();
  before.textContent = during.textContent = after.textContent = "—";
  status.textContent = "";
});
form.addEventListener("submit", (event) => event.preventDefault());

form.addEventListener("reset", (event) => {
  const filters = readFilters();
  during.textContent = describe(filters);
  if (keepEdits.checked) {
    event.preventDefault();
    cancelled = true;
    keepEdits.checked = false;
  } else if (readEarly) {
    render(filters);
  }
});

function resetAndTrace() {
  cancelled = false;
  before.textContent = describe(readFilters());
  form.reset();
  const restored = readFilters();
  after.textContent = describe(restored);
  if (!readEarly && !cancelled) render(restored);

  const agrees = appliedFilters.query === restored.query && appliedFilters.openOnly === restored.openOnly;
  if (cancelled) {
    status.textContent = tr ? "Sıfırlama iptal edildi. Düzenlemeler korundu." : "Reset cancelled. The edits remain.";
  } else if (agrees) {
    status.textContent = tr ? "Alanlar ve sonuçlar aynı filtreleri kullanıyor." : "The fields and results use the same filters.";
  } else {
    status.textContent = tr ? "Alanlar sıfırlandı. Sonuçlarda hâlâ önceki filtreler kullanılıyor." : "The fields reset. The results still use the earlier filters.";
  }
}

document.querySelector("#early").addEventListener("click", () => {
  readEarly = true;
  resetAndTrace();
});
document.querySelector("#sync").addEventListener("click", () => {
  readEarly = false;
  resetAndTrace();
});
document.querySelector("#workshop").hidden = false;
readAndRender();
