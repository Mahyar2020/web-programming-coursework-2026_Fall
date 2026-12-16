import assert from "node:assert/strict";
import test from "node:test";
import { remaining, reserveSeat } from "./seat-pool.js";
import { readSeatSummary } from "./seat-summary.js";

test("both consumers read the live export while a captured number stays fixed", () => {
  const openingCount = remaining;
  assert.equal(openingCount, 2);
  assert.equal(reserveSeat(), true);
  assert.equal(remaining, 1);
  assert.deepEqual(readSeatSummary(), { remaining: 1, full: false });
  assert.equal(openingCount, 2);

  assert.equal(reserveSeat(), true);
  assert.equal(reserveSeat(), false);
  assert.deepEqual(readSeatSummary(), { remaining: 0, full: true });
});

test("the importing module cannot assign to the imported name", () => {
  const before = remaining;
  assert.throws(() => {
    remaining = 10;
  }, TypeError);
  assert.equal(remaining, before);
});
