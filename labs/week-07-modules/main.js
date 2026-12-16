import { evaluationLog } from "./evidence.js";

const cases = {
  preview: "./cases/preview.js",
  missing: "./cases/missing-dependency.js",
  media: "./cases/wrong-type.txt",
  linking: "./cases/wrong-export.js",
  evaluation: "./cases/runtime-error.js",
};
const byId = id => document.getElementById(id);
const control = byId("module-case");
const start = byId("load-module");
const status = byId("result-status");
const witness = byId("evaluation-log");

function show(id, text = "—") {
  byId(id).textContent = text;
}

function outcome(state) {
  status.dataset.state = state;
  status.textContent = status.dataset[state];
}

async function loadCase() {
  start.disabled = control.disabled = true;
  const path = cases[control.value];
  const before = evaluationLog().length;
  show("module-path", path);
  show("seat-count");
  show("browser-error");
  outcome("loading");

  try {
    const loaded = await import(path);
    show("seat-count", loaded.available);
    outcome("ready");
  } catch (error) {
    show("browser-error", `${error.name}: ${error.message}`);
    outcome("failed");
  } finally {
    const records = evaluationLog();
    show("new-marks", records.length - before);
    witness.replaceChildren();
    for (const filename of records) {
      const entry = document.createElement("li");
      entry.textContent = filename;
      witness.append(entry);
    }
    start.disabled = control.disabled = false;
  }
}

start.addEventListener("click", loadCase);
