import { eventClock, findEvents, parseUtcSeconds, searchKey } from "./schedule-model.js";

const turkish = new URLSearchParams(location.search).get("lang") === "tr";
const language = turkish ? "tr" : "en";
const locale = turkish ? "tr-TR" : "en-GB";
const say = (en, tr) => turkish ? tr : en;
document.documentElement.lang = language;
document.title = say("Event search and time workshop", "Etkinlik arama ve zaman atölyesi");
document.querySelector("#course").textContent = say("Campus Hub · Week 4", "Campus Hub · 4. hafta");
document.querySelector("#heading").textContent = document.title;
document.querySelector("#intro").textContent = say(
  "Follow a title through a search and an instant through two clocks.",
  "Bir başlığın aramada nasıl eşleştiğini ve aynı anın iki saatte nasıl göründüğünü izleyin.",
);

function showPanel(title, rows) {
  const section = document.createElement("section");
  const heading = document.createElement("h2");
  heading.textContent = title;
  section.append(heading);
  const list = document.createElement("dl");
  for (const [label, value] of rows) {
    const term = document.createElement("dt");
    const detail = document.createElement("dd");
    term.textContent = label;
    detail.textContent = value;
    list.append(term, detail);
  }
  section.append(list);
  document.querySelector("#results").append(section);
}

const events = [{ title: "İLETİŞİM Atölyesi" }, { title: "Işık Laboratuvarı" }];
const query = "  iletişim  ";
const titles = findEvents(events, query, "tr-TR").map(event => event.title);
const defaultMatch = events.some(event => event.title.toLowerCase().includes(query.trim().toLowerCase()));
showPanel(say("1. Preserve the title, prepare the search", "1. Başlığı koruyun, arama metnini hazırlayın"), [
  [say("Query before trimming", "Boşlukları alınmadan önce sorgu"), JSON.stringify(query)],
  [say("Search key in Turkish", "Türkçe arama anahtarı"), searchKey(query, "tr-TR")],
  [say("Original title returned", "Dönen özgün başlık"), titles.join(", ") || say("No matching event", "Eşleşen etkinlik yok")],
  [say("Match with default lowercasing", "Varsayılan küçük harfle eşleşme"),
    String(defaultMatch)],
]);

const source = "2026-12-16T22:30:00Z";
const instant = parseUtcSeconds(source);
const label = timeZone => eventClock(instant, locale, timeZone).map(part => part.value).join("");
showPanel(say("2. Keep the instant, choose the clock", "2. Anı koruyun, saati seçin"), [
  [say("Stored instant", "Saklanan an"), source],
  ["UTC", label("UTC")],
  ["Europe/Istanbul", label("Europe/Istanbul")],
]);

document.querySelector("#loading").hidden = true;
