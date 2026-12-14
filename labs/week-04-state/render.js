import { compareCopies, compareScans, inspectSeatBytes } from "./state.js";

const tr = new URLSearchParams(location.search).get("lang") === "tr";
const say = (en, turkish) => tr ? turkish : en;
const results = document.querySelector("#results");

document.documentElement.lang = tr ? "tr" : "en";
document.title = say("JavaScript state workshop | Campus Hub", "JavaScript durum atölyesi | Campus Hub");
document.querySelector("#course").textContent = say("Campus Hub · Week 4", "Campus Hub · 4. hafta");
document.querySelector("#heading").textContent = say("JavaScript state workshop", "JavaScript durum atölyesi");
document.querySelector("#intro").textContent = say(
  "Follow what each operation shares, visits, or copies.",
  "Her işlemin neyi paylaştığını, okuduğunu veya kopyaladığını izleyin.",
);

function showResult(title, rows) {
  const section = document.createElement("section");
  const heading = document.createElement("h2");
  heading.textContent = title;
  const list = document.createElement("dl");
  for (const [label, value] of rows) {
    const term = document.createElement("dt");
    const detail = document.createElement("dd");
    term.textContent = label;
    detail.textContent = value;
    list.append(term, detail);
  }
  section.append(heading, list);
  results.append(section);
}

const copyNames = {
  published: say("Published record", "Yayımlanan kayıt"),
  shallow: say("Shallow copy", "Sığ kopya"),
  edited: say("Edited path", "Değiştirilen yol"),
  snapshot: say("Structured clone", "Yapılandırılmış kopya"),
};
showResult(say("1. Who shares the room?", "1. Oda nesnesi kiminle ortak?"),
  compareCopies().map(({ key, room, shared }) => [
    copyNames[key],
    `${room} · ${shared ? say("same room object", "aynı oda nesnesi") : say("separate object", "ayrı nesne")}`,
  ]));

const events = [
  { id: "studio", seats: 0 },
  { id: "garden", seats: 2 },
  { id: "hall", seats: 4 },
];
const scans = compareScans(events);
showResult(say("2. When does the scan stop?", "2. Tarama ne zaman durur?"), [
  [say("First result", "İlk sonuç"), scans.first.join(", ")],
  [say("Trace with break", "break ile yürütme izi"), scans.firstTrace.join(" → ")],
  [say("All results", "Tüm sonuçlar"), scans.all.join(", ")],
  [say("Trace to exhaustion", "Sonuna kadar yürütme izi"), scans.allTrace.join(" → ")],
]);

const bytes = inspectSeatBytes();
showResult(say("3. Which bytes change?", "3. Hangi baytlar değişir?"), [
  [say("Copy made with slice()", "slice() ile alınan kopya"), `[${bytes.original.join(", ")}]`],
  [say("Shared buffer after write", "Yazma sonrası ortak tampon"), `[${bytes.current.join(", ")}]`],
  [say("Big-endian value after write", "Yazma sonrası büyük uçlu değer"), String(bytes.value)],
]);

document.querySelector("#loading").hidden = true;
