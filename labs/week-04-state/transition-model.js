import { parseUtcSeconds } from "./schedule-model.js";

export function describeInterval(startText, endText, locale, timeZone) {
  const start = parseUtcSeconds(startText);
  const end = parseUtcSeconds(endText);
  const clock = new Intl.DateTimeFormat(locale, {
    timeZone,
    year: "numeric",
    month: "2-digit",
    day: "2-digit",
    hour: "2-digit",
    minute: "2-digit",
    hourCycle: "h23",
    timeZoneName: "shortOffset",
  });
  return {
    startParts: clock.formatToParts(start),
    endParts: clock.formatToParts(end),
    elapsedMinutes: (end.getTime() - start.getTime()) / 60_000,
  };
}
