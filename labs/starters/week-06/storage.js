export const STORAGE_KEY = "campus-hub:saved-event-ids:v1";

export function readSavedIds(storage) {
  // TODO 5: parse stored JSON defensively and return a Set of strings.
  return new Set();
}

export function writeSavedIds(storage, savedIds) {
  // TODO 6: serialize the Set as a JSON array. Catch storage failures and
  // return true for a saved value or false for a quota/availability failure.
}

export function toggleSaved(savedIds, eventId) {
  // TODO 7: return a new Set with eventId toggled; do not mutate savedIds.
  return new Set(savedIds);
}
