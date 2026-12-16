export function indexRooms(rooms) {
  const byCode = new Map();
  for (const room of rooms) {
    if (byCode.has(room.code)) {
      throw new RangeError(`Duplicate room code: ${room.code}`);
    }
    byCode.set(room.code, room);
  }
  return byCode;
}

export function attachRooms(events, byCode) {
  return events.map(event => ({
    ...event,
    room: byCode.get(event.roomCode) ?? null,
  }));
}

export function scanRooms(events, rooms) {
  let comparisons = 0;
  const rows = events.map(event => {
    const room = rooms.find(candidate => {
      comparisons += 1;
      return candidate.code === event.roomCode;
    });
    return { ...event, room: room ?? null };
  });
  return { rows, comparisons };
}
