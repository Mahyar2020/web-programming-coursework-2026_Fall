import { parseEvents } from "./boundary";
import { assertNever, filterEvents, indexBy, seatsRemaining } from "./model";
import type { Category, EventRecord, LoadState } from "./types";

function requireElement<T extends Element>(selector: string): T {
  // TODO 6: Query with the generic element type and fail explicitly when absent.
  const element = document.querySelector<T>(selector);
  if (!element) throw new Error(`Required element not found: ${selector}`);
  return element;
}

const list = requireElement<HTMLElement>("#event-list");
const status = requireElement<HTMLElement>("#status");
const filter = requireElement<HTMLSelectElement>("#category-filter");
const reload = requireElement<HTMLButtonElement>("#reload-button");
const template = requireElement<HTMLTemplateElement>("#event-template");
let state: LoadState = { kind: "loading" };
let allEvents: readonly EventRecord[] = [];

function createEventCard(event: EventRecord): HTMLElement {
  const fragment = template.content.cloneNode(true) as DocumentFragment;
  const card = fragment.querySelector<HTMLElement>(".event-card");
  if (!card) throw new Error("The event-card template is incomplete.");
  requireWithin(card, "h3").textContent = event.title;
  requireWithin(card, ".event-card__category").textContent = event.category;
  requireWithin(card, ".event-card__date").textContent = new Intl.DateTimeFormat("en", {
    dateStyle: "medium",
  }).format(new Date(event.date));
  requireWithin(card, ".event-card__seats").textContent = String(seatsRemaining(event));
  requireWithin(card, ".event-card__description").textContent = event.description;
  return card;
}

function requireWithin(root: ParentNode, selector: string): HTMLElement {
  const element = root.querySelector<HTMLElement>(selector);
  if (!element) throw new Error(`Template element not found: ${selector}`);
  return element;
}

function render(current: LoadState): void {
  // TODO 7: Render every discriminated-union case and keep assertNever in default.
  list.replaceChildren();
  status.dataset.kind = current.kind;
  switch (current.kind) {
    case "loading":
      status.textContent = "Loading events…";
      reload.disabled = true;
      return;
    case "empty":
      status.textContent = "No events match this category.";
      reload.disabled = false;
      return;
    case "error":
      status.textContent = current.message;
      reload.disabled = false;
      return;
    case "ready":
      status.textContent = `${current.events.length} events ready to explore.`;
      reload.disabled = false;
      current.events.forEach((event) => list.append(createEventCard(event)));
      return;
    default:
      assertNever(current);
  }
}

function applyFilter(): void {
  const selected = filter.value as Category | "all";
  const visible = filterEvents(allEvents, selected);
  state = visible.length ? { kind: "ready", events: visible } : { kind: "empty" };
  render(state);
}

async function loadEvents(): Promise<void> {
  // TODO 8: Fetch, check HTTP status, parse unknown JSON, validate, and render.
  state = { kind: "loading" };
  render(state);
  try {
    // A module-relative asset URL works in development and in the Vite build.
    const response = await fetch(new URL("./data/events.json", import.meta.url));
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const raw: unknown = await response.json();
    allEvents = parseEvents(raw);
    const eventsById = indexBy(allEvents, (event) => event.id);
    console.info(`Validated ${eventsById.size} unique event identifiers.`);
    applyFilter();
  } catch (error: unknown) {
    const message = error instanceof Error ? error.message : "Unknown failure";
    state = { kind: "error", message: `Events could not be loaded: ${message}` };
    render(state);
  }
}

filter.addEventListener("change", applyFilter);
reload.addEventListener("click", () => void loadEvents());
void loadEvents();
