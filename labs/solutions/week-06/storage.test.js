import test from "node:test";
import assert from "node:assert/strict";
import { readSavedIds, STORAGE_KEY, toggleSaved, writeSavedIds } from "./storage.js";

function createStorage(initial = new Map()) {
  return { getItem: (key) => initial.get(key) ?? null, setItem: (key, value) => initial.set(key, value), values: initial };
}

test("saved identifiers make a JSON round trip", () => {
  const storage = createStorage();
  writeSavedIds(storage, new Set(["robotics-night", "secure-web-clinic"]));
  assert.deepEqual([...readSavedIds(storage)], ["robotics-night", "secure-web-clinic"]);
});

test("malformed storage fails closed to an empty set", () => {
  const storage = createStorage(new Map([[STORAGE_KEY, "not-json"]]));
  assert.equal(readSavedIds(storage).size, 0);
});

test("a quota failure is reported without throwing through the interface", () => {
  const storage = {
    setItem() {
      throw new DOMException("Storage quota reached.", "QuotaExceededError");
    },
  };
  assert.equal(writeSavedIds(storage, new Set(["robotics-night"])), false);
});

test("toggleSaved returns a new set and preserves its input", () => {
  const original = new Set(["robotics-night"]);
  const next = toggleSaved(original, "robotics-night");
  assert.notEqual(next, original);
  assert.equal(original.has("robotics-night"), true);
  assert.equal(next.has("robotics-night"), false);
});
