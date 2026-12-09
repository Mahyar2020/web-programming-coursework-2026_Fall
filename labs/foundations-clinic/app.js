import { parseEvents, seatsRemaining, selectEvents } from "./model.js";

const options = new URLSearchParams(location.search);
const tr = options.get("lang") === "tr";
const say = (en, turkish) => tr ? turkish : en;
if (tr) {
  document.documentElement.lang = "tr";
  document.title = "Campus Hub | Temeller laboratuvarı";
  for (const element of document.querySelectorAll("[data-tr]")) {
    element.textContent = element.dataset.tr;
  }
}

const form = document.querySelector("#filter");
const minimum = document.querySelector("#minimum");
const status = document.querySelector("#status");
const list = document.querySelector("#events");
list.setAttribute("aria-label", say("Events", "Etkinlikler"));
const fixture = new URL("./events.json", import.meta.url);
const missingFixture = new URL("./missing-events.json", import.meta.url);
let request;
let state = { kind: "loading" };

function render() {
  list.replaceChildren();
  if (state.kind !== "ready") {
    status.textContent = state.message;
    return;
  }
  if (!form.checkValidity()) {
    status.textContent = say("Enter a whole number from 0 to 1000.", "0 ile 1000 arasında bir tam sayı girin.");
    return;
  }
  const visible = selectEvents(state.events, minimum.valueAsNumber);
  status.textContent = say(
    `${visible.length} of ${state.events.length} events match.`,
    `${state.events.length} etkinlikten ${visible.length} tanesi ölçüte uyuyor.`,
  );
  for (const event of visible) {
    const item = document.createElement("li");
    const title = document.createElement("h2");
    const description = document.createElement("p");
    title.textContent = tr ? event.tr : event.en;
    const seats = seatsRemaining(event);
    description.textContent = say(`Seats remaining: ${seats}`, `Boş yer sayısı: ${seats}`);
    item.append(title, description);
    list.append(item);
  }
}

async function load(url) {
  request?.abort();
  const active = new AbortController();
  request = active;
  state = { kind: "loading", message: say("Loading events…", "Etkinlikler yükleniyor…") };
  render();
  try {
    const response = await fetch(url, { signal: active.signal });
    if (!response.ok) {
      if (request !== active) return;
      state = { kind: "error", message: say(
        `Data request failed (HTTP ${response.status}). Use Reload data to recover.`,
        `Veri isteği başarısız (HTTP ${response.status}). Veriyi yeniden yükleyin.`,
      ) };
    } else {
      const events = parseEvents(await response.json());
      if (request !== active) return;
      state = { kind: "ready", events };
    }
  } catch {
    if (request !== active) return;
    state = { kind: "error", message: say(
      "The response could not be loaded or validated. Check Network, then reload.",
      "Yanıt alınamadı veya doğrulanamadı. Network panelini inceleyip yeniden yükleyin.",
    ) };
  }
  render();
}

form.addEventListener("submit", (event) => {
  event.preventDefault();
  render();
});
document.querySelector("#reload").addEventListener("click", () => load(fixture));
document.querySelector("#missing").addEventListener("click", () => load(missingFixture));
load(options.get("scenario") === "missing" ? missingFixture : fixture);
