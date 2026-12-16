/** @typedef {{ capacity: number, registered: number }} SeatCounts */

/**
 * @param {SeatCounts} counts
 * @returns {number}
 */
export function seatsRemaining({ capacity, registered }) {
  if (!Number.isSafeInteger(capacity) || capacity < 0
    || !Number.isSafeInteger(registered) || registered < 0 || registered > capacity) {
    throw new RangeError("Expected whole seat counts with 0 <= registered <= capacity.");
  }
  return capacity - registered;
}
