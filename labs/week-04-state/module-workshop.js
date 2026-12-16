import { remaining, reserveSeat } from "./seat-pool.js";
import { readSeatSummary } from "./seat-summary.js";

const openingCount = remaining;
const turkish = new URLSearchParams(location.search).get("lang") === "tr";
const say = (en, tr) => turkish ? tr : en;
const element = id => document.getElementById(id);

document.documentElement.lang = turkish ? "tr" : "en";
document.title = say("Module workshop | Campus Hub", "Modül atölyesi | Campus Hub");
const labels = {
  course: say("Campus Hub · Week 4", "Campus Hub · 4. hafta"),
  heading: say("Module workshop", "Modül atölyesi"),
  intro: say(
    "Reserve a seat and compare the two reads with the opening count.",
    "Bir yer ayırın ve iki modülün okuduğu değeri başlangıç sayısıyla karşılaştırın.",
  ),
  "action-title": say("Reserve a seat", "Yer ayırın"),
  "reads-title": say("Compare two reads", "İki okumayı karşılaştırın"),
  "live-title": say("Live import", "Canlı içe aktarım"),
  "snapshot-title": say("Opening value", "Başlangıç değeri"),
  "summary-title": say("Read from a second module", "İkinci modülden okuyun"),
  reserve: say("Reserve one seat", "Bir yer ayır"),
};
for (const [id, label] of Object.entries(labels)) element(id).textContent = label;

function render() {
  element("live").textContent = remaining;
  element("snapshot").textContent = openingCount;
  element("summary").textContent = JSON.stringify(readSeatSummary(), null, 2);
}

element("reserve").addEventListener("click", () => {
  const accepted = reserveSeat();
  element("status").textContent = accepted
    ? say("One seat reserved.", "Bir yer ayrıldı.")
    : say("The event is full.", "Etkinlik dolu.");
  render();
});
render();
