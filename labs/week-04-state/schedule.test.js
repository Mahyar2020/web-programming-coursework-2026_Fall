import assert from "node:assert/strict";
import test from "node:test";
import { eventClock, findEvents, parseUtcSeconds, searchKey } from "./schedule-model.js";

test("search normalizes canonical spellings and applies Turkish casing", () => {
  assert.equal(searchKey("  I\u0307LETI\u0307S\u0327I\u0307M  ", "tr-TR"), "iletişim");
  assert.equal(searchKey("IŞIK", "tr-TR"), "ışık");
  assert.notEqual(searchKey("IŞIK", "tr-TR"), searchKey("İŞİK", "tr-TR"));
});

test("search keeps original records and treats user query as literal text", () => {
  const event = { title: "İLETİŞİM Atölyesi" };
  assert.equal(findEvents([event], "iletişim", "tr-TR")[0], event);
  assert.deepEqual(findEvents([event], ".", "tr-TR"), []);
  assert.equal(findEvents([event], "   ", "tr-TR").length, 1);
});

test("parser accepts canonical UTC seconds and rejects invalid dates or other shapes", () => {
  assert.equal(parseUtcSeconds("2026-12-16T22:30:00Z").toISOString(), "2026-12-16T22:30:00.000Z");
  for (const value of ["2026-12-16", "2026-12-16T22:30:00", "2026-02-30T22:30:00Z", "2026-12-16T24:00:00Z", null]) {
    assert.throws(() => parseUtcSeconds(value), RangeError);
  }
});

test("midnight rollover changes local date parts while preserving the instant", () => {
  const instant = parseUtcSeconds("2026-12-16T22:30:00Z");
  const time = instant.getTime();
  const parts = zone => Object.fromEntries(eventClock(instant, "tr-TR", zone).map(part => [part.type, part.value]));
  const utc = parts("UTC");
  const istanbul = parts("Europe/Istanbul");
  assert.deepEqual([utc.day, utc.hour, utc.minute], ["16", "22", "30"]);
  assert.deepEqual([istanbul.day, istanbul.hour, istanbul.minute], ["17", "01", "30"]);
  assert.equal(instant.getTime(), time);
});
