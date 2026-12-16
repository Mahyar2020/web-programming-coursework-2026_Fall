export async function settleInPool(items, limit, load, { signal, report = () => {} } = {}) {
  if (!Number.isSafeInteger(limit) || limit < 1) {
    throw new RangeError("The concurrency limit must be a positive integer.");
  }

  const results = new Array(items.length);
  let next = 0;

  function save(index, outcome) {
    results[index] = outcome;
    report(index, outcome);
  }

  async function worker() {
    while (next < items.length && !signal?.aborted) {
      const index = next++;
      report(index, { status: "active" });
      let outcome;
      try {
        const value = await load(items[index], signal);
        outcome = { status: "fulfilled", value };
      } catch (reason) {
        outcome = { status: "rejected", reason };
      }
      save(index, signal?.aborted ? { status: "canceled", reason: signal.reason } : outcome);
    }
  }

  const workers = Array.from({ length: Math.min(limit, items.length) }, () => worker());
  await Promise.all(workers);
  while (next < items.length) save(next++, { status: "skipped" });
  return results;
}
