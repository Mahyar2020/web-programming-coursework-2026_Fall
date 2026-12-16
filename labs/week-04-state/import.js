import { importEvents } from "./import-model.js";

const turkish = new URLSearchParams(location.search).get("lang") === "tr";
const say = (en, tr) => turkish ? tr : en;
document.documentElement.lang = turkish ? "tr" : "en";
document.title = say("JSON import workshop | Campus Hub", "JSON içe aktarma atölyesi | Campus Hub");
document.querySelector("#course").textContent = say("Campus Hub · Week 4", "Campus Hub · 4. hafta");
document.querySelector("#heading").textContent = say("JSON import workshop", "JSON içe aktarma atölyesi");
document.querySelector("#intro").textContent = say(
  "The current event list changes after every record in a batch passes.",
  "Bir gruptaki tüm kayıtlar denetimden geçince etkinlik listesi güncellenir.",
);

const valid = [
  { id: "0042", title: "Robotics night", seats: 4, startsAt: "2026-12-16T22:30:00Z" },
  { id: "garden", title: "Garden walk", seats: 0, startsAt: "2026-12-17T09:00:00Z" },
];
const cases = [
  [say("Valid batch", "Geçerli kayıt grubu"), JSON.stringify({ version: 1, events: valid })],
  [say("Malformed text", "Bozuk metin"), '{"version":1,"events":[}'],
  [say("Invalid second record", "Geçersiz ikinci kayıt"), JSON.stringify({
    version: 1,
    events: [{ ...valid[0], id: "library" }, { ...valid[1], seats: "4" }],
  })],
];
const reasons = {
  syntax: say("Invalid JSON text", "Geçersiz JSON metni"),
  object: say("Expected a record", "Kayıt bekleniyor"),
  version: say("Unsupported format version", "Desteklenmeyen biçim sürümü"),
  array: say("Expected an event array", "Etkinlik dizisi bekleniyor"),
  id: say("Use a trimmed, non-empty string ID", "Boşluksuz, boş olmayan bir kimlik dizgesi kullanın"),
  duplicate: say("Repeated event ID", "Yinelenen etkinlik kimliği"),
  title: say("Expected a non-empty title", "Boş olmayan bir başlık bekleniyor"),
  seats: say("Expected a nonnegative safe integer", "Negatif olmayan güvenli bir tamsayı bekleniyor"),
  date: say("Expected a real date in UTC seconds format", "UTC saniye biçiminde geçerli bir tarih bekleniyor"),
};

const results = document.querySelector("#results");
let current = [];
for (const [label, text] of cases) {
  const result = importEvents(text);
  if (result.ok) current = result.events;
  const section = document.createElement("section");
  const heading = document.createElement("h2");
  heading.textContent = label;
  section.append(heading);
  const list = document.createElement("dl");
  const rows = [
    [say("Outcome", "Sonuç"), result.ok ? say("Accepted", "Kabul edildi") : reasons[result.reason]],
    [say("Location", "Konum"), result.ok ? "—" : result.path],
    [say("Current event IDs", "Geçerli etkinlik kimlikleri"), current.map(event => event.id).join(", ")],
  ];
  for (const [key, value] of rows) {
    const term = document.createElement("dt");
    const detail = document.createElement("dd");
    term.textContent = key;
    detail.textContent = value;
    list.append(term, detail);
  }
  section.append(list);
  results.append(section);
}
document.querySelector("#loading").hidden = true;
