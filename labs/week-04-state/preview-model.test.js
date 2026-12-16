import assert from "node:assert/strict";
import test from "node:test";
import { attemptPreview, preparePreview, PreviewError } from "./preview-model.js";

const event = { title: "Robotics night", capacity: 4, registered: 1 };

test("a completed preview reports the seat count and clears the busy flag", () => {
  const phases = [];
  const result = attemptPreview(event, busy => phases.push(busy));
  assert.deepEqual(result, { ok: true, preview: { title: "Robotics night", remaining: 3 } });
  assert.deepEqual(phases, [true, false]);
});

test("an invalid capacity preserves the original range error", () => {
  const invalid = { ...event, capacity: 0 };
  assert.throws(() => preparePreview(invalid), error =>
    error instanceof PreviewError && error.cause instanceof RangeError,
  );

  const phases = [];
  const result = attemptPreview(invalid, busy => phases.push(busy));
  assert.equal(result.ok, false);
  assert.equal(result.error.name, "PreviewError");
  assert.equal(result.error.cause.message, "Capacity must be a positive safe integer.");
  assert.deepEqual(phases, [true, false]);
});

test("an unexpected shape error still propagates after cleanup", () => {
  const phases = [];
  assert.throws(() => attemptPreview(null, busy => phases.push(busy)), TypeError);
  assert.deepEqual(phases, [true, false]);
});
