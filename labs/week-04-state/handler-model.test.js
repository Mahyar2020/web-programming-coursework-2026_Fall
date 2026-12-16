import assert from "node:assert/strict";
import test from "node:test";
import { handlersWithId, handlersWithLet, handlersWithVar } from "./handler-model.js";

const makeEvents = () => [{ id: "robotics" }, { id: "web" }, { id: "music" }];

test("var callbacks read the one loop index after the loop ends", () => {
  const callbacks = handlersWithVar(makeEvents());
  assert.deepEqual(
    callbacks.map(callback => callback()),
    [{ key: 3, event: undefined }, { key: 3, event: undefined }, { key: 3, event: undefined }],
  );
});

test("let callbacks preserve positions but read the current list at those positions", () => {
  const events = makeEvents();
  const callbacks = handlersWithLet(events);
  assert.deepEqual(callbacks.map(callback => callback().event.id), ["robotics", "web", "music"]);
  events.reverse();
  assert.deepEqual(callbacks[0](), { key: 0, event: { id: "music" } });
});

test("ID callbacks find the same record after reordering and detect a removed record", () => {
  const events = makeEvents();
  const callbacks = handlersWithId(events);
  events.reverse();
  assert.deepEqual(callbacks[0](), { key: "robotics", event: { id: "robotics" } });
  events.pop();
  assert.deepEqual(callbacks[0](), { key: "robotics", event: undefined });
});
