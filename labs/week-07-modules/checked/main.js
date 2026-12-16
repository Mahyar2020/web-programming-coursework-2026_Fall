import { seatsRemaining } from "../model.js";
import { readSeatCounts, SeatFieldError } from "./data.js";

const control = document.getElementById("seat-case");
const run = document.getElementById("calculate");
const status = document.getElementById("result-status");
const source = document.getElementById("input-source");
const data = document.getElementById("observed-input");
const result = document.getElementById("seat-output");
const detail = document.getElementById("diagnostic");

if (!(control instanceof HTMLSelectElement) || !(run instanceof HTMLButtonElement)
  || !status || !source || !data || !result || !detail) {
  throw new Error("Missing checked JavaScript workshop controls.");
}

const fromCode = { capacity: 12, registered: 7 };
const fixtureUrls = new Map([
  ["json", "./data/numeric.json"],
  ["field", "./data/string-count.json"],
  ["range", "./data/invalid-counts.json"],
]);

run.addEventListener("click", async () => {
  const url = fixtureUrls.get(control.value);
  run.disabled = control.disabled = true;
  source.textContent = url ?? status.dataset.source ?? "";
  data.textContent = result.textContent = detail.textContent = "—";
  status.dataset.state = "loading";
  status.textContent = status.dataset.loading ?? "";

  try {
    let seats;
    if (url) {
      const response = await fetch(url);
      if (!response.ok) throw new Error(`HTTP ${response.status}`);
      /** @type {unknown} */
      const input = await response.json();
      data.textContent = JSON.stringify(input);
      seats = readSeatCounts(input);
    } else {
      data.textContent = JSON.stringify(fromCode);
      seats = fromCode;
    }
    result.textContent = String(seatsRemaining(seats));
    status.dataset.state = "ready";
    status.textContent = status.dataset.ready ?? "";
  } catch (error) {
    status.dataset.state = "failed";
    if (error instanceof SeatFieldError) status.textContent = status.dataset.field ?? "";
    else if (error instanceof RangeError) status.textContent = status.dataset.range ?? "";
    else status.textContent = status.dataset.other ?? "";
    detail.textContent = error instanceof Error ? error.message : String(error);
  } finally {
    run.disabled = control.disabled = false;
  }
});
