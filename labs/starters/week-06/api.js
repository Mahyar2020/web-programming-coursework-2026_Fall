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
  return value;
}

export async function fetchEvents({
  url = "./data/events.json",
  signal,
  fetchImpl = fetch,
} = {}) {
  // TODO 2: await fetchImpl with Accept and signal options.
  // TODO 3: distinguish unsuccessful HTTP status, wrong media type, and malformed JSON data.
}

export function retryDelay(attempt, { base = 250, cap = 4000, random = Math.random } = {}) {
  // TODO 4: calculate capped exponential backoff with bounded jitter.
  return 0;
}
