import assert from "node:assert/strict";
import { once } from "node:events";
import { test } from "node:test";
import { createWorkshopServer } from "./server.mjs";

test("The timeline fixture waits before returning an uncached event", async t => {
  const server = createWorkshopServer();
  server.listen(0, "127.0.0.1");
  t.after(() => new Promise(resolve => server.close(resolve)));
  await once(server, "listening");
  const url = `http://127.0.0.1:${server.address().port}/api/timing-event`;
  const start = performance.now();
  const response = await fetch(url);
  assert.ok(performance.now() - start >= 690, "headers arrived before the fixture delay");
  assert.equal(response.status, 200);
  assert.equal(response.headers.get("cache-control"), "no-store");
  assert.deepEqual(await response.json(), { title: "Web Studio", room: "B" });

  const refused = await fetch(url, { method: "POST" });
  assert.equal(refused.status, 405);
  assert.equal(refused.headers.get("allow"), "GET");
  await refused.text();
});
