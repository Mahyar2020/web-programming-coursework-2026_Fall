import type { Category, EventRecord } from "./types";

export function seatsRemaining(event: EventRecord): number {
  // TODO 3: Preserve the invariant that remaining seats cannot be negative.
  return Math.max(0, event.capacity - event.registered);
}

export function filterEvents(
  events: readonly EventRecord[],
  category: Category | "all",
): readonly EventRecord[] {
  // TODO 4: Return all events or only events in the selected literal category.
  return category === "all" ? events : events.filter((event) => event.category === category);
}

export function indexBy<T, K extends PropertyKey>(
  values: readonly T[],
  keyOf: (value: T) => K,
): Map<K, T> {
  // TODO 5: Build a generic Map without losing the key and value types.
  return new Map(values.map((value) => [keyOf(value), value]));
}

export function assertNever(value: never): never {
  throw new Error(`Unexpected state: ${JSON.stringify(value)}`);
}
