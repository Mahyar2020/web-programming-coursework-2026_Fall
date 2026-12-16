import { readEvents, ResponseProblem } from "./lifecycle.js";
import { settleInPool } from "./concurrency.js";

const tr = document.documentElement.lang === "tr";
const words = tr ? {
  pending: "Kuyrukta",
  active: "Etkin",
  fulfilled: "Tamamlandı",
  rejected: "Hata",
  canceled: "İptal edildi",
  skipped: "Başlatılmadı",
  reading: "Gövde bekleniyor",
  syntax: "Geçersiz JSON",
  failure: "Okuma başarısız",
  empty: "Etkinlik yok",
  running: "İsteklerin tamamlanma sırasını siz belirleyin.",
  settled: "Toplu işlem bitti.",
  stopped: "Toplu işlem iptal edildi.",
  releaseError: "Yanıt gövdesi tamamlatılamadı.",
} : {
  pending: "Queued",
  active: "Active",
  fulfilled: "Fulfilled",
  rejected: "Failed",
  canceled: "Canceled",
  skipped: "Not started",
  reading: "Body held",
  syntax: "Invalid JSON",
  failure: "Read failed",
  empty: "No events",
  running: "Choose which response body to finish next.",
  settled: "The batch settled.",
  stopped: "The batch was canceled.",
  releaseError: "Could not release that response body.",
};

const byId = (id) => document.getElementById(id);
const limit = byId("limit");
const breakB = byId("break-b");
const start = byId("start");
const cancel = byId("cancel");
const cards = [
  { label: "A", scenario: "ready" },
  { label: "B", scenario: "robotics" },
  { label: "C", scenario: "music" },
  { label: "D", scenario: "design" },
].map(({ label, scenario }, index) => {
  const row = byId(`job-${label.toLowerCase()}`);
  return { label, scenario, index, row, state: row.querySelector(".state"),
    outcome: row.querySelector(".outcome"), release: row.querySelector("button") };
});
let active;

function announce(phase, message) {
  byId("status").dataset.phase = phase;
  byId("status").textContent = message;
}

function update(card, status, detail = "—") {
  card.row.dataset.state = status;
  card.state.textContent = words[status];
  card.outcome.textContent = detail;
}

function report(batch, index, outcome) {
  const card = cards[index];
  const { status, value, reason } = outcome;
  let detail;
  if (status === "active") {
    batch.peak = Math.max(batch.peak, ++batch.inFlight);
  } else if (status !== "skipped") {
    batch.inFlight -= 1;
    batch.order.push(card.label);
  }
  if (status === "fulfilled") detail = value[0]?.title ?? words.empty;
  if (status === "rejected") detail = reason instanceof ResponseProblem && reason.kind === "syntax"
    ? words.syntax : words.failure;
  update(card, status, detail);
  byId("in-flight").textContent = String(batch.inFlight);
  byId("peak").textContent = String(batch.peak);
  byId("order").textContent = batch.order.join(" → ") || "—";
}

async function load(batch, card, signal) {
  const id = crypto.randomUUID();
  const scenario = card.label === "B" && batch.badB ? "syntax" : card.scenario;
  batch.held.set(card.index, id);
  try {
    return await readEvents(`/api/events?run=${id}&case=${scenario}`, signal, (stage) => {
      if (stage === "waiting" && !signal.aborted) {
        card.outcome.textContent = words.reading;
        card.release.disabled = false;
      }
    });
  } finally {
    batch.held.delete(card.index);
    card.release.disabled = true;
  }
}

async function release(card) {
  const batch = active;
  const id = batch?.held.get(card.index);
  if (!id || card.release.disabled) return;
  card.release.disabled = true;
  try {
    const response = await fetch(`/api/release?run=${id}`, {
      method: "POST", signal: batch.controller.signal,
    });
    if (!response.ok) throw new Error("Release failed");
  } catch {
    if (active === batch && batch.held.has(card.index) && !batch.controller.signal.aborted) {
      announce("error", words.releaseError);
      card.release.disabled = false;
    }
  }
}

start.addEventListener("click", async () => {
  const controller = new AbortController();
  const batch = {
    controller, held: new Map(), peak: 0, inFlight: 0, order: [], badB: breakB.checked,
  };
  active = batch;
  limit.disabled = breakB.disabled = start.disabled = true;
  cancel.disabled = false;
  for (const card of cards) update(card, "pending");
  byId("in-flight").textContent = byId("peak").textContent = "0";
  byId("order").textContent = "—";
  announce("waiting", words.running);
  try {
    await settleInPool(cards, Number(limit.value), (card, signal) => load(batch, card, signal), {
      signal: controller.signal,
      report: (index, outcome) => report(batch, index, outcome),
    });
    announce(controller.signal.aborted ? "canceled" : "settled",
      controller.signal.aborted ? words.stopped : words.settled);
  } finally {
    active = undefined;
    limit.disabled = breakB.disabled = start.disabled = false;
    cancel.disabled = true;
  }
});

cancel.addEventListener("click", () => {
  cancel.disabled = true;
  for (const card of cards) card.release.disabled = true;
  active?.controller.abort();
});
for (const card of cards) card.release.addEventListener("click", () => release(card));
