import { createInitialState, deriveVisibleEvents, events, seatsRemaining, toggleSaved } from "./model.js";

const filterForm = document.querySelector("#event-filter");
const eventList = document.querySelector("#event-list");
const cardTemplate = document.querySelector("#event-card-template");
const filterStatus = document.querySelector("#filter-status");
const savedCount = document.querySelector("#saved-count");
let state = createInitialState();

function createEventCard(event) {
  // TODO: clone the template, fill text with textContent, and set button state.
  const card = cardTemplate.content.firstElementChild.cloneNode(true);
  card.querySelector(".event-card__category").textContent = event.category[0].toUpperCase() + event.category.slice(1);
  card.querySelector(".event-card__title").textContent = event.title;
  const remaining = seatsRemaining(event);
  card.querySelector(".event-card__availability").textContent = remaining === 0 ? "Full" : `${remaining} seats remaining`;

  const saveButton = card.querySelector(".event-card__save");
  const isSaved = state.savedIds.has(event.id);
  saveButton.dataset.eventId = event.id;
  saveButton.setAttribute("aria-pressed", String(isSaved));
  saveButton.textContent = isSaved ? "Remove saved event" : "Save event";
  return card;
}

function render() {
  // TODO: derive visible events and replace the rendered children.
  const visibleEvents = deriveVisibleEvents(events, state);
  eventList.replaceChildren(...visibleEvents.map(createEventCard));
}

// TODO: add form input/submit listeners and one delegated click listener.
filterForm.addEventListener("input", () => {
  const formData = new FormData(filterForm);
  state.query = String(formData.get("query") ?? "");
  state.category = String(formData.get("category") ?? "all");
  state.availableOnly = formData.has("availableOnly");
  render();
  filterStatus.textContent = `Showing ${deriveVisibleEvents(events, state).length} of ${events.length} events.`;
});

filterForm.addEventListener("submit", (event) => {
  event.preventDefault();
  filterForm.dispatchEvent(new Event("input", { bubbles: true }));
});

eventList.addEventListener("click", (event) => {
  const saveButton = event.target.closest(".event-card__save");
  if (!saveButton || !eventList.contains(saveButton)) return;

  state.savedIds = toggleSaved(state.savedIds, saveButton.dataset.eventId);
  savedCount.textContent = String(state.savedIds.size);
  render();
});
render();
