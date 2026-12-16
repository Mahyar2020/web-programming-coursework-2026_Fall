import assert from "node:assert/strict";
import test from "node:test";
import { completionRows, reconcileRoster, registrationRows } from "./roster-model.js";

test("reconciliation deduplicates registrations and separates both directional differences", () => {
  const registered = new Set(registrationRows);
  const completed = new Set(completionRows);
  const result = reconcileRoster(registered, completed);
  assert.equal(registered.size, 4);
  assert.deepEqual([...result.eligible], ["S-01", "S-03"]);
  assert.deepEqual([...result.pending], ["S-02", "S-05"]);
  assert.deepEqual([...result.unregistered], ["S-04"]);
  assert.deepEqual(result.eligibleInRegistrationOrder, ["S-03", "S-01"]);
  assert.deepEqual([...registered], ["S-03", "S-01", "S-02", "S-05"]);
  assert.deepEqual([...completed], completionRows);
});

test("recording training moves one ID from pending to eligible", () => {
  const registered = new Set(registrationRows);
  const completed = new Set(completionRows);
  const original = reconcileRoster(registered, completed);
  completed.add("S-02");
  const next = reconcileRoster(registered, completed);
  assert.deepEqual([...next.pending], ["S-05"]);
  assert.deepEqual(next.eligibleInRegistrationOrder, ["S-03", "S-01", "S-02"]);
  assert.deepEqual([...next.eligible], next.eligibleInRegistrationOrder);
  assert.deepEqual([...original.pending], ["S-02", "S-05"]);
});

test("an empty training set leaves every registration pending", () => {
  const registered = new Set(["S-01", "S-03"]);
  const result = reconcileRoster(registered, new Set());
  assert.deepEqual([...result.pending], ["S-01", "S-03"]);
  assert.deepEqual([...result.unregistered], []);
  assert.deepEqual(result.eligibleInRegistrationOrder, []);
});
