import assert from "node:assert/strict";
import { once } from "node:events";
import { test } from "node:test";
import { readEventLines, StreamProblem } from "./ndjson.js";
import { createWorkshopServer } from "./server.mjs";

const encode = (text) => new TextEncoder().encode(text);
const first = '{"id":"a","title":"Web Studio"}\n';
const second = '{"id":"b","title":"Göl Atölyesi"}\r\n';

function streamFrom(parts) {
  return new ReadableStream({
    start(controller) {
      for (const part of parts) controller.enqueue(part);
      controller.close();
    },
  });
}

function inspect(stream) {
  const titles = [];
  const progress = [];
  const result = readEventLines(stream, {
    onEvent: ({ title }) => titles.push(title),
    onProgress: (state) => progress.push(state),
  });
  return { result, titles, progress };
}

test("Record framing survives both one-byte chunks and multiple records in a chunk", async () => {
  const bytes = encode(first + second);
  for (const parts of [[bytes], Array.from(bytes, byte => new Uint8Array([byte]))]) {
    const stream = streamFrom(parts);
    const trial = inspect(stream);
    await trial.result;
    assert.deepEqual(trial.titles, ["Web Studio", "Göl Atölyesi"]);
    assert.deepEqual(trial.progress.at(-1), { bytes: bytes.length, pending: "" });
    assert.equal(stream.locked, false);
  }
});

test("A valid JSON object without the required final newline stays unpublished", async () => {
  const stream = streamFrom([encode(first + second.trimEnd())]);
  const trial = inspect(stream);
  await assert.rejects(trial.result, error => error instanceof StreamProblem && error.kind === "framing");
  assert.deepEqual(trial.titles, ["Web Studio"]);
  assert.equal(stream.locked, false);
});

test("A dangling UTF-8 byte fails when flushed; a malformed line and an overlong prefix are separate failures", async () => {
  for (const [parts, kind] of [
    [[encode(first), new Uint8Array([0xc3])], "encoding"],
    [[encode(first + '{\n')], "syntax"],
    [[encode(first + '{"title":5}\n')], "shape"],
    [[encode(first + "x".repeat(4097))], "length"],
  ]) {
    const trial = inspect(streamFrom(parts));
    await assert.rejects(trial.result, error => error.kind === kind);
    assert.deepEqual(trial.titles, ["Web Studio"]);
  }
});

test("A framing-stage failure cancels unread data and releases the lock", async () => {
  let canceled = false;
  const stream = new ReadableStream({
    start(controller) { controller.enqueue(encode("{\n")); },
    cancel() { canceled = true; },
  });
  await assert.rejects(inspect(stream).result, error => error.kind === "syntax");
  assert.equal(canceled, true);
  assert.equal(stream.locked, false);
});

test("The HTTP fixture publishes exactly one record per controlled delivery", { timeout: 5000 }, async () => {
  const server = createWorkshopServer();
  server.listen(0, "127.0.0.1");
  await once(server, "listening");
  const origin = `http://127.0.0.1:${server.address().port}`;
  try {
    const response = await fetch(`${origin}/api/stream-events?run=stream-test&case=complete`);
    assert.match(response.headers.get("Content-Type"), /^application\/x-ndjson/);
    const gates = response.headers.get("X-Workshop-Gates").split(",").map(Number);
    const titles = [];
    const waiting = gates.map(() => Promise.withResolvers());
    const result = readEventLines(response.body, {
      onEvent: ({ title }) => titles.push(title),
      onProgress: ({ bytes }) => {
        for (const [index, gate] of gates.entries()) {
          if (bytes >= gate) waiting[index].resolve();
        }
      },
    });
    const release = () => fetch(`${origin}/api/release?run=stream-test`, { method: "POST" });
    await waiting[0].promise;
    assert.deepEqual(titles, ["Web Studio"]);
    assert.equal((await release()).status, 204);
    await waiting[1].promise;
    assert.deepEqual(titles, ["Web Studio", "Göl Atölyesi"]);
    assert.equal((await release()).status, 204);
    await result;
    assert.deepEqual(titles, ["Web Studio", "Göl Atölyesi", "Music Lab"]);
    assert.equal((await release()).status, 404);
  } finally {
    const closed = once(server, "close");
    server.close();
    server.closeAllConnections();
    await closed;
  }
});
