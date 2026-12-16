import assert from "node:assert/strict";
import { once } from "node:events";
import { test } from "node:test";
import { planRetry, retryAfterMs, waitForRetry } from "./retry-policy.js";
import { createWorkshopServer } from "./server.mjs";

const now = Date.parse("Wed, 16 Dec 2026 10:00:00 GMT");

test("Retry-After handles seconds, canonical GMT dates, and missing or malformed values", () => {
  assert.equal(retryAfterMs("0", now), 0);
  assert.equal(retryAfterMs("3", now), 3000);
  assert.equal(retryAfterMs("Wed, 16 Dec 2026 10:00:05 GMT", now), 5000);
  assert.equal(retryAfterMs("Wed, 16 Dec 2026 09:59:59 GMT", now), 0);
  for (const header of [null, "1.5", "-2", "tomorrow", "Wed, 31 Feb 2026 10:00:00 GMT"]) {
    assert.equal(retryAfterMs(header, now), null);
  }
});

test("Retry policy preserves the server delay and stops at the status, attempt, and time boundaries", () => {
  const first = { status: 503, retryAfter: "3", attempt: 1, now, remainingMs: 5000 };
  assert.deepEqual(planRetry(first), { action: "wait", delay: 3000 });
  assert.deepEqual(planRetry({ ...first, retryAfter: "15", status: 429 }), { action: "budget", delay: 15000 });
  assert.deepEqual(planRetry({ ...first, remainingMs: 3000 }), { action: "budget", delay: 3000 });
  assert.deepEqual(planRetry({ ...first, retryAfter: null }), { action: "wait", delay: 250 });
  assert.deepEqual(planRetry({ ...first, status: 404 }), { action: "status" });
  assert.deepEqual(planRetry({ ...first, attempt: 2 }), { action: "limit" });
});

test("Aborting a scheduled wait rejects with the original reason", async () => {
  const controller = new AbortController();
  const waiting = waitForRetry(5000, controller.signal);
  const reason = new DOMException("User canceled", "AbortError");
  controller.abort(reason);
  await assert.rejects(waiting, (error) => error === reason);
  await assert.rejects(waitForRetry(5000, controller.signal), (error) => error === reason);
  await waitForRetry(0, new AbortController().signal);
});

test("Retry fixture returns real status and Retry-After metadata", async () => {
  const server = createWorkshopServer();
  server.listen(0, "127.0.0.1");
  await once(server, "listening");
  const url = `http://127.0.0.1:${server.address().port}/api/retry-events`;
  try {
    for (const [scenario, attempt, status, hint] of [
      ["recover", 1, 503, "3"], ["recover", 2, 200, null],
      ["budget", 1, 429, "15"], ["missing", 1, 404, null], ["exhausted", 2, 503, null],
    ]) {
      const response = await fetch(`${url}?case=${scenario}&attempt=${attempt}`);
      assert.equal(response.status, status);
      assert.equal(response.headers.get("Retry-After"), hint);
      if (status === 200) assert.equal((await response.json()).events[0].title, "Web Studio");
      else await response.text();
    }
  } finally {
    const closed = once(server, "close");
    server.close();
    server.closeAllConnections();
    await closed;
  }
});
