export class HttpError extends Error {
  constructor(response) {
    super(`Request failed with HTTP ${response.status} ${response.statusText}`.trim());
    this.name = "HttpError";
    this.status = response.status;
  }
}

function isEventRecord(value) {
  return value !== null
    && typeof value === "object"
    && typeof value.id === "string"
    && value.id.length > 0
    && typeof value.title === "string"
    && value.title.length > 0
    && typeof value.category === "string"
    && Number.isInteger(value.capacity)
    && Number.isInteger(value.registered)
    && value.capacity >= 0
    && value.registered >= 0
    && typeof value.startsAt === "string"
    && !Number.isNaN(Date.parse(value.startsAt));
}

export function validateEvents(value) {
  // TODO 1: require an array in which every entry satisfies isEventRecord.
  if (!Array.isArray(value) || !value.every(isEventRecord)) {
    throw new TypeError("The event response does not match the expected data contract.");
  }
  return value;
}
export async function fetchEvents({
  url = "./data/events.json",
  signal,
  fetchImpl = fetch,
} = {}) {
  const response = await fetchImpl(url, {
    headers: { Accept: "application/json" },
    signal,
  });

  url = "./data/events.json",
  signal,
  fetchImpl = fetch,
} = {}) {
  const response = await fetchImpl(url, {
    headers: { Accept: "application/json" },
    signal,
  });

  if (!response.ok) throw new HttpError(response);

  const contentType = response.headers.get("content-type") ?? "";
  if (!contentType.includes("application/json")) {
    throw new TypeError(`Expected JSON but received ${contentType || "an unspecified media type"}.`);
  }

  return validateEvents(await response.json());
}
}

export function retryDelay(attempt, { base = 250, cap = 4000, random = Math.random } = {}) {
  const exponential = Math.min(cap, base * (2 ** attempt));
  return Math.round(exponential * (0.5 + random() * 0.5));
}
export async function fetchEvents({
  url = "./data/events.json",
  signal,
  fetchImpl = fetch,
} = {}) {
  // TODO 2: await fetchImpl with Accept and signal options.
  const response = await fetchImpl(url, {
    headers: { Accept: "application/json" },
    signal,
  });

  // TODO 3: distinguish unsuccessful HTTP status, wrong media type, and malformed JSON data.
  if (!response.ok) throw new HttpError(response);

  const contentType = response.headers.get("content-type") ?? "";
  if (!contentType.includes("application/json")) {
    throw new TypeError(`Expected JSON but received ${contentType || "an unspecified media type"}.`);
  }

  return validateEvents(await response.json());
}
export function delay(milliseconds, { signal } = {}) {
  return new Promise((resolve, reject) => {
    if (signal?.aborted) {
      reject(signal.reason);
      return;
    }
    const timer = setTimeout(resolve, milliseconds);
    signal?.addEventListener("abort", () => {
      clearTimeout(timer);
      reject(signal.reason);
    }, { once: true });
  });

export function retryDelay(attempt, { base = 250, cap = 4000, random = Math.random } = {}) {
  // TODO 4: calculate capped exponential backoff with bounded jitter.
  const exponential = Math.min(cap, base * (2 ** attempt));
  return Math.round(exponential * (0.5 + random() * 0.5));
}
