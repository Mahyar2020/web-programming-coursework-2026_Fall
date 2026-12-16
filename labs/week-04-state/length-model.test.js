import assert from "node:assert/strict";
import test from "node:test";
import { measureTitle } from "./length-model.js";

const title = "A\u0301\u{1F469}\u200D\u{1F4BB}\u{1F39F}!";

test("mixed text has 19 bytes, 10 code units, seven code points, and four clusters", () => {
  const result = measureTitle(title, 3);
  assert.deepEqual([result.bytes, result.codeUnits, result.codePoints, result.clusters.length], [19, 10, 7, 4]);
  assert.deepEqual(result.clusters, ["A\u0301", "👩‍💻", "🎟", "!"]);
});

test("a three-cluster preview preserves full symbols while a three-unit cut splits one", () => {
  const result = measureTitle(title, 3);
  assert.equal(result.preview, "A\u0301👩‍💻🎟");
  assert.equal(result.codeUnitCut, "A\u0301\uD83D");
  assert.equal(result.preview.isWellFormed(), true);
  assert.equal(result.codeUnitCut.isWellFormed(), false);
});

test("precomposed and decomposed café have the same cluster count and different byte counts", () => {
  const precomposed = measureTitle("Café", 4);
  const decomposed = measureTitle("Cafe\u0301", 4);
  assert.equal(precomposed.bytes, 5);
  assert.equal(decomposed.bytes, 6);
  assert.equal(precomposed.clusters.length, decomposed.clusters.length);
  assert.equal(decomposed.preview, "Cafe\u0301");
});

test("an empty title and a zero limit produce empty previews", () => {
  assert.equal(measureTitle(title, 0).preview, "");
  assert.deepEqual(measureTitle("", 3), {
    bytes: 0,
    codeUnits: 0,
    codePoints: 0,
    clusters: [],
    preview: "",
    codeUnitCut: "",
  });
});

test("a limit above the cluster count returns all text and negative limits fail", () => {
  assert.equal(measureTitle(title, 10).preview, title);
  assert.throws(() => measureTitle(title, -1), RangeError);
});
