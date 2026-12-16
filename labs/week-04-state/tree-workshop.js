import { countSeats, countSeatsWithStack, emptyProgramme, programme } from "./programme-tree.js";

const turkish = new URLSearchParams(location.search).get("lang") === "tr";
const say = (en, tr) => turkish ? tr : en;
const element = id => document.getElementById(id);
const names = {
  campus: "Campus Hub",
  engineering: say("Engineering", "Mühendislik"),
  robotics: say("Robotics night", "Robotik gecesi"),
  web: say("Web clinic", "Web atölyesi"),
  arts: say("Arts", "Sanat"),
  orchestra: say("Campus orchestra", "Kampüs orkestrası"),
};

document.documentElement.lang = turkish ? "tr" : "en";
document.title = say("Programme tree workshop | Campus Hub", "Program ağacı atölyesi | Campus Hub");
const countLabel = say("Total available seats", "Toplam boş yer");
const visitsLabel = say("Visit order", "Ziyaret sırası");
const labels = {
  course: say("Campus Hub · Week 4", "Campus Hub · 4. hafta"),
  heading: say("Programme tree workshop", "Program ağacı atölyesi"),
  intro: say(
    "Count the available seats in a nested event programme.",
    "İç içe gruplardan oluşan etkinlik programındaki boş yerleri sayın.",
  ),
  "tree-title": say("Input tree", "Girdi ağacı"),
  "case-label": say("Programme", "Program"),
  "full-label": say("Campus programme", "Kampüs programı"),
  "empty-label": say("Empty programme", "Boş program"),
  "recursive-title": say("Recursive calls", "Özyinelemeli çağrılar"),
  "stack-title": say("Explicit stack", "Açık yığın"),
  "recursive-count-label": countLabel,
  "stack-count-label": countLabel,
  "recursive-visits-label": visitsLabel,
  "stack-visits-label": visitsLabel,
};
for (const [id, label] of Object.entries(labels)) element(id).textContent = label;

function listItem(text) {
  const item = document.createElement("li");
  item.textContent = text;
  return item;
}

function renderNode(node) {
  const name = names[node.id];
  if ("seats" in node) return listItem(`${name} (${node.seats})`);

  const item = listItem(name);
  if (node.children.length > 0) {
    const list = document.createElement("ul");
    list.append(...node.children.map(renderNode));
    item.append(list);
  }
  return item;
}

function showCount(prefix, count, tree) {
  const visits = [];
  element(`${prefix}-count`).textContent = count(tree, id => visits.push(id));
  element(`${prefix}-visits`).replaceChildren(...visits.map(id => listItem(names[id])));
}

function render() {
  const tree = element("case").value === "empty" ? emptyProgramme : programme;
  element("tree").replaceChildren(renderNode(tree));
  showCount("recursive", countSeats, tree);
  showCount("stack", countSeatsWithStack, tree);
}

element("case").addEventListener("change", render);
render();
