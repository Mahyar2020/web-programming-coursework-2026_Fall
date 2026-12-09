import assert from "node:assert/strict";
import { test } from "node:test";
import { parseSeatRequest, previewSeats } from "./seat-check.js";

test("blank and non-text are distinct, and no input is implicitly coerced", () => {
  for (const value of [3, null, undefined, [], {}]) {
    assert.deepEqual(parseSeatRequest(value), { ok: false, reason: "not-text" });
  }
  for (const value of ["", " \t\n "]) {
    assert.deepEqual(parseSeatRequest(value), { ok: false, reason: "blank" });
  }
});

test("only ASCII decimal digits are accepted after trimming", () => {
  for (const value of ["+2", "-2", "2.0", "0x2", "1e0", "2 seats", "٢", "1 2", "2_0"]) {
    assert.deepEqual(parseSeatRequest(value), { ok: false, reason: "syntax" });
  }
  assert.deepEqual(parseSeatRequest(" 003 "), { ok: true, requested: 3 });
});

test("a representable Number is not necessarily a safe integer", () => {
  for (const value of ["9007199254740992", "9007199254740993", "9".repeat(400)]) {
    assert.deepEqual(parseSeatRequest(value), { ok: false, reason: "unsafe" });
  }
  assert.equal(Number("9007199254740992"), Number("9007199254740993"));
  assert.deepEqual(parseSeatRequest("9007199254740991"), { ok: false, reason: "range" });
});

test("a request must be between one and eight inclusive", () => {
  for (const value of [0, 9]) {
    assert.deepEqual(parseSeatRequest(String(value)), { ok: false, reason: "range" });
  }
  for (const value of [1, 8]) {
    assert.deepEqual(parseSeatRequest(String(value)), { ok: true, requested: value });
  }
});

test("equality fits and zero is a legitimate calculation result", () => {
  assert.deepEqual(previewSeats("3", 3), { kind: "fits", requested: 3, remaining: 0 });
  assert.deepEqual(previewSeats("1", 3), { kind: "fits", requested: 1, remaining: 2 });
});

test("a valid request can exceed availability without being invalid input", () => {
  assert.deepEqual(previewSeats("4", 3), { kind: "not-enough", requested: 4, shortBy: 1 });
  assert.deepEqual(previewSeats("1", 0), { kind: "not-enough", requested: 1, shortBy: 1 });
  assert.deepEqual(previewSeats("9", 3), { kind: "invalid", reason: "range" });
});

test("bad model data is a different failure from a normal rejected request", () => {
  for (const value of [-1, 2.5, "3", undefined, NaN, Infinity, 9007199254740992]) {
    assert.throws(() => previewSeats("1", value), RangeError);
  }
});
