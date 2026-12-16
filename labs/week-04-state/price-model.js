const pricePattern = /^([0-9]{1,8})(?:\.([0-9]{1,2}))?$/;
const quantityPattern = /^[1-9][0-9]?$/;

export function parseMinorUnits(priceText) {
  const match = pricePattern.exec(priceText.trim());
  if (!match) return null;

  const [, whole, fraction = ""] = match;
  return BigInt(whole) * 100n + BigInt(fraction.padEnd(2, "0"));
}

export function quoteTickets(priceText, quantityText) {
  const unitMinor = parseMinorUnits(priceText);
  if (unitMinor === null) return { ok: false, field: "price" };

  const quantity = quantityText.trim();
  if (!quantityPattern.test(quantity)) return { ok: false, field: "quantity" };

  return { ok: true, unitMinor, totalMinor: unitMinor * BigInt(quantity) };
}

export function formatPrice(totalMinor, locale) {
  const whole = totalMinor / 100n;
  const fraction = String(totalMinor % 100n).padStart(2, "0");
  const decimal = `${whole}.${fraction}`;
  return new Intl.NumberFormat(locale, { style: "currency", currency: "TRY" }).format(decimal);
}
