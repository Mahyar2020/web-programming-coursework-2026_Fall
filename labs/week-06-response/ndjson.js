export class StreamProblem extends Error {
  constructor(kind, detail) {
    super(detail);
    this.kind = kind;
  }
}

const maxLineLength = 4096;

export async function readEventLines(body, { onEvent, onProgress }) {
  const reader = body.getReader();
  const decoder = new TextDecoder("utf-8", { fatal: true });
  let pending = "";
  let bytes = 0;
  let ended = false;

  function decode(chunk, stream) {
    try {
      return decoder.decode(chunk, { stream });
    } catch (error) {
      throw new StreamProblem("encoding", error.message);
    }
  }

  function consume(text) {
    pending += text;
    let end = pending.indexOf("\n");
    while (end !== -1) {
      if (end > maxLineLength) throw new StreamProblem("length", "Record exceeds the line limit.");
      const line = pending.slice(0, end).replace(/\r$/, "");
      pending = pending.slice(end + 1);
      let event;
      try {
        event = JSON.parse(line);
      } catch (error) {
        throw new StreamProblem("syntax", error.message);
      }
      if (event === null || typeof event !== "object"
        || typeof event.id !== "string" || event.id.trim() === ""
        || typeof event.title !== "string" || event.title.trim() === "") {
        throw new StreamProblem("shape", "Expected an event with id and title.");
      }
      onEvent(event);
      end = pending.indexOf("\n");
    }
    if (pending.length > maxLineLength) throw new StreamProblem("length", "Record exceeds the line limit.");
    onProgress({ bytes, pending });
  }

  try {
    while (true) {
      const { done, value } = await reader.read();
      if (done) break;
      bytes += value.byteLength;
      consume(decode(value, true));
    }
    ended = true;
    consume(decode(undefined, false));
    if (pending !== "") {
      throw new StreamProblem("framing", "The final record has no terminating newline.");
    }
  } finally {
    if (!ended) {
      // A failed source may reject cancellation too. Preserve the original failure.
      await reader.cancel().catch(() => {});
    }
    reader.releaseLock();
  }
}
