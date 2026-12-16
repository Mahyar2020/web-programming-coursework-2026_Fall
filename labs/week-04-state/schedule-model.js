export function searchKey(text, locale) {
  return text.trim().normalize("NFC").toLocaleLowerCase(locale).normalize("NFC");
}

export function findEvents(events, query, locale) {
  const key = searchKey(query, locale);
  return events.filter(event => searchKey(event.title, locale).includes(key));
}

export function parseUtcSeconds(text) {
  if (typeof text !== "string" || !/^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$/.test(text)) {
    throw new RangeError("Use YYYY-MM-DDTHH:mm:ssZ.");
  }

  const instant = new Date(text);
  if (Number.isNaN(instant.getTime()) || instant.toISOString() !== text.replace("Z", ".000Z")) {
    throw new RangeError("Enter an actual calendar date and time.");
  }
  return instant;
}

export function eventClock(instant, locale, timeZone) {
  const formatter = new Intl.DateTimeFormat(locale, {
    timeZone,
    year: "numeric",
    month: "2-digit",
    day: "2-digit",
    hour: "2-digit",
    minute: "2-digit",
    hourCycle: "h23",
  });
  return formatter.formatToParts(instant);
}
