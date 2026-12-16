import assert from "node:assert/strict";
import test from "node:test";
import { compareReplacements, formatRoomLabels } from "./replacement-model.js";

const sign = "A.1 | A.1 | AB1";

test("a string search matches the dot literally and can replace the first or all matches", () => {
  assert.deepEqual(compareReplacements(sign, "A.1", "West"), {
    first: "West | A.1 | AB1",
    all: "West | West | AB1",
    literal: "West | West | AB1",
    offsets: [0, 6],
  });
});

test("a template expands the matched-text token and the callback preserves it", () => {
  assert.deepEqual(compareReplacements(sign, "A.1", "[$&]"), {
    first: "[A.1] | A.1 | AB1",
    all: "[A.1] | [A.1] | AB1",
    literal: "[$&] | [$&] | AB1",
    offsets: [0, 6],
  });
});

test("doubled dollar signs expand only in string replacements", () => {
  const { all, literal } = compareReplacements("fee / fee", "fee", "$$5");
  assert.equal(all, "$5 / $5");
  assert.equal(literal, "$$5 / $$5");
});

test("a missing match or an empty search keeps the sign unchanged", () => {
  for (const search of ["", "B.3"]) {
    assert.deepEqual(compareReplacements(sign, search, "West"), {
      first: sign,
      all: sign,
      literal: sign,
      offsets: [],
    });
  }
});

test("a global room pattern passes each capture to the formatter", () => {
  assert.equal(
    formatRoomLabels("Meet in EN-203 or SC-114. EN-203X stays."),
    "Meet in EN / 2 / 03 or SC / 1 / 14. EN-203X stays."
  );
});
