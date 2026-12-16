import { readEventLines, StreamProblem } from "./ndjson.js";

const tr = document.documentElement.lang === "tr";
const byId = (id) => document.getElementById(id);
const status = byId("status");
const scenario = byId("scenario");
const start = byId("start");
const next = byId("next");
const cancel = byId("cancel");
const events = byId("events");
let active;

function announce(phase, text) {
  status.dataset.phase = phase;
  status.textContent = text;
}

function updateNext(job) {
  const gate = job.gates[job.releases];
  next.disabled = job.releasing || gate === undefined || job.bytes < gate;
}

async function begin() {
  const id = crypto.randomUUID();
  const controller = new AbortController();
  const job = { id, controller, gates: [], bytes: 0, releases: 0, releasing: false };
  active = job;
  start.disabled = scenario.disabled = true;
  next.disabled = true;
  cancel.disabled = false;
  events.replaceChildren();
  byId("bytes").textContent = "0";
  byId("pending").textContent = '""';
  announce("waiting", tr ? "Akışın ilk parçası bekleniyor." : "Waiting for the first part of the stream.");
  try {
    const response = await fetch(`/api/stream-events?run=${id}&case=${scenario.value}`, { signal: controller.signal });
    const type = response.headers.get("Content-Type")?.split(";")[0].trim().toLowerCase();
    if (!response.ok || type !== "application/x-ndjson" || !response.body) {
      throw new StreamProblem("response", "Expected a successful NDJSON response.");
    }
    const gates = (response.headers.get("X-Workshop-Gates") ?? "").split(",").map(Number);
    if (gates.length !== 2 || !gates.every(Number.isSafeInteger) || gates[0] < 1 || gates[0] >= gates[1]) {
      throw new StreamProblem("response", "Invalid byte offsets for the workshop.");
    }
    job.gates = gates;
    announce("waiting", tr ? "Akış açık. Görünen liste henüz tamamlanmadı." : "Stream open. The visible list is still partial.");
    await readEventLines(response.body, {
      onEvent(event) {
        const item = document.createElement("li");
        item.textContent = event.title;
        events.append(item);
      },
      onProgress({ bytes, pending }) {
        job.bytes = bytes;
        byId("bytes").textContent = String(bytes);
        byId("pending").textContent = JSON.stringify(pending.length > 60 ? pending.slice(0, 60) + "…" : pending);
        updateNext(job);
      },
    });
    announce("complete", tr ? "Akış tamamlandı. Liste doğrulandı." : "Stream complete. The list is validated.");
  } catch (error) {
    if (controller.signal.aborted) {
      announce("canceled", tr ? "Akış durduruldu. Liste kısmi." : "Stream canceled. The list is partial.");
    } else if (error instanceof StreamProblem && error.kind === "framing") {
      announce("framing", tr ? "Son kaydın satır sonu eksik. Liste kısmi." : "Final record has no newline. The list is partial.");
    } else {
      announce("error", tr ? "Akış okunamadı. Liste kısmi." : "Stream failed. The list is partial.");
    }
  } finally {
    active = undefined;
    start.disabled = scenario.disabled = false;
    next.disabled = cancel.disabled = true;
  }
}

next.addEventListener("click", async () => {
  const job = active;
  if (!job || job.releasing) return;
  job.releasing = true;
  next.disabled = true;
  try {
    const response = await fetch(`/api/release?run=${job.id}`, {
      method: "POST", signal: job.controller.signal,
    });
    if (!response.ok) throw new Error("Release failed");
    job.releases += 1;
  } catch {
    if (active === job && !job.controller.signal.aborted) {
      announce("error", tr ? "Sonraki parça gönderilemedi." : "Could not release the next part.");
    }
  } finally {
    job.releasing = false;
    if (active === job) updateNext(job);
  }
});
start.addEventListener("click", begin);
cancel.addEventListener("click", () => active?.controller.abort());
