import assert from "node:assert/strict";
import test from "node:test";
import { createSeatReader } from "./cache-model.js";

test("a seat reader reuses an existing result, including zero", () => {
  const reader = createSeatReader();
  const event = { capacity: 8, registered: 8 };

  assert.equal(reader.read(event), 0);
  assert.equal(reader.read(event), 0);
  assert.equal(reader.computations, 1);
});

test("a new object has a separate entry even if its event ID matches", () => {
  const reader = createSeatReader();
  const event = { id: "robotics", capacity: 8, registered: 5 };

  assert.equal(reader.read(event), 3);
  assert.equal(reader.read({ ...event, registered: 6 }), 2);
  assert.equal(reader.read(event), 3);
  assert.equal(reader.computations, 2);
});

test("mutating a cached key requires invalidation before the next read", () => {
  const reader = createSeatReader();
  const event = { capacity: 8, registered: 5 };

  assert.equal(reader.invalidate(event), false);
  assert.equal(reader.read(event), 3);
  event.registered = 6;
  assert.equal(reader.read(event), 3);
  assert.equal(reader.invalidate(event), true);
  assert.equal(reader.read(event), 2);
  assert.equal(reader.computations, 2);
});
