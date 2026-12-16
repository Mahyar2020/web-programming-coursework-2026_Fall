const failure = reason => ({ ok: false, reason });

export function applyEventEdit(current, text) {
  if (typeof text !== "string") return failure("syntax");
  let edit;
  try {
    edit = JSON.parse(text);
  } catch (error) {
    if (!(error instanceof SyntaxError)) throw error;
    return failure("syntax");
  }
  if (edit === null || typeof edit !== "object" || Array.isArray(edit)) {
    return failure("shape");
  }
  if (Object.keys(edit).some(key => key !== "note" && key !== "seats")) {
    return failure("field");
  }

  const seats = Object.hasOwn(edit, "seats") ? edit.seats : current.seats;
  const note = Object.hasOwn(edit, "note") ? edit.note : current.note;
  if (!Number.isSafeInteger(seats) || seats < 0) return failure("seats");
  if (note !== null && typeof note !== "string") return failure("note");

  return { ok: true, event: { ...current, seats, note } };
}
