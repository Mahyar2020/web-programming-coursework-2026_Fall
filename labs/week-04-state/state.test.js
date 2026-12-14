import assert from "node:assert/strict";
import test from "node:test";
import { compareCopies, compareScans, inspectSeatBytes, openEventIds } from "./state.js";

test("shallow copy shares the room, while path copy and snapshot preserve separate values", () => {
  assert.deepEqual(compareCopies().map(({ room, shared }) => [room, shared]), [
    ["Lab C", true], ["Lab C", true], ["Lab B", false], ["Lab A", false],
  ]);
});

test("early exit closes the generator before it checks the next event", () => {
  const events = [{ id: "studio", seats: 0 }, { id: "garden", seats: 2 }, { id: "hall", seats: 4 }];
  assert.deepEqual(compareScans(events), {
    first: ["garden"],
    firstTrace: ["check:studio", "check:garden", "yield:garden", "closed"],
    all: ["garden", "hall"],
    allTrace: ["check:studio", "check:garden", "yield:garden", "check:hall", "yield:hall", "closed"],
  });
});

test("next() pauses at yield and returns done when the remaining input is exhausted", () => {
  const trace = [];
  const iterator = openEventIds([{ id: "garden", seats: 2 }], trace);
  assert.deepEqual(trace, []);
  assert.deepEqual(iterator.next(), { value: "garden", done: false });
  assert.deepEqual(trace, ["check:garden", "yield:garden"]);
  assert.deepEqual(iterator.next(), { value: undefined, done: true });
  assert.deepEqual(trace, ["check:garden", "yield:garden", "closed"]);
});

test("a byte view shares its buffer, while slice preserves the old bytes", () => {
  assert.deepEqual(inspectSeatBytes(), { original: [1, 2], current: [0, 2], value: 2 });
});
