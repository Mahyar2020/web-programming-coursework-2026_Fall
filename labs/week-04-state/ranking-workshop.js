import { compareBySeats, compareBySeatsThenId, events } from "./ranking-model.js";

const turkish = new URLSearchParams(location.search).get("lang") === "tr";
const say = (en, tr) => turkish ? tr : en;
const element = id => document.getElementById(id);

document.documentElement.lang = turkish ? "tr" : "en";
document.title = say("Event ranking workshop | Campus Hub", "Etkinlik sıralama atölyesi | Campus Hub");
const labels = {
  course: say("Campus Hub · Week 4", "Campus Hub · 4. hafta"),
  heading: say("Event ranking workshop", "Etkinlik sıralama atölyesi"),
  intro: say(
    "Compare what happens to tied events when you reverse the input order.",
    "Girdi sırasını tersine çevirip aynı sayıda boş yeri olan etkinlikleri karşılaştırın.",
  ),
  "source-title": say("Input order", "Girdi sırası"),
  reverse: say("Reverse input order", "Girdi sırasını ters çevir"),
  "seats-title": say("Available seats", "Boş yer sayısı"),
  "seats-rule": say("Highest count first. A tie keeps input order.",
    "En çok boş yeri olan başa gelir. Eşitlikte girdi sırası korunur."),
  "ids-title": say("Available seats, then ID", "Önce boş yer, sonra kimlik"),
  "ids-rule": say("Highest count first. Break a tie by event ID.",
    "En çok boş yeri olan başa gelir. Eşitliği etkinlik kimliği çözer."),
};
for (const [id, label] of Object.entries(labels)) element(id).textContent = label;

let input = events;

function showOrder(target, records) {
  const items = records.map(({ id, remaining }) => {
    const li = document.createElement("li");
    li.textContent = say(`${id} · ${remaining} available`, `${id} · ${remaining} boş yer`);
    return li;
  });
  element(target).replaceChildren(...items);
}

function render() {
  showOrder("source", input);
  showOrder("seats", input.toSorted(compareBySeats));
  showOrder("ids", input.toSorted(compareBySeatsThenId));
}

element("reverse").addEventListener("click", () => {
  input = input.toReversed();
  render();
  element("status").textContent = say(
    "Input reversed. The available-seats ranking follows the new order of the tie.",
    "Girdi tersine çevrildi. Boş yere göre sıralama, eşit iki etkinliğin yeni sırasını izliyor.",
  );
});
render();
