import { categories, type EventRecord } from "./types";

function isRecord(value: unknown): value is Record<string, unknown> {
  return typeof value === "object" && value !== null;
}

function isEventRecord(value: unknown): value is EventRecord {
  // TODO 1: Explain why the parameter is unknown, then verify every required field.
  // unknown kullanıyoruz çünkü dışarıdan gelen verinin tipini önceden bilmiyoruz.
// Bu nedenle veriyi kullanmadan önce her alanın tipini ve geçerliliğini kontrol ediyoruz.
// Böylece hatalı verilerin EventRecord olarak kabul edilmesini engelliyoruz.
  if (!isRecord(value)) return false;
  const capacity = value.capacity;
  const registered = value.registered;
  const fieldsAreValid =
    typeof value.id === "string" &&
    value.id.length > 0 &&
    typeof value.title === "string" &&
    value.title.length > 0 &&
    typeof value.date === "string" &&
    typeof capacity === "number" &&
    Number.isInteger(capacity) &&
    capacity >= 0 &&
    typeof registered === "number" &&
    Number.isInteger(registered) &&
    registered >= 0 &&
    typeof value.description === "string" &&
    typeof value.category === "string" &&
    categories.includes(value.category as (typeof categories)[number]);

  return fieldsAreValid && registered <= capacity;
}

export function parseEvents(value: unknown): readonly EventRecord[] {
  // TODO 2: Reject non-arrays and arrays containing an invalid event object.
  if (!Array.isArray(value) || !value.every(isEventRecord)) {
    throw new TypeError("The event response does not match the expected contract.");
  }
  return value;
}
