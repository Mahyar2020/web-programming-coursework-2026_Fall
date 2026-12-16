import assert from "node:assert/strict";
import { once } from "node:events";
import { after, before, test } from "node:test";
import { readEvents, ResponseProblem } from "./lifecycle.js";
import { createWorkshopServer } from "./server.mjs";

const server = createWorkshopServer();
let origin;

before(async () => {
  server.listen(0, "127.0.0.1");
  await once(server, "listening");
  origin = `http://127.0.0.1:${server.address().port}`;
});

after(() => new Promise(resolve => server.close(resolve)));

function observe(scenario) {
  const url = `${origin}/api/clinic-events?case=${scenario}`;
  const trace = [];
  const result = readEvents(url, undefined, (stage, details) => trace.push({ stage, details }));
  return { url, trace, result };
}

const isProblem = kind => error => error instanceof ResponseProblem && error.kind === kind;

test("The redirect and direct HTML reply have the same final type but different routes", async () => {
  const redirected = observe("redirect");
  await assert.rejects(redirected.result, isProblem("media"));
  assert.deepEqual(redirected.trace, [{
    stage: "headers",
    details: {
      status: 200, retryAfter: null, contentType: "text/html; charset=utf-8",
      url: `${origin}/clinic-sign-in`, redirected: true,
    },
  }]);
  const firstHop = await fetch(redirected.url, { redirect: "manual" });
  assert.equal(firstHop.status, 302);
  assert.equal(firstHop.headers.get("location"), "/clinic-sign-in");
  await firstHop.text();

  const fallback = observe("fallback");
  await assert.rejects(fallback.result, isProblem("media"));
  assert.deepEqual(fallback.trace.map(entry => entry.stage), ["headers"]);
  assert.deepEqual(fallback.trace[0].details, {
    status: 200, retryAfter: null, contentType: "text/html; charset=utf-8",
    url: fallback.url, redirected: false,
  });
});

test("A 404 stops at the status check even when the body is JSON", async () => {
  const missing = observe("missing");
  await assert.rejects(missing.result, isProblem("http"));
  assert.deepEqual(missing.trace.map(entry => entry.stage), ["headers"]);
  assert.equal(missing.trace[0].details.status, 404);
  assert.match(missing.trace[0].details.contentType, /^application\/json/);
});

test("Valid JSON with a missing title reaches the contract check after decoding", async () => {
  const shape = observe("shape");
  await assert.rejects(shape.result, isProblem("shape"));
  assert.deepEqual(shape.trace.map(entry => entry.stage), ["headers", "waiting", "decoded"]);
});

test("The same reader accepts a populated list and a valid empty list", async () => {
  assert.deepEqual(await observe("known").result, [{ id: "wc-01", title: "Web Studio" }]);
  assert.deepEqual(await observe("empty").result, []);
});
