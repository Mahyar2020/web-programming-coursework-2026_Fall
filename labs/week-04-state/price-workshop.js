import { formatPrice, quoteTickets } from "./price-model.js";

const turkish = new URLSearchParams(location.search).get("lang") === "tr";
const say = (en, tr) => turkish ? tr : en;
const element = id => document.getElementById(id);

document.documentElement.lang = turkish ? "tr" : "en";
document.title = say("Ticket price workshop | Campus Hub", "Bilet ücreti atölyesi | Campus Hub");
const labels = {
  course: say("Campus Hub · Week 4", "Campus Hub · 4. hafta"),
  heading: say("Ticket price workshop", "Bilet ücreti atölyesi"),
  intro: say("Follow a ticket price from typed text to a formatted total.",
    "Bilet ücretini metin girişinden ekranda gösterilen toplama kadar izleyin."),
  "inputs-title": say("Read the input", "Girdiyi okuyun"),
  "price-label": say("Unit price in lira", "Lira cinsinden birim ücret"),
  "price-help": say("Use a dot and up to two decimal digits.", "Nokta ve en fazla iki ondalık basamak kullanın."),
  "quantity-label": say("Tickets (1–99)", "Bilet sayısı (1–99)"),
  "math-title": say("Calculate in kuruş", "Kuruş üzerinden hesaplayın"),
  "approximation-label": say("Binary floating-point example", "İkili kayan nokta örneği"),
  "unit-label": say("Unit price as BigInt", "BigInt olarak birim ücret"),
  "total-label": say("Total as BigInt", "BigInt olarak toplam"),
  "output-title": say("Format the same total", "Aynı toplamı biçimlendirin"),
  "en-label": say("English (United Kingdom)", "İngilizce (Birleşik Krallık)"),
  "tr-label": say("Turkish (Türkiye)", "Türkçe (Türkiye)"),
};
for (const [id, label] of Object.entries(labels)) element(id).textContent = label;
element("approximation").textContent = `0.1 + 0.2 = ${0.1 + 0.2}`;

const price = element("price");
const quantity = element("quantity");
const messages = {
  price: say("Enter up to eight whole digits and at most two decimal digits.",
    "Tam kısma en fazla sekiz, noktadan sonra en fazla iki rakam girin."),
  quantity: say("Enter a whole number from 1 to 99.", "1 ile 99 arasında bir tam sayı girin."),
};

function render() {
  const quote = quoteTickets(price.value, quantity.value);
  price.setAttribute("aria-invalid", String(!quote.ok && quote.field === "price"));
  quantity.setAttribute("aria-invalid", String(!quote.ok && quote.field === "quantity"));
  element("status").textContent = quote.ok ? "" : messages[quote.field];
  element("unit").textContent = quote.ok ? `${quote.unitMinor}n` : "—";
  element("total").textContent = quote.ok ? `${quote.totalMinor}n` : "—";
  element("en-total").textContent = quote.ok ? formatPrice(quote.totalMinor, "en-GB") : "—";
  element("tr-total").textContent = quote.ok ? formatPrice(quote.totalMinor, "tr-TR") : "—";
}

price.addEventListener("input", render);
quantity.addEventListener("input", render);
render();
