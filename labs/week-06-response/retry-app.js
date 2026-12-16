import { readEvents, ResponseProblem } from "./lifecycle.js";
import { planRetry, timeBudgetMs, waitForRetry } from "./retry-policy.js";

const tr = document.documentElement.lang === "tr";
const scenario = document.querySelector("#scenario");
const start = document.querySelector("#start");
const cancel = document.querySelector("#cancel");
const status = document.querySelector("#status");
const trace = document.querySelector("#trace");
const budgetExpired = () => new DOMException("Time budget expired", "TimeoutError");
let active;

function record(stage, message) {
  const row = document.createElement("li");
  row.dataset.stage = stage;
  row.textContent = message;
  trace.append(row);
}

function announce(phase, message) {
  status.dataset.phase = phase;
  status.textContent = message;
}

function describeStop(plan, statusCode) {
  if (plan.action === "budget") {
    return tr ? `${plan.delay} ms bekleme bütçeye sığmıyor.` : `The ${plan.delay} ms delay does not fit the budget.`;
  }
  if (plan.action === "limit") return tr ? "Deneme sınırına ulaşıldı." : "Attempt limit reached.";
  return tr ? `HTTP ${statusCode} için yeniden deneme yapılmaz.` : `HTTP ${statusCode} is outside the retry policy.`;
}

async function run() {
  const selected = scenario.value;
  const controller = new AbortController();
  const { signal } = controller;
  active = controller;
  const deadline = performance.now() + timeBudgetMs;
  const timer = setTimeout(() => controller.abort(budgetExpired()), timeBudgetMs);
  start.disabled = scenario.disabled = true;
  cancel.disabled = false;
  trace.replaceChildren();
  announce("loading", tr ? "Etkinlikler isteniyor." : "Requesting events.");
  try {
    for (let attempt = 1; ; attempt += 1) {
      signal.throwIfAborted();
      if (performance.now() >= deadline) throw budgetExpired();
      record("request", tr ? `Deneme ${attempt} · GET` : `Attempt ${attempt} · GET`);
      let headers;
      try {
        const events = await readEvents(`/api/retry-events?case=${selected}&attempt=${attempt}`, signal, (stage, details) => {
          if (stage !== "headers") return;
          headers = details;
          record("headers", `HTTP ${headers.status} · Retry-After: ${headers.retryAfter ?? "—"}`);
        });
        signal.throwIfAborted();
        if (performance.now() >= deadline) throw budgetExpired();
        const titles = events.map((event) => event.title).join(", ");
        record("result", tr ? `Doğrulanan etkinlik sayısı · ${events.length} · ${titles}` : `Validated events · ${events.length} · ${titles}`);
        announce("ready", tr ? "Etkinlik listesi hazır." : "The event list is ready.");
        return;
      } catch (error) {
        if (!(error instanceof ResponseProblem) || error.kind !== "http") throw error;
      }
      const plan = planRetry({
        ...headers, attempt, now: Date.now(), remainingMs: deadline - performance.now(),
      });
      if (plan.action !== "wait") {
        const message = describeStop(plan, headers.status);
        record(plan.action, message);
        announce("error", message);
        return;
      }
      record("wait", tr ? `${plan.delay} ms bekleme planlandı.` : `Scheduled wait · ${plan.delay} ms.`);
      announce("waiting", tr ? "Yeniden denemeden önce bekleniyor." : "Waiting before the retry.");
      await waitForRetry(plan.delay, signal);
    }
  } catch (error) {
    if (error.name === "AbortError") {
      record("canceled", tr ? "Kullanıcı durdurdu." : "Canceled by the user.");
      announce("canceled", tr ? "Deneme durduruldu." : "Run canceled.");
    } else if (error.name === "TimeoutError") {
      record("timeout", tr ? "Toplam süre doldu." : "The time budget expired.");
      announce("error", tr ? "Süre doldu." : "Time budget expired.");
    } else {
      record("error", tr ? "İstek veya veri doğrulaması başarısız." : "Request or data validation failed.");
      announce("error", tr ? "Etkinlikler yüklenemedi." : "Events could not be loaded.");
    }
  } finally {
    clearTimeout(timer);
    active = undefined;
    start.disabled = scenario.disabled = false;
    cancel.disabled = true;
  }
}

start.addEventListener("click", run);
cancel.addEventListener("click", () => active?.abort());
