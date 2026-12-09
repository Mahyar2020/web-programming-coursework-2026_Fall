export function seatsRemaining(event) {
  return event.capacity - event.registered;
}

export function parseEvents(value) {
  if (!Array.isArray(value)) throw new TypeError("Expected an event array.");
  const ids = new Set();
  for (const event of value) {
    if (
      !event || typeof event !== "object" ||
      !["id", "en", "tr"].every((key) => typeof event[key] === "string" && event[key].trim()) ||
      !Number.isSafeInteger(event.capacity) || !Number.isSafeInteger(event.registered) ||
      event.registered < 0 || event.registered > event.capacity || ids.has(event.id)
    ) {
      throw new TypeError("Invalid event record.");
    }
    ids.add(event.id);
  }
  return value;
}

export function selectEvents(events, minimum) {
  if (!Number.isSafeInteger(minimum) || minimum < 0) {
    throw new RangeError("Expected a nonnegative integer.");
  }
  return events.filter((event) => seatsRemaining(event) >= minimum);
}
