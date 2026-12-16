export function groupRoomEvents(events) {
  const schedule = [...events];
  return {
    byName: Object.groupBy(schedule, event => event.room.name),
    byReference: Map.groupBy(schedule, event => event.room),
    byCode: Object.groupBy(schedule, event => event.room.code),
  };
}

export function summarizeRooms(events) {
  const groups = Object.groupBy(events, event => event.room.code);
  return Object.entries(groups).map(([code, group]) => ({
    code,
    eventCount: group.length,
    registrations: group.reduce((total, event) => total + event.registered, 0),
  }));
}
