import assert from "node:assert/strict";
import test from "node:test";
import { parseEvents } from "./boundary";
import { filterEvents, indexBy, seatsRemaining } from "./model";
import type { EventRecord } from "./types";

const event: EventRecord = {
  id: "evt-1", title: "Typed Web Lab", category: "academic", date: "2026-12-12T10:00:00Z",
  capacity: 30, registered: 24, description: "Practice module and type boundaries.",
};

test("derives seats without producing a negative value", () => {
  assert.equal(seatsRemaining(event), 6);
  assert.equal(seatsRemaining({ ...event, registered: 40 }), 0);
});

test("filters by a literal category", () => {
  assert.equal(filterEvents([event], "academic").length, 1);
  assert.equal(filterEvents([event], "career").length, 0);
});

test("generic indexBy preserves the key and value types", () => {
  assert.equal(indexBy([event], (item) => item.id).get("evt-1")?.title, "Typed Web Lab");
});

test("accepts valid unknown data and rejects invalid data", () => {
  assert.deepEqual(parseEvents([event]), [event]);
  assert.throws(() => parseEvents(event), TypeError);
  assert.throws(() => parseEvents([event, undefined]), TypeError);
  assert.throws(() => parseEvents(new Array<unknown>(1)), TypeError);
  assert.throws(() => parseEvents([{ ...event, capacity: "thirty" }]), TypeError);
  assert.throws(() => parseEvents([{ ...event, date: "not a date" }]), TypeError);
  assert.throws(() => parseEvents([{ ...event, category: "sports" }]), TypeError);
  // TODO 12 evidence: reject negative registration and overbooking.

test("accepts valid unknown data and rejects invalid data", () => {
  assert.deepEqual(parseEvents([event]), [event]);

  assert.throws(
    () => parseEvents([{ ...event, capacity: "thirty" }]),
    TypeError
  );

  // Kesirli kapasite değerinin reddedildiğini kontrol eder.
  assert.throws(
    () => parseEvents([{ ...event, capacity: 10.5 }]),
    TypeError
  );

  // Negatif kayıt sayısını kontrol eder.
  assert.throws(
    () => parseEvents([{ ...event, registered: -1 }]),
    TypeError
  );

  // Kapasite aşımını kontrol eder.
  assert.throws(
    () => parseEvents([{ ...event, capacity: 10, registered: 11 }]),
    TypeError
  );
});

  assert.throws(() => parseEvents([{ ...event, registered: -1 }]), TypeError);
  assert.throws(
    () => parseEvents([{ ...event, capacity: 10, registered: 11 }]),
    TypeError,
  );
  assert.deepEqual(parseEvents([{ ...event, registered: event.capacity }]), [
    { ...event, registered: event.capacity },
  ]);
});
