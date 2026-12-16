import { parseUtcSeconds } from "./schedule-model.js";

const failure = (reason, path) => ({ ok: false, reason, path });
const isRecord = value => value !== null && typeof value === "object" && !Array.isArray(value);

export function importEvents(text) {
  if (typeof text !== "string") return failure("syntax", "$");

  let batch;
  try {
    batch = JSON.parse(text);
  } catch (error) {
    if (!(error instanceof SyntaxError)) throw error;
    return failure("syntax", "$");
  }

  if (!isRecord(batch)) return failure("object", "$");
  if (batch.version !== 1) return failure("version", "version");
  if (!Array.isArray(batch.events)) return failure("array", "events");

  const candidate = [];
  const ids = new Set();
  for (const [index, record] of batch.events.entries()) {
    const path = `events[${index}]`;
    if (!isRecord(record)) return failure("object", path);
    const { id, title, seats, startsAt } = record;
    if (typeof id !== "string" || id === "" || id !== id.trim()) {
      return failure("id", `${path}.id`);
    }
    if (ids.has(id)) return failure("duplicate", `${path}.id`);
    if (typeof title !== "string" || title.trim() === "") {
      return failure("title", `${path}.title`);
    }
    if (!Number.isSafeInteger(seats) || seats < 0) {
      return failure("seats", `${path}.seats`);
    }
    try {
      parseUtcSeconds(startsAt);
    } catch (error) {
      if (!(error instanceof RangeError)) throw error;
      return failure("date", `${path}.startsAt`);
    }

    candidate.push({ id, title, seats, startsAt });
    ids.add(id);
  }
  return { ok: true, events: candidate };
}
