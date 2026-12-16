import { remaining } from "./seat-pool.js";

export function readSeatSummary() {
  return { remaining, full: remaining === 0 };
}
