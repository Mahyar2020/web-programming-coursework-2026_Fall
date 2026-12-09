import assert from "node:assert/strict";
import { once } from "node:events";
import { fileURLToPath } from "node:url";
import { createStaticServer } from "./serve-static.mjs";
import { parseEvents, seatsRemaining, selectEvents } from "../labs/foundations-clinic/model.js";

const root = fileURLToPath(new URL("../labs/foundations-clinic/", import.meta.url));
const server = createStaticServer(root);
server.listen(0, "127.0.0.1");
await once(server, "listening");
const base = `http://127.0.0.1:${server.address().port}/`;
try {
  const document = await fetch(base);
  assert.equal(document.status, 200);
  assert.match(await document.text(), /<label for="minimum"/);
  for (const path of ["app.js", "model.js", "styles.css"]) {
    const file = await fetch(new URL(path, base));
    assert.equal(file.status, 200, path);
    await file.text();
  }
  const response = await fetch(new URL("events.json", base));
  assert.equal(response.status, 200);
  assert.match(response.headers.get("content-type"), /^application\/json/);
  const events = parseEvents(await response.json());
  assert.deepEqual(events.map(seatsRemaining), [5, 2, 0]);
  assert.deepEqual(selectEvents(events, 2).map((event) => event.id), ["web", "data"]);
  assert.deepEqual(selectEvents(events, 6), []);
  assert.equal(selectEvents(events, 0).length, 3);
  assert.throws(() => selectEvents(events, NaN), RangeError);
  for (const invalid of [
    { ...events[0], capacity: "16" },
    { ...events[0], registered: 17 },
    { ...events[0], registered: 1.5 },
  ]) assert.throws(() => parseEvents([invalid]), TypeError);
  assert.throws(() => parseEvents([events[0], events[0]]), TypeError);
  const missing = await fetch(new URL("missing-events.json", base));
  assert.equal(missing.status, 404);
  await missing.text();
} finally {
  await new Promise((resolve, reject) =>
    server.close((error) => error ? reject(error) : resolve()),
  );
}
console.log("Foundations clinic passed: files, HTTP, fixture validation and filtering.");
