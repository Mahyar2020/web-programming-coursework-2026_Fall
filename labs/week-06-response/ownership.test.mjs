import assert from "node:assert/strict";
import { test } from "node:test";
import { createRequestView } from "./ownership.js";

function startTrial(protection) {
  let state;
  const trace = [];
  const run = createRequestView(protection, (next) => { state = next; }, (stage, label) => {
    trace.push([stage, label]);
  });
  const a = Promise.withResolvers();
  const b = Promise.withResolvers();
  const first = run("A", () => a.promise);
  const second = run("B", () => b.promise);
  return { a, b, first, second, trace, current: () => state };
}

const robotics = [{ title: "Robotics Night" }];
const studio = [{ title: "Web Studio" }];

test("An unguarded late success overwrites the newer result", async () => {
  const trial = startTrial("none");
  trial.b.resolve(studio);
  await trial.second;
  assert.equal(trial.current().title, "Web Studio");
  trial.a.resolve(robotics);
  await trial.first;
  assert.deepEqual(trial.current(), { owner: "A", phase: "ready", title: "Robotics Night", busy: false });
});

test("Protecting outcomes alone still permits stale cleanup during B", async () => {
  const trial = startTrial("outcome");
  trial.a.resolve(robotics);
  await trial.first;
  assert.deepEqual(trial.current(), { owner: "B", phase: "waiting", title: "", busy: false });
  assert.deepEqual(trial.trace.slice(-2), [["ignored-result", "A"], ["cleared", "A"]]);
  trial.b.resolve(studio);
  await trial.second;
});

test("Full ownership rejects stale error and cleanup while B is pending", async () => {
  const trial = startTrial("full");
  trial.a.reject(new SyntaxError("Invalid JSON"));
  await trial.first;
  assert.deepEqual(trial.current(), { owner: "B", phase: "waiting", title: "", busy: true });
  assert.deepEqual(trial.trace.slice(-2), [["ignored-error", "A"], ["ignored-cleanup", "A"]]);
  trial.b.resolve(studio);
  await trial.second;
  assert.deepEqual(trial.current(), { owner: "B", phase: "ready", title: "Web Studio", busy: false });
});

test("Full ownership keeps B's success when A completes last", async () => {
  const trial = startTrial("full");
  trial.b.resolve(studio);
  await trial.second;
  const next = trial.current();
  trial.a.resolve(robotics);
  await trial.first;
  assert.equal(trial.current(), next);
  assert.deepEqual(trial.trace.slice(-2), [["ignored-result", "A"], ["ignored-cleanup", "A"]]);
});
