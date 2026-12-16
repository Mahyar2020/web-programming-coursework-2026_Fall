export const maxAttempts = 2; // One original request and one automatic retry.
export const timeBudgetMs = 5000;
const localDelayMs = 250;
const canonicalHttpDate = /^[A-Z][a-z]{2}, \d{2} [A-Z][a-z]{2} \d{4} \d{2}:\d{2}:\d{2} GMT$/;

export function retryAfterMs(header, now) {
  if (header === null) return null;
  const value = header.trim();
  if (/^\d+$/.test(value)) return Number(value) * 1000;
  if (!canonicalHttpDate.test(value)) return null;
  const date = Date.parse(value);
  // Round trip rejects values Date.parse() has silently normalized.
  if (!Number.isFinite(date) || new Date(date).toUTCString() !== value) return null;
  return Math.max(0, date - now);
}

export function planRetry({ status, retryAfter, attempt, now, remainingMs }) {
  if (status !== 429 && status !== 503) return { action: "status" };
  if (attempt >= maxAttempts) return { action: "limit" };
  const serverDelay = retryAfterMs(retryAfter, now) ?? 0;
  const delay = Math.max(localDelayMs, serverDelay);
  if (delay >= remainingMs) return { action: "budget", delay };
  return { action: "wait", delay };
}

export function waitForRetry(delay, signal) {
  return new Promise((resolve, reject) => {
    if (signal.aborted) {
      reject(signal.reason);
      return;
    }
    const timer = setTimeout(() => {
      signal.removeEventListener("abort", cancel);
      resolve();
    }, delay);
    function cancel() {
      clearTimeout(timer);
      reject(signal.reason);
    }
    signal.addEventListener("abort", cancel, { once: true });
  });
}
