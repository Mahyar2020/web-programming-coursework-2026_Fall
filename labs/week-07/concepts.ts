import { parseEvents } from "./boundary";
import { count, increment } from "./counter";
import { assertNever, indexBy } from "./model";
import type { Category, EventRecord, LoadState } from "./types";

function requireText(id: string): HTMLElement {
  const element = document.querySelector<HTMLElement>(`#${id}`);
  if (!element) throw new Error(`Missing evidence element: #${id}`);
  return element;
}

increment(); increment();
requireText("live-binding").textContent = `Imported count after two increments: ${count}`;

// TODO 10: Explain the difference between satisfies and a type assertion.
// satisfies checks compatibility without replacing the expression's inferred type.
// Here "as const" preserves the literal values. "as Category" asserts a type
// instead. Neither performs runtime validation.
const configuration = { defaultCategory: "academic", pageSize: 3 } as const satisfies {
  defaultCategory: Category;
  pageSize: number;
};
requireText("configuration").textContent = `category=${configuration.defaultCategory}; pageSize=${configuration.pageSize}`;

const fixture: unknown = [{ id: "evt-101", title: "Accessible Web Studio", category: "academic", date: "2026-12-12", capacity: 36, registered: 28, description: "An inclusive-interface workshop." }];
const events = parseEvents(fixture);
const eventsById = indexBy(events, (event) => event.id);
requireText("generic-map").textContent = `evt-101 → ${eventsById.get("evt-101")?.title}`;

function describeState(state: LoadState): string {
  // TODO 11: Keep this switch exhaustive when a new state is added.
  // If a new kind is not handled above default, it cannot be passed as never.
  switch (state.kind) {
    case "loading": return "Loading";
    case "ready": return `Ready: ${state.events.length} validated event.`;
    case "empty": return "Empty";
    case "error": return `Error: ${state.message}`;
    default: return assertNever(state);
  }
}
requireText("load-state").textContent = describeState({ kind: "ready", events });
requireText("valid-boundary").textContent = `Accepted ${events.length} valid record.`;

// TODO 12: Extend the validator with a cross-field registered/capacity rule.
const firstEvent: EventRecord | undefined = events[0];
if (!firstEvent) throw new Error("The evidence fixture unexpectedly became empty.");
// Every field remains valid by itself. Together these two counts violate the rule.
const overbookedFixture: unknown = [{ ...firstEvent, registered: firstEvent.capacity + 1 }];
try {
  parseEvents(overbookedFixture);
  requireText("invalid-boundary").textContent = "Unexpectedly accepted an overbooked event.";
} catch (error: unknown) {
  requireText("invalid-boundary").textContent =
    error instanceof Error ? `Rejected: ${error.message}` : "Rejected";
}
