export const events = [
  { id: "B", remaining: 2 },
  { id: "C", remaining: 10 },
  { id: "A", remaining: 2 },
  { id: "D", remaining: 0 },
];

export function compareBySeats(a, b) {
  return b.remaining - a.remaining;
}

export function compareBySeatsThenId(a, b) {
  const seatOrder = compareBySeats(a, b);
  if (seatOrder !== 0) return seatOrder;

  if (a.id < b.id) return -1;
  if (a.id > b.id) return 1;
  return 0;
}
