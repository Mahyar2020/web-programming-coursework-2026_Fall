import assert from "node:assert/strict";
import { once } from "node:events";
import { test } from "node:test";
import { createWorkshopServer } from "./server.mjs";

test("Cache fixture validates an unchanged body, then serves the new edition", async t => {
  const server = createWorkshopServer();
  server.listen(0, "127.0.0.1");
  t.after(() => new Promise((resolve, reject) => server.close(error => error ? reject(error) : resolve())));
  await once(server, "listening");
  const origin = `http://127.0.0.1:${server.address().port}`;
  const events = `${origin}/api/cache-events?run=first`;
  const observation = `${origin}/api/cache-observation?run=first`;

  const initial = await fetch(events);
  const firstTag = initial.headers.get("etag");
  assert.equal(initial.status, 200);
  assert.equal(initial.headers.get("cache-control"), "private, max-age=300");
  assert.equal(firstTag, '"campus-r1"');
  assert.deepEqual(await initial.json(), { title: "Web Studio", room: "A" });

  // This is the wire response. The browser lab lets Fetch supply the condition.
  const conditional = { headers: { "If-None-Match": firstTag } };
  const validated = await fetch(events, conditional);
  assert.equal(validated.status, 304);
  assert.equal(validated.headers.get("etag"), firstTag);
  assert.equal(validated.headers.get("cache-control"), "private, max-age=300");
  assert.equal(await validated.text(), "");
  const observed = await fetch(observation);
  assert.equal(observed.headers.get("cache-control"), "no-store");
  assert.deepEqual(await observed.json(), {
    revision: 1, gets: 2, lastStatus: 304, lastTag: firstTag,
  });

  const published = await fetch(`${origin}/api/cache-revision?run=first`, { method: "POST" });
  assert.equal(published.status, 204);
  const changed = await fetch(events, conditional);
  assert.equal(changed.status, 200);
  assert.equal(changed.headers.get("etag"), '"campus-r2"');
  assert.deepEqual(await changed.json(), { title: "Web Studio", room: "B" });
  assert.deepEqual(await (await fetch(observation)).json(), {
    revision: 2, gets: 3, lastStatus: 200, lastTag: firstTag,
  });

  const other = await fetch(`${origin}/api/cache-events?run=second`);
  assert.equal(other.headers.get("etag"), firstTag);
  assert.deepEqual(await other.json(), { title: "Web Studio", room: "A" });
});
