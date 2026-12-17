import assert from "node:assert/strict";
import { once } from "node:events";
import { createServer } from "node:http";
import test from "node:test";
import { createApp } from "./app.mjs";
import { createNativeServer } from "./native.mjs";

async function start(server, context) {
  server.listen(0, "127.0.0.1");
  await once(server, "listening");
  context.after(() => new Promise((resolve) => server.close(resolve)));
  return `http://127.0.0.1:${server.address().port}`;
}

test("native listener dispatches by path and method", async (context) => {
  const base = await start(createNativeServer(), context);
  const health = await fetch(`${base}/health?source=lab`);
  assert.equal(health.status, 200);
  assert.deepEqual(await health.json(), { service: "campus-hub", status: "ok" });
  const head = await fetch(`${base}/health`, { method: "HEAD" });
  assert.equal(head.status, 200);
  assert.equal(await head.text(), "");
  assert.equal((await fetch(`${base}/other`)).status, 404);
  const wrong = await fetch(`${base}/health`, { method: "POST" });
  assert.equal(wrong.status, 405);
  assert.equal(wrong.headers.get("allow"), "GET, HEAD");
});

test("Express creates one resource and serves it at the returned Location", async (context) => {
  const logs = [];
  const base = await start(createServer(createApp({ log: (line) => logs.push(JSON.parse(line)) })), context);
  const page = await fetch(base);
  assert.match(await page.text(), /From request to response/);
  const response = await fetch(`${base}/api/events`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ title: " Open Lab ", room: "Lab 110", id: 999 }),
  });
  assert.equal(response.status, 201);
  assert.equal(response.headers.get("location"), "/api/events/2");
  const event = await response.json();
  assert.deepEqual(event, { id: 2, title: "Open Lab", room: "Lab 110" });
  const item = await fetch(new URL(response.headers.get("location"), base));
  assert.deepEqual(await item.json(), event);
  const list = await fetch(`${base}/api/events`);
  assert.equal(list.headers.get("cache-control"), "no-store");
  assert.equal((await list.json()).length, 2);
  assert.equal(logs.find(({ requestId }) => requestId === response.headers.get("x-request-id")).status, 201);
  const separate = await start(createServer(createApp({ log() {} })), context);
  assert.equal((await (await fetch(`${separate}/api/events`)).json()).length, 1);
});

test("each invalid exchange has a distinct response and preserves the event list", async (context) => {
  const base = await start(createServer(createApp({ log() {} })), context);
  const path = `${base}/api/events`;
  const post = (body, contentType = "application/json") => fetch(path, {
    method: "POST", headers: { "Content-Type": contentType }, body,
  });
  const cases = [
    [await post('{"title":'), 400, "invalid_json"],
    [await post(JSON.stringify({ title: "x".repeat(2100) })), 413, "body_too_large"],
    [await post("title=Open+Lab", "text/plain"), 415, "json_required"],
    [await post('"Open Lab"'), 422, "invalid_event"],
    [await post('{"title":"  ","room":"Lab 110"}'), 422, "invalid_event"],
    [await post(JSON.stringify({ title: "x".repeat(81), room: "Lab 110" })), 422, "invalid_event"],
    [await fetch(`${path}/999`), 404, "event_not_found"],
    [await fetch(`${base}/api/other`), 404, "route_not_found"],
    [await fetch(path, { method: "PUT" }), 405, "method_not_allowed"],
  ];
  for (const [response, status, code] of cases) {
    assert.equal(response.status, status);
    assert.match(response.headers.get("content-type"), /^application\/problem\+json\b/);
    const body = await response.json();
    assert.equal(body.status, status);
    assert.equal(body.code, code);
    assert.equal(body.requestId, response.headers.get("x-request-id"));
    if (status === 405) assert.equal(response.headers.get("allow"), "GET, HEAD, POST");
  }
  assert.equal((await (await fetch(path)).json()).length, 1);
});
