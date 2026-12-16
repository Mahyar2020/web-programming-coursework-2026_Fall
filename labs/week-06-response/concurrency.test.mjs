import assert from "node:assert/strict";
import { test } from "node:test";
import { settleInPool } from "./concurrency.js";

test("The pool replaces each settled job and keeps outcomes in input order", async () => {
  const inputs = ["A", "B", "C", "D"];
  const gates = inputs.map(() => Promise.withResolvers());
  const started = inputs.map(() => Promise.withResolvers());
  const launchOrder = [];
  const settlementOrder = [];
  let running = 0;
  let peak = 0;

  const batch = settleInPool(inputs, 2, async (name) => {
    const index = inputs.indexOf(name);
    launchOrder.push(name);
    peak = Math.max(peak, ++running);
    started[index].resolve();
    try {
      return await gates[index].promise;
    } finally {
      running -= 1;
      settlementOrder.push(name);
    }
  });
  assert.deepEqual(launchOrder, ["A", "B"]);
  const refusal = new Error("Invalid JSON");
  gates[1].reject(refusal);
  await started[2].promise;
  assert.deepEqual(launchOrder, ["A", "B", "C"]);
  assert.equal(running, 2);
  gates[2].resolve("Music Lab");
  await started[3].promise;
  gates[0].resolve("Web Studio");
  gates[3].resolve("Design Lab");

  assert.deepEqual(await batch, [
    { status: "fulfilled", value: "Web Studio" },
    { status: "rejected", reason: refusal },
    { status: "fulfilled", value: "Music Lab" },
    { status: "fulfilled", value: "Design Lab" },
  ]);
  assert.deepEqual(settlementOrder, ["B", "C", "A", "D"]);
  assert.equal(peak, 2);
});

test("The same signal interrupts active jobs and keeps queued jobs from starting", async () => {
  const controller = new AbortController();
  const starts = [];
  const batch = settleInPool(["A", "B", "C", "D"], 2, (name, signal) => {
    assert.equal(signal, controller.signal);
    starts.push(name);
    return new Promise((_, reject) => {
      signal.addEventListener("abort", () => reject(signal.reason), { once: true });
    });
  }, { signal: controller.signal });
  controller.abort();

  const results = await batch;
  assert.deepEqual(starts, ["A", "B"]);
  assert.deepEqual(results.map(result => result.status), ["canceled", "canceled", "skipped", "skipped"]);
});

test("Empty input, oversized limits, and invalid limits are handled", async () => {
  assert.deepEqual(await settleInPool([], 2, () => assert.fail("Started an empty job")), []);
  assert.deepEqual(await settleInPool(["A"], 4, value => value), [{ status: "fulfilled", value: "A" }]);
  await assert.rejects(settleInPool(["A"], 0, () => assert.fail("Started with invalid limit")), RangeError);
});
