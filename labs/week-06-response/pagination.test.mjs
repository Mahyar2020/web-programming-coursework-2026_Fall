import assert from "node:assert/strict";
import { once } from "node:events";
import { test } from "node:test";
import { iterateEvents, PageProblem } from "./pagination.js";
import { createWorkshopServer } from "./server.mjs";

const event = (title) => ({ id: title, title });

test("Explicit next calls request only the page needed for the next event", async () => {
  const requested = [];
  const trace = [];
  const iterator = iterateEvents(async (cursor) => {
    requested.push(cursor);
    return cursor === null
      ? { events: [event("A"), event("B")], nextCursor: "m2/X+" }
      : { events: [event("C"), event("D")], nextCursor: "p3=K" };
  }, { report: (stage) => trace.push(stage) });
  assert.deepEqual(requested, []);
  assert.deepEqual(await iterator.next(), { value: event("A"), done: false });
  assert.deepEqual(await iterator.next(), { value: event("B"), done: false });
  assert.deepEqual(requested, [null]);
  assert.deepEqual(await iterator.next(), { value: event("C"), done: false });
  assert.deepEqual(requested, [null, "m2/X+"]);
  assert.deepEqual(await iterator.return(), { value: undefined, done: true });
  assert.deepEqual(requested, [null, "m2/X+"]);
  assert.deepEqual(trace, ["request", "page", "request", "page", "closed"]);
});

test("An empty page may have a continuation, while a repeated cursor is rejected before fetching it", async () => {
  const requested = [];
  const titles = [];
  const trace = [];
  await assert.rejects(async () => {
    for await (const value of iterateEvents(async (cursor) => {
      requested.push(cursor);
      return cursor === null
        ? { events: [], nextCursor: "again" }
        : { events: [event("A")], nextCursor: "again" };
    }, { report: (stage) => trace.push(stage) })) {
      titles.push(value.title);
    }
  }, error => error instanceof PageProblem && error.kind === "cycle");
  assert.deepEqual(requested, [null, "again"]);
  assert.deepEqual(titles, ["A"]);
  assert.equal(trace.at(-1), "closed");
});

test("Page shape and a missing terminal cursor cannot silently end iteration", async () => {
  const load = async () => ({ events: [event("A")] });
  await assert.rejects(iterateEvents(load).next(), error => error.kind === "shape");
  let count = 0;
  const iterator = iterateEvents(async () => ({ events: [], nextCursor: String(++count) }));
  await assert.rejects(iterator.next(), error => error.kind === "limit");
  assert.equal(count, 20);
});

test("Cancellation prevents reading a subsequent page", async () => {
  const controller = new AbortController();
  let requests = 0;
  const iterator = iterateEvents(async (_, signal) => {
    assert.equal(signal, controller.signal);
    requests += 1;
    return { events: [event("A")], nextCursor: "next" };
  }, { signal: controller.signal });
  assert.equal((await iterator.next()).value.title, "A");
  controller.abort();
  await assert.rejects(iterator.next(), { name: "AbortError" });
  assert.equal(requests, 1);
});

test("The HTTP fixture preserves opaque cursor values and distinguishes breaking from exhaustion", async () => {
  const server = createWorkshopServer();
  server.listen(0, "127.0.0.1");
  await once(server, "listening");
  const origin = `http://127.0.0.1:${server.address().port}`;
  try {
    for (const take of [3, Infinity]) {
      const cursors = [];
      const titles = [];
      const trace = [];
      for await (const item of iterateEvents(async (cursor) => {
        cursors.push(cursor);
        const url = new URL("/api/event-pages?case=normal", origin);
        if (cursor !== null) url.searchParams.set("cursor", cursor);
        const response = await fetch(url);
        assert.equal(response.status, 200);
        return response.json();
      }, { report: stage => trace.push(stage) })) {
        titles.push(item.title);
        if (titles.length === take) break;
      }
      assert.deepEqual(cursors, [null, "m2/X+", "p3=K"].slice(0, take === 3 ? 2 : 3));
      assert.deepEqual(titles, ["Web Studio", "Robotics Night", "Music Lab", "Design Lab", "Data Clinic"].slice(0, take));
      assert.equal(trace.at(-1), "closed");
    }
  } finally {
    const closed = once(server, "close");
    server.close();
    server.closeAllConnections();
    await closed;
  }
});
