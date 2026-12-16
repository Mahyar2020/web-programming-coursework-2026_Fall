import { RegistrationLedger } from "./registration-ledger.js";

const turkish = new URLSearchParams(location.search).get("lang") === "tr";
const say = (en, tr) => turkish ? tr : en;
const element = id => document.getElementById(id);

document.documentElement.lang = turkish ? "tr" : "en";
document.title = say("Registration ledger workshop | Campus Hub", "Kayıt defteri atölyesi | Campus Hub");
const labels = {
  course: say("Campus Hub · Week 4", "Campus Hub · 4. hafta"),
  heading: say("Registration ledger workshop", "Kayıt defteri atölyesi"),
  intro: say(
    "Start with four seats and one registration. Request seats, then compare the live ledger with its opening record.",
    "Dört yer ve bir kayıtla başlayın. Yer ayırıp güncel kayıt defterini başlangıç kaydıyla karşılaştırın.",
  ),
  "request-title": say("Request seats", "Yer ayırın"),
  "reserve-two": say("Reserve two seats", "İki yer ayır"),
  "reserve-one": say("Reserve one seat", "Bir yer ayır"),
  "ledger-title": say("Read the instance", "Örneği okuyun"),
  "record-title": say("Read the opening record", "Başlangıç kaydını okuyun"),
};
for (const [id, label] of Object.entries(labels)) element(id).textContent = label;

const ledger = new RegistrationLedger(4, 1);
const openingRecord = ledger.toRecord();
element("opening-record").textContent = JSON.stringify(openingRecord);

function render() {
  element("remaining").textContent = ledger.remaining;
  element("keys").textContent = JSON.stringify(Object.keys(ledger));
  element("live-record").textContent = JSON.stringify(ledger.toRecord());
}

function attempt(count) {
  const accepted = ledger.reserve(count);
  element("status").textContent = accepted
    ? say(count === 1 ? "One seat reserved." : "Two seats reserved.", `${count} yer ayrıldı.`)
    : say("There are not enough seats for that request.", "Bu istek için yeterli boş yer yok.");
  render();
}

element("reserve-two").addEventListener("click", () => attempt(2));
element("reserve-one").addEventListener("click", () => attempt(1));
render();
