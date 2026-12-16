export const deadline = Date.parse("2026-12-18T15:00:00.000Z");

export const deadlineCases = [
  { name: "before", offset: -1, expected: true },
  { name: "exact", offset: 0, expected: false },
  { name: "after", offset: 1, expected: false },
];

export function canRegisterAt(now, deadline) {
  if (!Number.isSafeInteger(now) || !Number.isSafeInteger(deadline)) {
    throw new RangeError("Both instants must be safe integer millisecond values.");
  }
  return now < deadline;
}
