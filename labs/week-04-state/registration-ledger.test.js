import assert from "node:assert/strict";
import test from "node:test";
import { RegistrationLedger } from "./registration-ledger.js";

test("valid reservations update the getter and excessive requests leave state intact", () => {
  const ledger = new RegistrationLedger(4, 1);
  assert.equal(ledger.remaining, 3);
  assert.equal(ledger.reserve(2), true);
  assert.equal(ledger.reserve(2), false);
  assert.deepEqual(ledger.toRecord(), { capacity: 4, registered: 3 });
  assert.equal(ledger.reserve(1), true);
  assert.equal(ledger.remaining, 0);
});

test("construction and reserve check integer bounds before changing state", () => {
  for (const [capacity, registered] of [[0, 0], [4, -1], [4, 5], [4, 1.2], ["4", 0]]) {
    assert.throws(() => new RegistrationLedger(capacity, registered), RangeError);
  }
  const ledger = new RegistrationLedger(4, 1);
  for (const count of [0, -1, 1.5, "2"]) {
    assert.throws(() => ledger.reserve(count), RangeError);
  }
  assert.equal(ledger.remaining, 3);
});

test("ordinary enumeration omits private fields and the getter is read-only", () => {
  const ledger = new RegistrationLedger(4, 1);
  assert.deepEqual(Object.keys(ledger), []);
  assert.throws(() => {
    ledger.remaining = 10;
  }, TypeError);
  assert.equal(Object.hasOwn(ledger, "remaining"), false);
  assert.equal(Object.getPrototypeOf(ledger), RegistrationLedger.prototype);
  assert.equal(ledger.remaining, 3);
});

test("snapshots and separate instances have independent state", () => {
  const ledger = new RegistrationLedger(4, 1);
  const opening = ledger.toRecord();
  const restored = new RegistrationLedger(opening.capacity, opening.registered);
  assert.equal(ledger.reserve(2), true);
  assert.deepEqual(opening, { capacity: 4, registered: 1 });
  assert.equal(restored.remaining, 3);
  opening.registered = 0;
  assert.equal(ledger.remaining, 1);
});
