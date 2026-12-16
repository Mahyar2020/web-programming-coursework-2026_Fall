import assert from "node:assert/strict";
import { test } from "node:test";
import { startEventPanel } from "./panel.js";

const title = "Web Studio";
const entrance = "Step-free entrance on the east side.";

function arrange() {
  const event = Promise.withResolvers();
  const notice = Promise.withResolvers();
  const started = [];
  const snapshots = [];

  const completion = startEventPanel({
    loadEvent() {
      started.push("event");
      return event.promise;
    },
    loadNotice() {
      started.push("notice");
      return notice.promise;
    },
    publish(view) {
      snapshots.push(view);
    },
  });
  return { event, notice, started, snapshots, ...completion };
}

test("The event appears while the notice is pending and stays after a notice failure", async () => {
  const trial = arrange();
  assert.deepEqual(trial.started, ["event", "notice"]);
  assert.deepEqual(trial.snapshots, [
    { event: { status: "pending" }, notice: { status: "hidden" } },
  ]);

  trial.event.resolve(title);
  await trial.eventDone;
  assert.deepEqual(trial.snapshots.at(-1), {
    event: { status: "ready", text: title },
    notice: { status: "pending" },
  });

  trial.notice.reject(new Error("Notice unavailable"));
  await trial.noticeDone;
  assert.deepEqual(trial.snapshots.at(-1), {
    event: { status: "ready", text: title },
    notice: { status: "failed" },
  });
});

test("An early notice stays hidden until the event is available", async () => {
  const trial = arrange();
  trial.notice.resolve(entrance);
  await trial.noticeDone;
  assert.deepEqual(trial.snapshots.at(-1), {
    event: { status: "pending" },
    notice: { status: "hidden" },
  });

  trial.event.resolve(title);
  await trial.eventDone;
  assert.deepEqual(trial.snapshots.at(-1), {
    event: { status: "ready", text: title },
    notice: { status: "ready", text: entrance },
  });
});

test("An early notice stays hidden when the required event fails", async () => {
  const trial = arrange();
  trial.notice.resolve(entrance);
  await trial.noticeDone;
  trial.event.reject(new Error("Event unavailable"));
  await trial.eventDone;
  assert.deepEqual(trial.snapshots.at(-1), {
    event: { status: "failed" },
    notice: { status: "hidden" },
  });
});

test("An early notice failure becomes a local message after event success", async () => {
  const trial = arrange();
  trial.notice.reject(new Error("Notice unavailable"));
  await trial.noticeDone;
  assert.deepEqual(trial.snapshots.at(-1), {
    event: { status: "pending" },
    notice: { status: "hidden" },
  });

  trial.event.resolve(title);
  await trial.eventDone;
  assert.deepEqual(trial.snapshots.at(-1), {
    event: { status: "ready", text: title },
    notice: { status: "failed" },
  });
});
