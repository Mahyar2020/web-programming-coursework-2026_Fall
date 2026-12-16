import assert from "node:assert/strict";
import test from "node:test";
import { groupRoomEvents, summarizeRooms } from "./grouping-model.js";

const engineering = { code: "ENG-101", name: "Lab 1" };
const science = { code: "SCI-101", name: "Lab 1" };
const robotics = { title: "Robotics Night", room: engineering, registered: 5 };
const web = { title: "Web Clinic", room: engineering, registered: 7 };
const optics = { title: "Optics Demo", room: science, registered: 4 };

test("a shared name merges rooms, while codes keep rooms separate", () => {
  const events = [robotics, web, optics];
  const { byName, byReference, byCode } = groupRoomEvents(events);

  assert.deepEqual(byName["Lab 1"], events);
  assert.notEqual(byName["Lab 1"], events);
  assert.equal(byName["Lab 1"][0], robotics);
  assert.equal(Object.getPrototypeOf(byCode), null);
  assert.deepEqual(byCode["ENG-101"], [robotics, web]);
  assert.deepEqual(byCode["SCI-101"], [optics]);
  assert.deepEqual(byReference.get(engineering), [robotics, web]);
  assert.deepEqual([...byReference.keys()], [engineering, science]);
});

test("a room copy separates reference groups and keeps the original code group", () => {
  const copiedWeb = { ...web, room: { ...engineering } };
  const { byReference, byCode } = groupRoomEvents([robotics, copiedWeb, optics]);

  assert.equal(byReference.size, 3);
  assert.deepEqual(byReference.get(engineering), [robotics]);
  assert.deepEqual(byReference.get(copiedWeb.room), [copiedWeb]);
  assert.equal(byReference.get({ ...engineering }), undefined);
  assert.deepEqual(byCode["ENG-101"], [robotics, copiedWeb]);
});

test("an empty schedule yields empty groups and a missing group is undefined", () => {
  const { byName, byReference, byCode } = groupRoomEvents([]);

  assert.deepEqual(Object.keys(byName), []);
  assert.equal(byReference.size, 0);
  assert.deepEqual(Object.keys(byCode), []);
  assert.equal(byCode["ENG-101"], undefined);
});

test("a one-pass iterable supplies the same records to all three views", () => {
  const input = [robotics, web, optics].values();
  const { byName, byReference, byCode } = groupRoomEvents(input);

  assert.deepEqual(byName["Lab 1"], [robotics, web, optics]);
  assert.deepEqual(byReference.get(engineering), [robotics, web]);
  assert.deepEqual(byCode["SCI-101"], [optics]);
});

test("room summaries distinguish event counts from registration totals", () => {
  assert.deepEqual(summarizeRooms([robotics, web, optics]), [
    { code: "ENG-101", eventCount: 2, registrations: 12 },
    { code: "SCI-101", eventCount: 1, registrations: 4 },
  ]);
  assert.deepEqual(summarizeRooms([]), []);
});
