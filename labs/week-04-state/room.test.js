import assert from "node:assert/strict";
import test from "node:test";
import { parseRoomCode, scanRoomNotes, traceSearchPosition } from "./room-model.js";

test("a room code captures building, numeric floor and two-character room", () => {
  assert.deepEqual(parseRoomCode("EN-203"), { ok: true, building: "EN", floor: 2, room: "03" });
  assert.deepEqual(parseRoomCode("SC-030"), { ok: true, building: "SC", floor: 0, room: "30" });
});

test("whole-input and campus rules report the failed field", () => {
  for (const [code, reason] of [
    ["Room EN-203", "shape"],
    ["EN-203\nSC-105", "shape"],
    ["EN-203\n", "shape"],
    ["en-203", "shape"],
    ["XX-203", "building"],
    ["EN-503", "floor"],
    ["EN-200", "room"],
    ["EN-299", "room"],
  ]) {
    assert.deepEqual(parseRoomCode(code), { ok: false, reason });
  }
});

test("scanning returns candidates and their starting positions before applying campus rules", () => {
  const matches = scanRoomNotes("EN-203 / SC-105 / EN-299");
  assert.deepEqual(matches, [
    { code: "EN-203", index: 0 },
    { code: "SC-105", index: 9 },
    { code: "EN-299", index: 18 },
  ]);
  assert.deepEqual(scanRoomNotes("XEN-203 EN-203a"), []);
  assert.deepEqual(matches.filter(({ code }) => parseRoomCode(code).ok).map(({ code }) => code),
    ["EN-203", "SC-105"]);
});

test("a repeated global test advances lastIndex and resets it after failure", () => {
  assert.deepEqual(traceSearchPosition(), [
    { matched: true, lastIndex: 6 },
    { matched: false, lastIndex: 0 },
    { matched: true, lastIndex: 6 },
  ]);
});
