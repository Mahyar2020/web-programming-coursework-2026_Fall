import test from "node:test";
import assert from "node:assert/strict";
import { fetchEvents, HttpError, retryDelay, validateEvents } from "./api.js";

const validEvents = [{ id: "one", title: "One", category: "Technology", capacity: 10, registered: 4, startsAt: "2026-12-08T18:30:00+03:00" }];

function response({ ok = true, status = 200, statusText = "OK", contentType = "application/json", body = validEvents } = {}) {
  return { ok, status, statusText, headers: new Headers({ "content-type": contentType }), json: async () => body };
}

test("fetchEvents accepts a successful JSON response that matches the contract", async () => {
  const events = await fetchEvents({ fetchImpl: async () => response() });
  assert.deepEqual(events, validEvents);
});

test("fetchEvents turns an unsuccessful HTTP response into HttpError", async () => {
  await assert.rejects(() => fetchEvents({ fetchImpl: async () => response({ ok: false, status: 503, statusText: "Service Unavailable" }) }), (error) => error instanceof HttpError && error.status === 503);
});

test("fetchEvents rejects a non-JSON response before parsing", async () => {
  await assert.rejects(() => fetchEvents({ fetchImpl: async () => response({ contentType: "text/html" }) }), /Expected JSON/);
});

test("validateEvents rejects malformed boundary data", () => {
  assert.throws(() => validateEvents([{ title: "Missing required fields" }]), /data contract/);
});

test("an aborted fetch rejection remains distinguishable", async () => {
  const abortError = new DOMException("Stopped", "AbortError");
  await assert.rejects(() => fetchEvents({ fetchImpl: async () => { throw abortError; } }), (error) => error.name === "AbortError");
});

test("retryDelay applies a capped exponential interval with bounded jitter", () => {
  assert.equal(retryDelay(0, { base: 200, cap: 1000, random: () => 0 }), 100);
  assert.equal(retryDelay(3, { base: 200, cap: 1000, random: () => 1 }), 1000);
});
