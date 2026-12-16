import assert from "node:assert/strict";
import test from "node:test";
import { compareBySeats, compareBySeatsThenId, events } from "./ranking-model.js";

const ids = records => records.map(({ id }) => id);

test("a seat-only ranking is numeric, descending, and stable", () => {
  assert.deepEqual(ids(events.toSorted(compareBySeats)), ["C", "B", "A", "D"]);
  assert.deepEqual(ids(events.toReversed().toSorted(compareBySeats)), ["C", "A", "B", "D"]);
  assert.deepEqual(ids(events), ["B", "C", "A", "D"]);
});

test("a unique secondary key gives the same ranking when input is reversed", () => {
  assert.deepEqual(ids(events.toSorted(compareBySeatsThenId)), ["C", "A", "B", "D"]);
  assert.deepEqual(ids(events.toReversed().toSorted(compareBySeatsThenId)), ["C", "A", "B", "D"]);
  assert.equal(events.toSorted(compareBySeatsThenId)[0], events[1]);
});

test("both comparators satisfy the pair and triple contracts on the fixture", () => {
  for (const compare of [compareBySeats, compareBySeatsThenId]) {
    for (const a of events) {
      assert.equal(compare(a, a), 0);
      for (const b of events) {
        const order = Math.sign(compare(a, b));
        assert.equal(order + Math.sign(compare(b, a)), 0);
        for (const c of events) {
          if (order <= 0 && compare(b, c) <= 0) {
            assert.ok(compare(a, c) <= 0);
          }
        }
      }
    }
  }
});
