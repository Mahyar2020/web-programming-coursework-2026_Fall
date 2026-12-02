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
}

function render() {
  // TODO 9: render loading, error, empty, and ready as distinct interface states.
  // Keep aria-busy synchronized with loading and expose any storage warning.
}

async function loadEvents() {
  // TODO 10: abort the previous request, create a controller, and record a request number.
  // TODO 11: render loading, await fetchEvents(), ignore stale or aborted results,
  //          then render ready, empty, or error in a finally-safe flow.
}

reloadButton.addEventListener("click", loadEvents);

eventList.addEventListener("click", (event) => {
  // TODO 12: delegate save-button activation, attempt persistence, expose a
  // storage failure without losing the in-memory choice, and render.
});

window.addEventListener("storage", (event) => {
  if (event.key !== STORAGE_KEY) return;
  state.savedIds = readSavedIds(localStorage);
  render();
});

loadEvents();
