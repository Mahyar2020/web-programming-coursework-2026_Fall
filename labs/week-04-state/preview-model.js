import { RegistrationLedger } from "./registration-ledger.js";

export class PreviewError extends Error {
  name = "PreviewError";
}

export function preparePreview(event) {
  const { title, capacity, registered } = event;
  let ledger;
  try {
    ledger = new RegistrationLedger(capacity, registered);
  } catch (cause) {
    if (!(cause instanceof RangeError)) throw cause;
    throw new PreviewError("Could not build the event seat preview.", { cause });
  }
  return { title, remaining: ledger.remaining };
}

export function attemptPreview(event, setBusy) {
  setBusy(true);
  try {
    return { ok: true, preview: preparePreview(event) };
  } catch (error) {
    if (!(error instanceof PreviewError)) throw error;
    return { ok: false, error };
  } finally {
    setBusy(false);
  }
}
