import assert from "node:assert/strict";
import test from "node:test";
import { formatPrice, parseMinorUnits, quoteTickets } from "./price-model.js";

test("decimal text becomes exact minor units without binary conversion", () => {
  assert.equal(parseMinorUnits("19.95"), 1995n);
  assert.equal(parseMinorUnits(" 0.1 "), 10n);
  assert.equal(parseMinorUnits("42"), 4200n);
  assert.equal(parseMinorUnits("0"), 0n);
});

test("the input contract rejects commas, excess fraction digits, and other syntax", () => {
  for (const price of ["", "19,95", "1.005", "-1", "1e2", ".50", "100000000"]) {
    assert.equal(parseMinorUnits(price), null, price);
  }
  for (const quantity of ["0", "100", "2.5", "1e1"]) {
    assert.deepEqual(quoteTickets("19.95", quantity), { ok: false, field: "quantity" });
  }
});

test("the same exact total is formatted in two locales", () => {
  const quote = quoteTickets("19.95", "3");
  assert.deepEqual(quote, { ok: true, unitMinor: 1995n, totalMinor: 5985n });
  assert.match(formatPrice(quote.totalMinor, "en-GB"), /59\.85/);
  assert.match(formatPrice(quote.totalMinor, "tr-TR"), /59,85/);
  assert.match(formatPrice(1n, "tr-TR"), /0,01/);
  assert.match(formatPrice(900719925474099301n, "en-GB"), /9,007,199,254,740,993\.01/);
});
