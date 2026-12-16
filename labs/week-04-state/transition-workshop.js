import { describeInterval } from "./transition-model.js";

const turkish = new URLSearchParams(location.search).get("lang") === "tr";
const say = (en, tr) => turkish ? tr : en;
const element = id => document.getElementById(id);
const examples = {
  overlap: {
    start: "2026-11-01T05:30:00Z",
    end: "2026-11-01T06:30:00Z",
    observation: say("Both clocks read 01:30. Their offsets distinguish the two instants.",
      "İki saat de 01.30'u gösterir. UTC farkları bunların ayrı zaman anları olduğunu gösterir."),
  },
  gap: {
    start: "2026-03-08T06:59:00Z",
    end: "2026-03-08T07:00:00Z",
    observation: say("The local clock moves straight from 01:59 to 03:00.",
      "Yerel saat 01.59'dan doğrudan 03.00'a geçer."),
  },
  day: {
    start: "2026-03-07T14:00:00Z",
    end: "2026-03-08T13:00:00Z",
    observation: say("Two consecutive dates at 09:00 are 23 hours apart.",
      "Ardışık iki günün saat 09.00 anları arasında 23 saat vardır."),
  },
};

if (turkish) {
  document.documentElement.lang = "tr";
  document.title = "Saat değişimi atölyesi | Campus Hub";
  const labels = {
    course: "Campus Hub · 4. hafta",
    heading: "Saat değişimi atölyesi",
    intro: "Campus Hub'ın New York'taki ortağı iki farklı varış için aynı saati bildiriyor. Kayıtlardaki zamanları karşılaştırın.",
    "case-label": "Örnek",
    "overlap-option": "Sonbaharda tekrarlanan saat",
    "gap-option": "İlkbaharda atlanan saat",
    "day-option": "İki takvim gününde saat 09.00",
    "start-heading": "Başlangıç",
    "end-heading": "Bitiş",
    "elapsed-heading": "Geçen süre",
  };
  for (const [id, label] of Object.entries(labels)) element(id).textContent = label;
}

function render() {
  const { start, end, observation } = examples[element("case").value];
  const { startParts, endParts, elapsedMinutes } = describeInterval(
    start, end, say("en-GB", "tr-TR"), "America/New_York"
  );
  element("start-utc").textContent = start;
  element("end-utc").textContent = end;
  element("start-local").textContent = startParts.map(part => part.value).join("");
  element("end-local").textContent = endParts.map(part => part.value).join("");
  const unit = say(elapsedMinutes === 1 ? "minute" : "minutes", "dakika");
  element("elapsed").textContent = `${elapsedMinutes} ${unit}`;
  element("observation").textContent = observation;
}

element("case").addEventListener("change", render);
render();
