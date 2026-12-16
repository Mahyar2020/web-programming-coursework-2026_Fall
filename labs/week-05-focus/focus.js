const tr = document.documentElement.lang === "tr";
const events = [
  { id: "robotics", title: tr ? "Robotik Gecesi" : "Robotics Night" },
  { id: "web", title: tr ? "Web Atölyesi" : "Web Workshop" },
  { id: "music", title: tr ? "Kampüs Konseri" : "Campus Concert" },
];
const saved = new Set();
const list = document.querySelector("#events");
const preserve = document.querySelector("#preserve");
const filter = document.querySelector("#unsaved");
const status = document.querySelector("#status");
const empty = document.querySelector("#empty");
const before = document.querySelector("#before");
const after = document.querySelector("#after");
const current = document.querySelector("#current");

function describeFocus(element) {
  if (element?.matches("button[data-event-id]")) {
    return `${element.textContent} (${element.dataset.eventId})`;
  }
  if (!element || element === document.body) {
    return tr ? "Belge gövdesi (<body>)" : "Document body (<body>)";
  }
  return element.labels?.[0]?.textContent.trim() || element.textContent.trim() || element.localName;
}

function createCard(event) {
  const card = document.createElement("li");
  const title = document.createElement("h3");
  const state = document.createElement("p");
  const button = document.createElement("button");
  const isSaved = saved.has(event.id);

  title.textContent = event.title;
  state.textContent = isSaved ? (tr ? "Kaydedildi" : "Saved") : (tr ? "Kaydedilmedi" : "Unsaved");
  state.className = isSaved ? "saved" : "unsaved";
  button.type = "button";
  button.dataset.eventId = event.id;
  button.textContent = tr ? `${event.title} · Kaydet` : `Save ${event.title}`;
  button.setAttribute("aria-pressed", String(isSaved));
  card.append(title, state, button);
  return { card, button };
}

function render() {
  const active = document.activeElement;
  const focusedId = list.contains(active) ? active.dataset.eventId : undefined;
  before.textContent = describeFocus(active);

  const next = document.createDocumentFragment();
  const buttonsById = new Map();
  for (const event of events) {
    if (filter.checked && saved.has(event.id)) continue;
    const { card, button } = createCard(event);
    next.append(card);
    buttonsById.set(event.id, button);
  }
  list.replaceChildren(next);
  empty.hidden = buttonsById.size > 0;

  if (preserve.checked && focusedId) {
    const destination = buttonsById.get(focusedId) ?? filter;
    destination.focus();
  }
  after.textContent = describeFocus(document.activeElement);
  current.textContent = after.textContent;
}

list.addEventListener("click", (event) => {
  const button = event.target.closest("button[data-event-id]");
  if (!button || !list.contains(button)) return;
  const id = button.dataset.eventId;
  const item = events.find((item) => item.id === id);
  if (saved.has(id)) {
    saved.delete(id);
    status.textContent = tr ? `${item.title} kayıtlardan çıkarıldı.` : `${item.title} removed from saved events.`;
  } else {
    saved.add(id);
    status.textContent = tr ? `${item.title} kaydedildi.` : `${item.title} saved.`;
  }
  render();
});

filter.addEventListener("change", render);
document.addEventListener("focusin", () => {
  current.textContent = describeFocus(document.activeElement);
});
document.querySelector("#workshop").hidden = false;
render();
