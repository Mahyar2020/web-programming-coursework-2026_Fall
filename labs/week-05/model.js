export const events = Object.freeze([
  Object.freeze({ id: "robotics-night", title: "Robotics night", category: "technology", capacity: 80, registered: 62 }),
  Object.freeze({ id: "campus-orchestra", title: "Campus orchestra", category: "arts", capacity: 120, registered: 120 }),
  Object.freeze({ id: "sustainable-gardens", title: "Sustainable gardens", category: "community", capacity: 40, registered: 18 }),
]);

export function createInitialState() {
  return { query: "", category: "all", availableOnly: false, savedIds: new Set() };
}

export function seatsRemaining(event) {
  return Math.max(0, event.capacity - event.registered);
}

export function deriveVisibleEvents(allEvents, state) {
  // TODO: filter events by the search query, category, and availability.
  const query = state.query.trim().toLowerCase();
  return allEvents.filter((event) => {
    const matchesQuery = event.title.toLowerCase().includes(query);
    const matchesCategory = state.category === "all" || event.category === state.category;
    const matchesAvailability = !state.availableOnly || seatsRemaining(event) > 0;
    return matchesQuery && matchesCategory && matchesAvailability;
  });
}

export function toggleSaved(savedIds, eventId) {
  // TODO: return a new Set with eventId toggled; do not mutate savedIds.
  const nextSavedIds = new Set(savedIds);
  if (nextSavedIds.has(eventId)) {
    nextSavedIds.delete(eventId);
  } else {
    nextSavedIds.add(eventId);
  }
  return nextSavedIds;
}
