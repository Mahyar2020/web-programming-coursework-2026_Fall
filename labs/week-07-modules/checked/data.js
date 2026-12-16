export class SeatFieldError extends TypeError {}

/**
 * @param {unknown} value
 * @returns {import("../model.js").SeatCounts}
 */
export function readSeatCounts(value) {
  if (typeof value !== "object" || value === null || Array.isArray(value)) {
    throw new SeatFieldError("Expected a seat counts object.");
  }
  if (!("capacity" in value) || typeof value.capacity !== "number") {
    throw new SeatFieldError("capacity: expected a number.");
  }
  if (!("registered" in value) || typeof value.registered !== "number") {
    throw new SeatFieldError("registered: expected a number.");
  }
  return { capacity: value.capacity, registered: value.registered };
}
