import assert from "node:assert/strict";
import test from "node:test";
import { attachRooms, indexRooms, scanRooms } from "./lookup-model.js";

const engineering = { code: "ENG-101", name: "Engineering Lab" };
const science = { code: "SCI-101", name: "Science Lab" };
const studio = { code: "ART-201", name: "Arts Studio" };
const rooms = [engineering, science];
const events = [
  { title: "Robotics Night", roomCode: "ENG-101" },
  { title: "Optics Demo", roomCode: "SCI-101" },
  { title: "Web Clinic", roomCode: "ENG-101" },
  { title: "Design Studio", roomCode: "ART-201" },
];

test("lookups preserve event order, allow a shared room, and keep the unmatched event", () => {
  const rows = attachRooms(events, indexRooms(rooms));
  assert.deepEqual(rows.map(row => row.title), events.map(event => event.title));
  assert.deepEqual(rows.map(row => row.room), [engineering, science, engineering, null]);
  assert.equal(rows[0].room, rows[2].room);
  assert.notEqual(rows[0], events[0]);
  assert.equal(Object.hasOwn(events[0], "room"), false);
});

test("a second directory record with the same code is rejected", () => {
  assert.throws(() => indexRooms([...rooms, { ...engineering }]), {
    name: "RangeError",
    message: "Duplicate room code: ENG-101",
  });
});

test("scan and index agree on a unique directory and a missing reference", () => {
  const { rows, comparisons } = scanRooms(events, rooms);
  assert.equal(comparisons, 6);
  assert.deepEqual(rows, attachRooms(events, indexRooms(rooms)));
});

test("adding the arts room resolves the missing reference after rebuilding", () => {
  const updated = [...rooms, studio];
  const { rows, comparisons } = scanRooms(events, updated);
  assert.equal(comparisons, 7);
  assert.deepEqual(rows, attachRooms(events, indexRooms(updated)));
  assert.equal(rows[3].room, studio);
});

test("an empty room directory preserves events with null matches", () => {
  const empty = indexRooms([]);
  assert.deepEqual(attachRooms([], empty), []);
  assert.deepEqual(attachRooms(events, empty).map(row => row.room), [null, null, null, null]);
});
