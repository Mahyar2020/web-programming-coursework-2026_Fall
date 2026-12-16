import { readEvents, ResponseProblem } from "./lifecycle.js";

const byId = id => document.getElementById(id);
const control = byId("clinic-case");
const run = byId("inspect");
const status = byId("clinic-status");
const result = byId("event-results");
const fields = ["requested", "response-url", "response-status", "content-type", "redirected", "parse"];

function show(id, value) {
  byId(id).textContent = value ?? "—";
}

function finish(kind) {
  status.dataset.phase = kind;
  status.textContent = status.dataset[kind];
}

async function inspect() {
  run.disabled = control.disabled = true;
  result.replaceChildren();
  for (const field of fields) show(field);

  const url = `/api/clinic-events?${new URLSearchParams({ case: control.value })}`;
  show("requested", url);
  show("parse", status.dataset.skipped);
  finish("checking");

  try {
    const events = await readEvents(url, undefined, (stage, details) => {
      if (stage === "headers") {
        const final = new URL(details.url);
        show("response-url", final.pathname + final.search);
        show("response-status", details.status);
        show("content-type", details.contentType);
        show("redirected", details.redirected ? status.dataset.yes : status.dataset.no);
      }
      if (stage === "waiting") show("parse", status.dataset.started);
      if (stage === "decoded") show("parse", status.dataset.decoded);
    });
    for (const event of events) {
      const row = document.createElement("li");
      row.textContent = event.title;
      result.append(row);
    }
    finish(events.length ? "ready" : "empty");
  } catch (error) {
    finish(error instanceof ResponseProblem ? error.kind : "other");
  } finally {
    run.disabled = control.disabled = false;
  }
}

run.addEventListener("click", inspect);
