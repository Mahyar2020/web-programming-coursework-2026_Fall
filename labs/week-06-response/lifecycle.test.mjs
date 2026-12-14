import assert from "node:assert/strict";
import { once } from "node:events";
import { after, before, test } from "node:test";
import { readEvents, ResponseProblem } from "./lifecycle.js";
import { createWorkshopServer } from "./server.mjs";

const server = createWorkshopServer();
let origin;
let nextRun = 0;

before(async () => {
  server.listen(0, "127.0.0.1");
  await once(server, "listening");
  origin = `http://127.0.0.1:${server.address().port}`;
});
after(async () => {
  const closed = once(server, "close");
  server.close();
  server.closeAllConnections();
  await closed;
});

function begin(scenario, signal) {
  const run = `test-${++nextRun}`;
  const stages = [];
  let reachedBody;
  let settled = false;
  const waiting = new Promise((resolve) => { reachedBody = resolve; });
  const result = readEvents(`${origin}/api/events?run=${run}&case=${scenario}`, signal, (stage) => {
    stages.push(stage);
    if (stage === "waiting") reachedBody();
  }).finally(() => { settled = true; });
  const release = () => fetch(`${origin}/api/release?run=${run}`, { method: "POST" });
  return { result, waiting, release, stages, get settled() { return settled; } };
}

test("HTTP headers arrive while the JSON body read is still pending", { timeout: 5000 }, async () => {
  const job = begin("ready");
  await job.waiting;
  assert.deepEqual(job.stages, ["headers", "waiting"]);
  assert.equal(job.settled, false);
  assert.equal((await job.release()).status, 204);
  assert.deepEqual(await job.result, [{ id: "wc-01", title: "Web Studio" }]);
  assert.deepEqual(job.stages, ["headers", "waiting", "decoded"]);
});

test("the same signal can abort after successful headers", { timeout: 5000 }, async () => {
  const controller = new AbortController();
  const job = begin("ready", controller.signal);
  await job.waiting;
  controller.abort();
  await assert.rejects(job.result, { name: "AbortError" });
  assert.deepEqual(job.stages, ["headers", "waiting"]);
});

test("an empty result is successful and distinct from syntax and shape failures", { timeout: 5000 }, async () => {
  for (const scenario of ["empty", "syntax", "shape"]) {
    const job = begin(scenario);
    const outcome = scenario === "empty"
      ? job.result.then(events => assert.deepEqual(events, []))
      : assert.rejects(job.result, error => error instanceof ResponseProblem && error.kind === scenario);
    await job.waiting;
    assert.equal((await job.release()).status, 204);
    await outcome;
    assert.equal(job.stages.includes("decoded"), scenario !== "syntax");
  }
});

test("HTTP and representation failures do not start JSON decoding", { timeout: 5000 }, async () => {
  for (const [scenario, outcome] of [["status", "http"], ["media", "media"]]) {
    const job = begin(scenario);
    await assert.rejects(job.result, error => error instanceof ResponseProblem && error.kind === outcome);
    assert.deepEqual(job.stages, ["headers"]);
  }
});
