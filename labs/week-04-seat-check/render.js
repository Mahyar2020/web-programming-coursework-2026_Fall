import { available, examples } from "./cases.js";
import { previewSeats } from "./seat-check.js";

const messages = {
  en: {
    errors: {
      "not-text": "A text value is required.",
      blank: "Enter a seat count.",
      syntax: "Use only decimal digits.",
      unsafe: "Not a safe integer.",
      range: "Request 1 to 8 seats.",
    },
    fits: (remaining) => `Fits · ${remaining} left if confirmed`,
    short: (shortBy) => `Not enough seats · short by ${shortBy}`,
  },
  tr: {
    errors: {
      "not-text": "Metin girin.",
      blank: "Yer sayısını girin.",
      syntax: "Yalnızca onluk rakamları kullanın.",
      unsafe: "Güvenli tam sayı değil.",
      range: "1 ile 8 arasında yer isteyin.",
    },
    fits: (remaining) => `Yer yeterli · onaylanırsa ${remaining} boş yer kalır`,
    short: (shortBy) => `Yer yetersiz · ${shortBy} yer daha gerekli`,
  },
};

const wording = messages[document.documentElement.lang];
const rows = examples.map((raw) => {
  const result = previewSeats(raw, available);
  const label = result.kind === "invalid" ? wording.errors[result.reason]
    : result.kind === "fits" ? wording.fits(result.remaining)
    : wording.short(result.shortBy);
  const row = document.createElement("tr");
  row.dataset.kind = result.kind;
  // Conversion alone is shown for comparison and never controls the decision.
  for (const value of [JSON.stringify(raw), String(Number(raw)), label]) {
    row.insertCell().textContent = value;
  }
  return row;
});

document.querySelector("tbody").replaceChildren(...rows);
