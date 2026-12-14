export function compareCopies() {
  const published = { id: "studio", room: { name: "Lab A" } };
  const shallow = { ...published };
  const edited = { ...published, room: { ...published.room, name: "Lab B" } };
  const snapshot = structuredClone(published);

  shallow.room.name = "Lab C";

  return [
    { key: "published", room: published.room.name, shared: true },
    { key: "shallow", room: shallow.room.name, shared: shallow.room === published.room },
    { key: "edited", room: edited.room.name, shared: edited.room === published.room },
    { key: "snapshot", room: snapshot.room.name, shared: snapshot.room === published.room },
  ];
}

export function* openEventIds(events, trace) {
  try {
    for (const event of events) {
      trace.push(`check:${event.id}`);
      if (event.seats > 0) {
        trace.push(`yield:${event.id}`);
        yield event.id;
      }
    }
  } finally {
    trace.push("closed");
  }
}

export function compareScans(events) {
  const firstTrace = [];
  const first = [];
  for (const id of openEventIds(events, firstTrace)) {
    first.push(id);
    break;
  }

  const allTrace = [];
  const all = [...openEventIds(events, allTrace)];
  return { first, firstTrace, all, allTrace };
}

export function inspectSeatBytes() {
  const buffer = new ArrayBuffer(2);
  const bytes = new Uint8Array(buffer);
  const view = new DataView(buffer);
  view.setUint16(0, 258, false);
  const copy = bytes.slice();
  bytes.subarray(0, 1)[0] = 0;
  return {
    original: Array.from(copy),
    current: Array.from(bytes),
    value: view.getUint16(0, false),
  };
}
