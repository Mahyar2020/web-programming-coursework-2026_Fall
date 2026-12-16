export const STORAGE_KEY = "campus-hub:saved-event-ids:v1";

export function readSavedIds(storage) {
  // TODO 5: parse stored JSON defensively and return a Set of strings.
  try {
    const parsed = JSON.parse(storage.getItem(STORAGE_KEY) ?? "[]");
    if (!Array.isArray(parsed) || !parsed.every((value) => typeof value === "string")) {
      throw new TypeError("Saved identifiers must be an array of strings.");
    }
    return new Set(parsed);
  } catch {
    return new Set();
  }
}
export const STORAGE_KEY = "campus-hub:saved-event-ids:v1";

export function readSavedIds(storage) {
  try {
    const parsed = JSON.parse(storage.getItem(STORAGE_KEY) ?? "[]");
    if (!Array.isArray(parsed) || !parsed.every((value) => typeof value === "string")) {
      throw new TypeError("Saved identifiers must be an array of strings.");
    }
    return new Set(parsed);
  } catch {
    return new Set();
  }
}
export function writeSavedIds(storage, savedIds) {
  // TODO 6: serialize the Set as a JSON array. Catch storage failures and
  // return true for a saved value or false for a quota/availability failure.
  try {
    storage.setItem(STORAGE_KEY, JSON.stringify([...savedIds]));
    return true;
  } catch {
    return false;
  }
}
export function writeSavedIds(storage, savedIds) {
  try {
    storage.setItem(STORAGE_KEY, JSON.stringify([...savedIds]));
    return true;
  } catch {
    return false;
  }
}
export function toggleSaved(savedIds, eventId) {
  // TODO 7: return a new Set with eventId toggled; do not mutate savedIds.
  export function toggleSaved(savedIds, eventId) {
  const next = new Set(savedIds);
  if (next.has(eventId)) next.delete(eventId);
  else next.add(eventId);
  return next;
}
  const next = new Set(savedIds);
  if (next.has(eventId)) next.delete(eventId);
  else next.add(eventId);
  return next;
}
