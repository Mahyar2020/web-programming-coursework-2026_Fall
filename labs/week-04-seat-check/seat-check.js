export const MAX_PARTY = 8;

export function parseSeatRequest(raw) {
  if (typeof raw !== "string") return { ok: false, reason: "not-text" };

  const text = raw.trim();
  if (text === "") return { ok: false, reason: "blank" };
  if (!/^[0-9]+$/.test(text)) return { ok: false, reason: "syntax" };

  const requested = Number(text);
  if (!Number.isSafeInteger(requested)) return { ok: false, reason: "unsafe" };
  if (requested < 1 || requested > MAX_PARTY) return { ok: false, reason: "range" };

  return { ok: true, requested };
}

export function previewSeats(raw, available) {
  if (!Number.isSafeInteger(available) || available < 0) {
    throw new RangeError("Available seats must be a non-negative safe integer.");
  }

  const request = parseSeatRequest(raw);
  if (!request.ok) return { kind: "invalid", reason: request.reason };

  const { requested } = request;
  return requested <= available
    ? { kind: "fits", requested, remaining: available - requested }
    : { kind: "not-enough", requested, shortBy: requested - available };
}
