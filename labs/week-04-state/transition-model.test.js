import assert from "node:assert/strict";
import test from "node:test";
import { describeInterval } from "./transition-model.js";

const zone = "America/New_York";
const part = (parts, type) => parts.find(item => item.type === type).value;

test("the spring clock skips an hour in one elapsed minute", () => {
  const { startParts, endParts, elapsedMinutes } = describeInterval(
    "2026-03-08T06:59:00Z", "2026-03-08T07:00:00Z", "en-GB", zone
  );
  assert.equal(part(startParts, "hour"), "01");
  assert.equal(part(startParts, "minute"), "59");
  assert.equal(part(endParts, "hour"), "03");
  assert.equal(part(endParts, "minute"), "00");
  assert.equal(elapsedMinutes, 1);
});

test("the two autumn 01:30 readings are an hour apart", () => {
  const { startParts, endParts, elapsedMinutes } = describeInterval(
    "2026-11-01T05:30:00Z", "2026-11-01T06:30:00Z", "en-GB", zone
  );
  for (const parts of [startParts, endParts]) {
    assert.equal(part(parts, "hour"), "01");
    assert.equal(part(parts, "minute"), "30");
  }
  assert.equal(part(startParts, "timeZoneName"), "GMT-4");
  assert.equal(part(endParts, "timeZoneName"), "GMT-5");
  assert.equal(elapsedMinutes, 60);
});

test("09:00 on successive dates spanning the spring change is 23 hours", () => {
  const { startParts, endParts, elapsedMinutes } = describeInterval(
    "2026-03-07T14:00:00Z", "2026-03-08T13:00:00Z", "tr-TR", zone
  );
  assert.equal(part(startParts, "day"), "07");
  assert.equal(part(endParts, "day"), "08");
  assert.equal(part(startParts, "hour"), "09");
  assert.equal(part(endParts, "hour"), "09");
  assert.equal(elapsedMinutes, 23 * 60);
});

test("time zone changes presentation but not elapsed minutes", () => {
  const start = "2026-11-01T05:30:00Z";
  const end = "2026-11-01T06:30:00Z";
  const utc = describeInterval(start, end, "en-GB", "UTC");
  const newYork = describeInterval(start, end, "en-GB", zone);
  assert.equal(part(utc.startParts, "hour"), "05");
  assert.equal(utc.elapsedMinutes, newYork.elapsedMinutes);
});

test("the input contract rejects a bare local time", () => {
  assert.throws(() => describeInterval(
    "2026-11-01T01:30:00", "2026-11-01T06:30:00Z", "en-GB", zone
  ), RangeError);
});
