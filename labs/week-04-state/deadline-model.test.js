import assert from "node:assert/strict";
import test from "node:test";
import { canRegisterAt, deadline, deadlineCases } from "./deadline-model.js";

const comparisons = { before: "one millisecond before", exact: "at", after: "one millisecond after" };
for (const { name, offset, expected } of deadlineCases) {
  test(`registration ${comparisons[name]} the deadline matches the published rule`, () => {
    assert.equal(canRegisterAt(deadline + offset, deadline), expected);
  });
}

test("the deadline rule rejects invalid timestamps", () => {
  assert.throws(() => canRegisterAt(Number.NaN, deadline), RangeError);
  assert.throws(() => canRegisterAt(deadline, String(deadline)), RangeError);
  assert.throws(() => canRegisterAt(0.5, deadline), RangeError);
});
