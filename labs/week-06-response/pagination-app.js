import { iterateEvents, PageProblem } from "./pagination.js";

const tr = document.documentElement.lang === "tr";
const byId = (id) => document.getElementById(id);
const scenario = byId("scenario");
const mode = byId("mode");
const start = byId("start");
const events = byId("events");
const trace = byId("trace");

function announce(phase, description) {
  byId("status").dataset.phase = phase;
  byId("status").textContent = description;
}

function report(stage, details) {
  const row = document.createElement("li");
  row.dataset.stage = stage;
  if (stage === "request") {
    const cursor = details.cursor ?? (tr ? "başlangıç" : "start");
    row.textContent = tr
      ? `Sayfa ${details.number} istendi · ${cursor}`
      : `Requested page ${details.number} · ${cursor}`;
    byId("requests").textContent = String(details.number);
  } else if (stage === "page") {
    row.textContent = tr
      ? `Sayfa ${details.number} geldi · ${details.count} kayıt · sonraki belirteç ${details.nextCursor ?? "null"}`
      : `Received page ${details.number} · ${details.count} records · next cursor ${details.nextCursor ?? "null"}`;
  } else {
    row.textContent = tr ? "Yineleyici kapandı." : "Iterator closed.";
  }
  trace.append(row);
}

async function loadPage(cursor, signal, fixture) {
  const url = new URL("/api/event-pages", location.origin);
  url.searchParams.set("case", fixture);
  if (cursor !== null) url.searchParams.set("cursor", cursor);
  const response = await fetch(url, { signal, headers: { Accept: "application/json" } });
  const mediaType = response.headers.get("Content-Type")?.split(";")[0].trim().toLowerCase();
  if (!response.ok || mediaType !== "application/json") {
    throw new PageProblem("response", "Expected a successful JSON page.");
  }
  return response.json();
}

start.addEventListener("click", async () => {
  const fixture = scenario.value;
  const take = mode.value === "first-three" ? 3 : Infinity;
  start.disabled = mode.disabled = scenario.disabled = true;
  events.replaceChildren();
  trace.replaceChildren();
  byId("requests").textContent = "0";
  announce("loading", tr ? "Etkinlik sayfaları okunuyor." : "Reading event pages.");
  let shown = 0;
  try {
    const pages = iterateEvents((cursor, signal) =>
      loadPage(cursor, signal, fixture), { report });
    for await (const event of pages) {
      const item = document.createElement("li");
      item.textContent = event.title;
      events.append(item);
      shown += 1;
      if (shown === take) break;
    }
    if (shown === take) {
      announce("stopped", tr ? "Üç etkinlik gösterildi. Yineleme erken sona erdi." : "Three events shown. Iteration stopped early.");
    } else {
      announce("complete", tr ? "Son sayfaya ulaşıldı." : "The last page was reached.");
    }
  } catch (error) {
    const repeated = error instanceof PageProblem && error.kind === "cycle";
    announce("error", repeated
      ? (tr ? "Sayfa belirteci tekrarlandı. Liste kısmi." : "Repeated cursor. The list is partial.")
      : (tr ? "Sayfalar tamamlanamadı. Liste kısmi." : "The pages could not be completed. The list is partial."));
  } finally {
    start.disabled = mode.disabled = scenario.disabled = false;
  }
});
