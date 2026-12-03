import { fetchEvents } from "./api.js";
import { readSavedIds, STORAGE_KEY, toggleSaved, writeSavedIds } from "./storage.js";

const reloadButton = document.querySelector("#reload-events");
const status = document.querySelector("#load-status");
const eventList = document.querySelector("#event-list");
const template = document.querySelector("#event-card-template");
const savedCount = document.querySelector("#saved-count");

if (!reloadButton || !status || !eventList || !template || !savedCount) {
  throw new Error("The asynchronous event explorer is missing required DOM elements.");
}

const state = {
  phase: "idle",
  events: [],
  errorMessage: "",
  storageWarning: "",
  savedIds: readSavedIds(localStorage),
};

let activeController;
let requestNumber = 0;

function seatsRemaining(event) {
  return Math.max(0, event.capacity - event.registered);
}

function formatStart(isoText) {
  return new Intl.DateTimeFormat("en", {
    dateStyle: "medium",
    timeStyle: "short",
  }).format(new Date(isoText));
}

function createCard(event) {
  // TODO 8: clone the template and safely fill the event fields and save state.
  const fragment = template.content.cloneNode(true);
  const card = fragment.querySelector(".event-card");
  const saveButton = fragment.querySelector(".event-card__save");
  const remaining = seatsRemaining(event);
  const isSaved = state.savedIds.has(event.id);

  card.dataset.eventId = event.id;
  fragment.querySelector(".event-card__category").textContent = event.category;
  fragment.querySelector(".event-card__title").textContent = event.title;
  fragment.querySelector(".event-card__time").textContent = formatStart(event.startsAt);
  fragment.querySelector(".event-card__availability").textContent = remaining === 0
    ? "Full"
    : `${remaining} seats remaining`;
  saveButton.textContent = isSaved ? "Remove from saved events" : "Save event";
  saveButton.setAttribute("aria-pressed", String(isSaved));
  card.classList.toggle("event-card--saved", isSaved);
  return fragment;
}

function render() {
  // TODO 9: render loading, error, empty, and ready as distinct interface states.
  // Keep aria-busy synchronized with loading and expose any storage warning.
  document.body.dataset.phase = state.phase;
  reloadButton.disabled = state.phase === "loading";
  eventList.setAttribute("aria-busy", String(state.phase === "loading"));
  savedCount.textContent = String(state.savedIds.size);

  if (state.phase === "loading") {
    status.textContent = "Loading current events...";
    eventList.replaceChildren();
    return;
  }

  if (state.phase === "error") {
    status.textContent = state.errorMessage;
    eventList.replaceChildren();
    return;
  }

  if (state.phase === "empty") {
    status.textContent = "The request succeeded, but no events are currently available.";
    eventList.replaceChildren();
    return;
  }

  if (state.phase === "ready") {
    status.textContent = state.storageWarning
      ? `Loaded ${state.events.length} events. ${state.storageWarning}`
      : `Loaded ${state.events.length} events.`;
    eventList.replaceChildren(...state.events.map(createCard));
  }
}

async function loadEvents() {
  // TODO 10: abort the previous request, create a controller, and record a request number.
  activeController?.abort(new DOMException("Replaced by a newer request.", "AbortError"));
  activeController = new AbortController();
  const currentRequest = ++requestNumber;
  state.phase = "loading";
  state.errorMessage = "";
  render();

  // TODO 11: render loading, await fetchEvents(), ignore stale or aborted results,
  //          then render ready, empty, or error in a finally-safe flow.
  try {
    const events = await fetchEvents({ signal: activeController.signal });
    if (currentRequest !== requestNumber) return;
    state.events = events;
    state.phase = events.length === 0 ? "empty" : "ready";
  } catch (error) {
    if (currentRequest !== requestNumber || error?.name === "AbortError") return;
    console.error(error);
    state.phase = "error";
    state.errorMessage = error instanceof TypeError
      ? "Events could not be loaded. Check the connection and response format, then try again."
      : "The event service returned an unsuccessful response. Try again shortly.";
  } finally {
    if (currentRequest === requestNumber) render();
  }
}

reloadButton.addEventListener("click", loadEvents);

eventList.addEventListener("click", (event) => {
  // TODO 12: delegate save-button activation, attempt persistence, expose a
  // storage failure without losing the in-memory choice, and render.
  if (!(event.target instanceof Element)) return;
  const button = event.target.closest(".event-card__save");
  const card = button?.closest("[data-event-id]");
  if (!button || !card) return;
  state.savedIds = toggleSaved(state.savedIds, card.dataset.eventId);
  state.storageWarning = writeSavedIds(localStorage, state.savedIds)
    ? ""
    : "This choice is available in this tab but could not be saved in browser storage.";
  render();
  eventList.querySelector(`[data-event-id="${CSS.escape(card.dataset.eventId)}"] .event-card__save`)?.focus();
});

window.addEventListener("storage", (event) => {
  if (event.key !== STORAGE_KEY) return;
  state.savedIds = readSavedIds(localStorage);
  render();
});

loadEvents();
