import assert from "node:assert/strict";
import test from "node:test";
import { countSeats, countSeatsWithStack, emptyProgramme, programme } from "./programme-tree.js";

test("both traversals visit the programme in depth-first order and total five seats", () => {
  for (const count of [countSeats, countSeatsWithStack]) {
    const visited = [];
    assert.equal(count(programme, id => visited.push(id)), 5);
    assert.deepEqual(visited, ["campus", "engineering", "robotics", "web", "arts", "orchestra"]);
  }
});

test("an empty group and a sold-out event both contribute zero", () => {
  for (const count of [countSeats, countSeatsWithStack]) {
    assert.equal(count(emptyProgramme), 0);
    assert.equal(count({ id: "orchestra", seats: 0 }), 0);
  }
});

test("the explicit stack can walk a deep chain without recursive calls", () => {
  let root = { id: "event", seats: 3 };
  for (let index = 0; index < 12_000; index += 1) {
    root = { id: "group", children: [root] };
  }
  assert.equal(countSeatsWithStack(root), 3);
});
