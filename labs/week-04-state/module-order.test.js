import assert from "node:assert/strict";
import test from "node:test";

test("a cycle can read an uninitialized lexical export during evaluation", async () => {
  await assert.rejects(import("./module-order/eager-plan.js"), ReferenceError);
});

test("a function call after evaluation can read the initialized binding in a cycle", async () => {
  const plan = await import("./module-order/deferred-plan.js");
  assert.equal(plan.capacity, 8);
  assert.equal(plan.buildPlan(), 3);
});

test("moving the input into an independent module lets the summary initialize immediately", async () => {
  const summary = await import("./module-order/independent-summary.js");
  assert.equal(summary.remaining, 3);
});
