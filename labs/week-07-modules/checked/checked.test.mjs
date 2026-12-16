import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { readFile } from "node:fs/promises";
import { test } from "node:test";
import { fileURLToPath } from "node:url";
import { seatsRemaining } from "../model.js";
import { readSeatCounts, SeatFieldError } from "./data.js";

const compiler = fileURLToPath(new URL("../../../node_modules/typescript/bin/tsc", import.meta.url));

function typecheck(name) {
  const config = fileURLToPath(new URL(name, import.meta.url));
  return spawnSync(process.execPath, [compiler, "--project", config, "--pretty", "false"], {
    encoding: "utf8",
  });
}

async function fixture(name) {
  return JSON.parse(await readFile(new URL(`./data/${name}.json`, import.meta.url), "utf8"));
}

test("The JavaScript project checks cleanly and the deliberate errors remain detectable", () => {
  const application = typecheck("tsconfig.json");
  assert.equal(application.status, 0, application.stdout + application.stderr);
  assert.equal(application.stdout.trim(), "");

  const diagnostic = typecheck("tsconfig.diagnostic.json");
  assert.notEqual(diagnostic.status, 0);
  const codes = Array.from(diagnostic.stdout.matchAll(/error (TS\d+)/g), match => match[1]);
  assert.deepEqual(codes.sort(), ["TS2322", "TS2345"], diagnostic.stdout + diagnostic.stderr);
});

test("Numeric JSON passes the field and domain checks", async () => {
  const seats = readSeatCounts(await fixture("numeric"));
  assert.deepEqual(seats, { capacity: 12, registered: 7 });
  assert.equal(seatsRemaining(seats), 5);
});

test("The runtime reader rejects a string count and missing object fields", async () => {
  const input = await fixture("string-count");
  assert.throws(() => readSeatCounts(input), error =>
    error instanceof SeatFieldError && error.message === "registered: expected a number.");
  assert.throws(() => readSeatCounts(null), SeatFieldError);
  assert.throws(() => readSeatCounts({ registered: 7 }), SeatFieldError);
});

test("Numeric fields alone do not establish the seat count invariant", async () => {
  const seats = readSeatCounts(await fixture("invalid-counts"));
  assert.deepEqual(seats, { capacity: 12, registered: 13 });
  assert.throws(() => seatsRemaining(seats), RangeError);
});
