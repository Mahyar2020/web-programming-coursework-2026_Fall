const roomParts = /(?<building>[A-Z]{2})-(?<floor>[0-9])(?<room>[0-9]{2})/;
const wholeRoom = new RegExp(`^${roomParts.source}$`);
const buildings = new Set(["EN", "SC"]);

export function parseRoomCode(code) {
  if (typeof code !== "string") return { ok: false, reason: "shape" };
  const match = wholeRoom.exec(code);
  if (!match) return { ok: false, reason: "shape" };

  const { building, floor, room } = match.groups;
  const floorNumber = Number(floor);
  const roomNumber = Number(room);
  if (!buildings.has(building)) return { ok: false, reason: "building" };
  if (floorNumber > 4) return { ok: false, reason: "floor" };
  if (roomNumber < 1 || roomNumber > 30) return { ok: false, reason: "room" };
  return { ok: true, building, floor: floorNumber, room };
}

export function scanRoomNotes(notes) {
  const token = new RegExp(`\\b${roomParts.source}\\b`, "g");
  return Array.from(notes.matchAll(token), match => ({
    code: match[0],
    index: match.index,
  }));
}

export function traceSearchPosition() {
  const pattern = /EN-203/g;
  return Array.from({ length: 3 }, () => {
    const matched = pattern.test("EN-203");
    return { matched, lastIndex: pattern.lastIndex };
  });
}
