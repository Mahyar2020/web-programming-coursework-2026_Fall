import assert from "node:assert/strict";
import { once } from "node:events";
import { createJourneyServer } from "../labs/week-01-http/server.mjs";

const server = createJourneyServer();
server.listen(0, "127.0.0.1");
await once(server, "listening");
const base = `http://127.0.0.1:${server.address().port}`;
const get = (path, options) => fetch(new URL(path, base), options);

try {
  for (const prefix of ["", "/tr"]) {
    const redirect = await get(`${prefix}/start`, { redirect: "manual" });
    assert.equal(redirect.status, 302);
    const location = redirect.headers.get("location");
    assert.equal(location, `${prefix}/lab/?topic=web#network`);
    await redirect.text();
    const document = await get(location);
    assert.equal(document.status, 200);
    assert.match(document.headers.get("content-type"), /^text\/html\b/);
    assert.match(await document.text(), /id="network"/);
  }
  for (const [path, type] of [["/styles.css", "text/css"], ["/app.js", "text/javascript"]]) {
    const asset = await get(path);
    assert.equal(asset.status, 200);
    assert.ok(asset.headers.get("content-type").startsWith(type));
    await asset.text();
  }
  const url = "/api/events?topic=web#client-only";
  const first = await get(url);
  assert.equal(first.status, 200);
  assert.match(first.headers.get("content-type"), /^application\/json\b/);
  assert.equal(first.headers.get("cache-control"), "no-cache");
  const tag = first.headers.get("etag");
  assert.match(tag, /^"[a-f0-9]+"$/);
  assert.deepEqual(await first.json(), {
    requestTarget: "/api/events?topic=web",
    events: ["Accessible Web Studio"],
  });
  const same = await get(url, { headers: { "If-None-Match": tag } });
  assert.equal(same.status, 304);
  assert.equal(same.headers.get("etag"), tag);
  assert.equal((await same.arrayBuffer()).byteLength, 0);
  const different = await get("/api/events?topic=all", { headers: { "If-None-Match": tag } });
  assert.equal(different.status, 200);
  assert.notEqual(different.headers.get("etag"), tag);
  assert.deepEqual((await different.json()).events, []);
  const head = await get(url, { method: "HEAD" });
  assert.equal(head.status, 200);
  assert.equal(head.headers.get("etag"), tag);
  assert.equal(await head.text(), "");
  const missing = await get("/missing-event");
  assert.equal(missing.status, 404);
  await missing.text();
  const wrongMethod = await get(url, { method: "POST" });
  assert.equal(wrongMethod.status, 405);
  assert.equal(wrongMethod.headers.get("allow"), "GET, HEAD");
  await wrongMethod.text();
} finally {
  await new Promise((resolve, reject) =>
    server.close((error) => error ? reject(error) : resolve()),
  );
}
console.log("HTTP journey passed: 302, query and fragment, 200, validator, bodyless 304, HEAD, 404 and 405.");
