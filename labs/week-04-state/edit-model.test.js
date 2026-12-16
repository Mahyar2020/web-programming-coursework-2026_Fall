import assert from "node:assert/strict";
import test from "node:test";
import { applyEventEdit } from "./edit-model.js";

const initial = Object.freeze({ id: "0042", title: "Robotics Night", seats: 3, note: "Bring a laptop." });

test("omitted fields keep their values and the event identifier stays a string", () => {
  assert.deepEqual(applyEventEdit(initial, "{}"), { ok: true, event: initial });
  assert.deepEqual(applyEventEdit(initial, '{"seats":1}'), {
    ok: true,
    event: { ...initial, seats: 1 },
  });
});

test("null clears the note and zero replaces the seat count", () => {
  const result = applyEventEdit(initial, '{"note":null,"seats":0}');
  assert.deepEqual(result, { ok: true, event: { ...initial, seats: 0, note: null } });
  assert.notEqual(result.event, initial);
  assert.equal(initial.seats, 3);
});

test("an empty string remains an explicit note value", () => {
  assert.deepEqual(applyEventEdit(initial, '{"note":""}'), {
    ok: true,
    event: { ...initial, note: "" },
  });
});

test("an invalid seat count rejects the full edit, including a valid note change", () => {
  for (const invalid of ['"0"', "-1", "0.5", "null", "9007199254740992"]) {
    assert.deepEqual(applyEventEdit(initial, `{"note":null,"seats":${invalid}}`), {
      ok: false,
      reason: "seats",
    });
  }
  assert.equal(initial.note, "Bring a laptop.");
});

test("syntax, top-level shape, unsupported keys, and note type are diagnosed", () => {
  for (const [text, reason] of [
    ['{"note":undefined}', "syntax"],
    ["null", "shape"],
    ["[]", "shape"],
    ['{"title":"A different event"}', "field"],
    ['{"note":false}', "note"],
  ]) {
    assert.deepEqual(applyEventEdit(initial, text), { ok: false, reason });
  }
});
