import { categories, type EventRecord } from "./types";

function isRecord(value: unknown): value is Record<string, unknown> {
  return typeof value === "object" && value !== null;
}

function isEventRecord(value: unknown): value is EventRecord {
  // TODO 1: Explain why the parameter is unknown, then verify every required field.
  // Parsed JSON has not been checked against EventRecord. Narrow each field at
  // runtime before promising the caller an EventRecord.
  if (!isRecord(value)) return false;
  const capacity = value.capacity;
  const registered = value.registered;
  const fieldsAreValid =
    typeof value.id === "string" &&
    value.id.length > 0 &&
    typeof value.title === "string" &&
    value.title.length > 0 &&
    typeof value.date === "string" &&
    Number.isFinite(Date.parse(value.date)) &&
    typeof capacity === "number" &&
    Number.isInteger(capacity) &&
    capacity >= 0 &&
    typeof registered === "number" &&
    Number.isInteger(registered) &&
    registered >= 0 &&
    typeof value.description === "string" &&
    typeof value.category === "string" &&
    categories.some((category) => category === value.category);

  return fieldsAreValid && registered <= capacity;
}

export function parseEvents(value: unknown): readonly EventRecord[] {
  // TODO 2: Reject non-arrays and arrays containing an invalid event object.
  if (!Array.isArray(value)) {
    throw new TypeError("The event response does not match the expected contract.");
  }
  const items: readonly unknown[] = value;
  const events: EventRecord[] = [];
  for (const item of items) {
    if (!isEventRecord(item)) {
      throw new TypeError("The event response does not match the expected contract.");
    }
    events.push(item);
  }
  return events;
}
