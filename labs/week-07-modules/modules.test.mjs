import assert from "node:assert/strict";
import { once } from "node:events";
import { test } from "node:test";
import { fileURLToPath } from "node:url";
import { createStaticServer } from "../../scripts/serve-static.mjs";
import { evaluationLog } from "./evidence.js";

test("The static server distinguishes a missing file from an unacceptable module media type", async t => {
  const directory = fileURLToPath(new URL(".", import.meta.url));
  const server = createStaticServer(directory);
  server.listen(0, "127.0.0.1");
  t.after(() => new Promise(resolve => server.close(resolve)));
  await once(server, "listening");
  const origin = `http://127.0.0.1:${server.address().port}`;

  const missing = await fetch(`${origin}/missing-model.js`);
  assert.equal(missing.status, 404);
  await missing.text();

  const media = await fetch(`${origin}/cases/wrong-type.txt`);
  assert.equal(media.status, 200);
  assert.match(media.headers.get("content-type"), /^text\/plain/);
  assert.match(await media.text(), /export const available/);

  const model = await fetch(`${origin}/model.js`);
  assert.equal(model.status, 200);
  assert.match(model.headers.get("content-type"), /^text\/javascript/);
  assert.match(await model.text(), /export function seatsRemaining/);
});

test("Unresolved paths and unlinked names do not start the importing module's body", async () => {
  const before = evaluationLog();
  await assert.rejects(import("./cases/missing-dependency.js"), { code: "ERR_MODULE_NOT_FOUND" });
  await assert.rejects(import("./cases/wrong-export.js"), error =>
    error instanceof SyntaxError && /remainingSeats/.test(error.message));
  assert.deepEqual(evaluationLog(), before);
});

test("A linked module can fail after its first top-level statement", async () => {
  const before = evaluationLog();
  await assert.rejects(import("./cases/runtime-error.js"), {
    name: "RangeError",
    message: "Expected whole seat counts with 0 <= registered <= capacity.",
  });
  assert.deepEqual(evaluationLog(), [...before, "runtime-error.js"]);
});

test("Repeated import shares the evaluated preview module", async () => {
  const before = evaluationLog();
  const first = await import("./cases/preview.js");
  const second = await import("./cases/preview.js");
  assert.equal(first.available, 5);
  assert.equal(second, first);
  assert.deepEqual(evaluationLog(), [...before, "preview.js"]);
});
