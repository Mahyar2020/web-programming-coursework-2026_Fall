import { readEvents, ResponseProblem } from "./lifecycle.js";

const messages = {
  en: {
    start: "GET /api/events started.",
    headers: (status) => `Headers arrived · HTTP ${status}.`,
    waiting: "Reading the body. The server is waiting for Release body.",
    decoded: "The complete body was decoded as JSON.",
    ready: (title) => `Validated event · ${title}.`,
    empty: "The response is valid. No events are listed.",
    canceled: "Canceled. The response was not used.",
    http: (detail) => `HTTP failure · status ${detail}. No body read.`,
    media: (detail) => `Representation mismatch · ${detail}. No JSON read.`,
    syntax: "The body arrived, but its JSON syntax is invalid.",
    shape: "The JSON decoded, but its structure is not an event list.",
    transport: "A request or body read failed. Check the Network panel.",
    release: "Could not release this body. Start a new request.",
  },
  tr: {
    start: "GET /api/events isteği başladı.",
    headers: (status) => `Başlıklar geldi · HTTP ${status}.`,
    waiting: "Gövde okunuyor. Sunucu, Gövdeyi tamamlat işlemini bekliyor.",
    decoded: "Gövde tamamlandı ve JSON olarak çözümlendi.",
    ready: (title) => `Doğrulanan etkinlik · ${title}.`,
    empty: "Yanıt geçerli. Listede etkinlik yok.",
    canceled: "İptal edildi. Yanıt kullanılmadı.",
    http: (detail) => `HTTP hatası · durum ${detail}. Gövde okunmadı.`,
    media: (detail) => `Temsil uyuşmuyor · ${detail}. JSON okunmadı.`,
    syntax: "Gövde geldi, fakat JSON sözdizimi geçersiz.",
    shape: "JSON çözümlendi, fakat veri bir etkinlik listesi değil.",
    transport: "İstek veya gövde okuması başarısız. Ağ panelini inceleyin.",
    release: "Gövde tamamlanamadı. Yeni bir istek başlatın.",
  },
};
const words = messages[document.documentElement.lang];
const scenario = document.querySelector("#scenario");
const release = document.querySelector("#release");
const cancel = document.querySelector("#cancel");
const status = document.querySelector("#status");
const trace = document.querySelector("#trace");
let current;

function record(stage, text, { phase = stage } = {}) {
  const item = document.createElement("li");
  item.dataset.stage = stage;
  item.textContent = text;
  trace.append(item);
  status.dataset.phase = phase;
  status.textContent = text;
}

async function start() {
  current?.controller.abort();
  const job = { run: crypto.randomUUID(), controller: new AbortController() };
  current = job;
  trace.replaceChildren();
  release.disabled = true;
  cancel.disabled = false;
  record("start", words.start);

  const url = new URL("/api/events", location.origin);
  url.searchParams.set("run", job.run);
  url.searchParams.set("case", scenario.value);
  try {
    const events = await readEvents(url, job.controller.signal, (stage, detail) => {
      if (job !== current) return;
      if (stage === "headers") record(stage, words.headers(detail.status));
      if (stage === "waiting") {
        record(stage, words.waiting);
        release.disabled = false;
      }
      if (stage === "decoded") record(stage, words.decoded);
    });
    if (job !== current) return;
    if (events.length === 0) record("empty", words.empty);
    else record("ready", words.ready(events[0].title));
  } catch (error) {
    if (job !== current) return;
    if (job.controller.signal.aborted) {
      record("canceled", words.canceled);
    } else {
      const kind = error instanceof ResponseProblem ? error.kind : "transport";
      const label = words[kind];
      record(kind, typeof label === "function" ? label(error.message) : label, { phase: "error" });
    }
  } finally {
    if (job === current) {
      release.disabled = true;
      cancel.disabled = true;
      current = undefined;
    }
  }
}

release.addEventListener("click", async () => {
  const job = current;
  if (!job) return;
  release.disabled = true;
  try {
    const url = new URL("/api/release", location.origin);
    url.searchParams.set("run", job.run);
    const response = await fetch(url, { method: "POST", signal: job.controller.signal });
    if (!response.ok) throw new Error("Release failed");
  } catch {
    if (job !== current || job.controller.signal.aborted) return;
    // A failed release is separate from the data request. Leave the Cancel
    // and Start controls available so the reader can choose how to recover.
    record("release-error", words.release, { phase: "error" });
  }
});

cancel.addEventListener("click", () => current?.controller.abort());
document.querySelector("#start").addEventListener("click", start);
