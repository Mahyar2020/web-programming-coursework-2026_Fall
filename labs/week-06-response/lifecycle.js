export class ResponseProblem extends Error {
  constructor(kind, detail) {
    super(detail);
    this.kind = kind;
  }
}

export async function readEvents(url, signal, report = () => {}) {
  const response = await fetch(url, { headers: { Accept: "application/json" }, signal });
  const contentType = response.headers.get("Content-Type");
  report("headers", {
    status: response.status,
    retryAfter: response.headers.get("Retry-After"),
    contentType,
    url: response.url,
    redirected: response.redirected,
  });
  if (!response.ok) throw new ResponseProblem("http", String(response.status));

  const mediaType = (contentType ?? "").split(";")[0].trim().toLowerCase();
  if (mediaType !== "application/json") {
    throw new ResponseProblem("media", mediaType || "(none)");
  }

  report("waiting");
  let data;
  try {
    data = await response.json();
  } catch (error) {
    if (error instanceof SyntaxError) throw new ResponseProblem("syntax", error.message);
    throw error; // An abort or a read failure is not invalid JSON syntax.
  }
  report("decoded");

  if (!Array.isArray(data?.events) || !data.events.every((event) =>
    event !== null && typeof event === "object"
      && typeof event.id === "string" && event.id.length > 0
      && typeof event.title === "string" && event.title.length > 0
  )) {
    throw new ResponseProblem("shape", "Expected an array of events with id and title.");
  }
  return data.events;
}
