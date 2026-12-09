import type { Category, EventRecord } from "./types";

export function seatsRemaining(event: EventRecord): number {
  return Math.max(0, event.capacity - event.registered);
}

export function filterEvents(
  events: readonly EventRecord[],
  category: Category | "all",
): readonly EventRecord[] {
  return category === "all"
    ? events
    : events.filter((event) => event.category === category);
}

export function indexBy<T, K extends PropertyKey>(
  values: readonly T[],
  keyOf: (value: T) => K,
): Map<K, T> {
  return new Map(values.map((value) => [keyOf(value), value]));
}

export function assertNever(value: never): never {
  throw new Error(`Unexpected state: ${JSON.stringify(value)}`);
}
