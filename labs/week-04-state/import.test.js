import assert from "node:assert/strict";
import test from "node:test";
import { importEvents } from "./import-model.js";

const event = { id: "0042", title: "Robotics night", seats: 0, startsAt: "2026-12-16T22:30:00Z" };
const batch = events => JSON.stringify({ version: 1, events });

test("accepts zero seats and preserves a string identifier without importing extra fields", () => {
  assert.deepEqual(importEvents(batch([{ ...event, note: "draft" }])), { ok: true, events: [event] });
  assert.deepEqual(importEvents(batch([])), { ok: true, events: [] });
});

test("distinguishes malformed text, the wrong record shape and an unsupported version", () => {
  assert.deepEqual(importEvents('{"version":1,"events":[}'), { ok: false, reason: "syntax", path: "$" });
  assert.deepEqual(importEvents("null"), { ok: false, reason: "object", path: "$" });
  assert.deepEqual(importEvents('{"version":2,"events":[]}'), { ok: false, reason: "version", path: "version" });
  assert.deepEqual(importEvents('{"version":1,"events":{}}'), { ok: false, reason: "array", path: "events" });
});

test("rejects a repeated ID or invalid later record without returning a partial batch", () => {
  assert.deepEqual(importEvents(batch([event, event])), { ok: false, reason: "duplicate", path: "events[1].id" });
  assert.deepEqual(importEvents(batch([event, { ...event, id: "garden", seats: "4" }])),
    { ok: false, reason: "seats", path: "events[1].seats" });
});

test("checks ID, title, seat range and timestamp independently", () => {
  for (const [field, value, reason] of [
    ["id", 42, "id"],
    ["title", " ", "title"],
    ["seats", -1, "seats"],
    ["seats", Number.MAX_SAFE_INTEGER + 1, "seats"],
    ["startsAt", "2026-02-30T22:30:00Z", "date"],
  ]) {
    assert.deepEqual(importEvents(batch([{ ...event, [field]: value }])),
      { ok: false, reason, path: `events[0].${field}` });
  }
});
