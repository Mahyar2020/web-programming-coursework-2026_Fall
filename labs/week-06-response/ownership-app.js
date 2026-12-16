import { readEvents } from "./lifecycle.js";
import { createRequestView } from "./ownership.js";

const tr = document.documentElement.lang === "tr";
const words = tr ? {
  started: "İstek başladı.",
  held: "Başlıklar geldi. Gövde bekliyor.",
  published: "Sonuç ekrana yazıldı.",
  "ignored-result": "Eski sonuç ekrana yazılmadı.",
  error: "Hata ekrana yazıldı.",
  "ignored-error": "Eski hata ekrana yazılmadı.",
  cleared: "Meşgul durumu kapatıldı.",
  "ignored-cleanup": "Eski temizlik meşgul durumuna dokunmadı.",
  "release-error": "Gövde tamamlatılamadı.",
  waiting: "Sonuç bekleniyor.",
  ready: "Sonuç hazır.",
  failed: "Etkinlik verisi okunamadı.",
} : {
  started: "Request started.",
  held: "Headers arrived. Body held.",
  published: "Published the result.",
  "ignored-result": "Ignored the earlier result.",
  error: "Published an error.",
  "ignored-error": "Ignored the earlier error.",
  cleared: "Cleared the busy state.",
  "ignored-cleanup": "Earlier cleanup left the busy state alone.",
  "release-error": "Could not release this body.",
  waiting: "Waiting for the result.",
  ready: "Result ready.",
  failed: "Event data could not be read.",
};
const select = (id) => document.getElementById(id);
const protection = select("protection");
const earlier = select("earlier");
const start = select("start");
const trace = select("trace");
const jobs = new Map();

function record(stage, label) {
  const row = document.createElement("li");
  row.dataset.stage = stage;
  row.dataset.request = label;
  row.textContent = `${label} · ${words[stage]}`;
  trace.append(row);
}

function show({ owner, phase, title, busy }) {
  const status = select("status");
  select("owner").textContent = owner;
  select("title").textContent = title || "—";
  select("busy").textContent = String(busy);
  select("result").setAttribute("aria-busy", String(busy));
  status.dataset.phase = phase;
  status.textContent = phase === "error" ? words.failed : words[phase];
}

function showPending() {
  select("pending").textContent = Array.from(jobs.keys()).join(", ") || "—";
}

async function load(label, scenario) {
  const id = crypto.randomUUID();
  const button = select(`release-${label.toLowerCase()}`);
  const job = { id, button };
  jobs.set(label, job);
  showPending();
  try {
    return await readEvents(`/api/events?run=${id}&case=${scenario}`, undefined, (stage) => {
      if (stage === "waiting") {
        record("held", label);
        button.disabled = false;
      }
    });
  } finally {
    button.disabled = true;
    jobs.delete(label);
    showPending();
  }
}

async function release(label) {
  const job = jobs.get(label);
  if (!job) return;
  job.button.disabled = true;
  try {
    const response = await fetch(`/api/release?run=${job.id}`, { method: "POST" });
    if (!response.ok) throw new Error("Release failed");
  } catch {
    if (jobs.get(label) !== job) return;
    record("release-error", label);
    job.button.disabled = false;
  }
}

start.addEventListener("click", async () => {
  start.disabled = protection.disabled = earlier.disabled = true;
  trace.replaceChildren();
  const run = createRequestView(protection.value, show, record);
  try {
    await Promise.all([
      run("A", () => load("A", earlier.value)),
      run("B", () => load("B", "ready")),
    ]);
  } finally {
    start.disabled = protection.disabled = earlier.disabled = false;
  }
});
select("release-a").addEventListener("click", () => release("A"));
select("release-b").addEventListener("click", () => release("B"));
