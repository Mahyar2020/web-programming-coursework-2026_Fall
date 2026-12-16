export function createSeatReader() {
  const cache = new WeakMap();
  let computations = 0;

  return {
    read(event) {
      if (cache.has(event)) return cache.get(event);

      const remaining = Math.max(0, event.capacity - event.registered);
      cache.set(event, remaining);
      computations += 1;
      return remaining;
    },
    invalidate(event) {
      return cache.delete(event);
    },
    get computations() {
      return computations;
    },
  };
}
