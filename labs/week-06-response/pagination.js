export class PageProblem extends Error {
  constructor(kind, detail) {
    super(detail);
    this.kind = kind;
  }
}

const pageLimit = 20;

function validatePage(page) {
  const validCursor = page?.nextCursor === null
    || (typeof page?.nextCursor === "string" && page.nextCursor.length > 0);
  const validEvents = Array.isArray(page?.events) && page.events.every((event) =>
    typeof event?.id === "string" && event.id.trim() !== ""
      && typeof event?.title === "string" && event.title.trim() !== "");
  if (!validCursor || !validEvents) {
    throw new PageProblem("shape", "Expected an events array and a cursor or null.");
  }
}

export async function* iterateEvents(loadPage, { signal, report = () => {} } = {}) {
  const requested = new Set();
  let cursor = null;
  try {
    do {
      signal?.throwIfAborted();
      if (requested.has(cursor)) throw new PageProblem("cycle", "The next cursor was already requested.");
      if (requested.size >= pageLimit) throw new PageProblem("limit", "The page limit was reached.");
      requested.add(cursor);
      const number = requested.size;
      report("request", { number, cursor });
      const page = await loadPage(cursor, signal);
      signal?.throwIfAborted();
      validatePage(page);
      report("page", { number, count: page.events.length, nextCursor: page.nextCursor });
      for (const event of page.events) {
        signal?.throwIfAborted();
        yield event;
      }
      cursor = page.nextCursor;
    } while (cursor !== null);
  } finally {
    report("closed");
  }
}
