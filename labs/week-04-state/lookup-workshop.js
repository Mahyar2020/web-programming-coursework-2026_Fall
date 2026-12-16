import { attachRooms, indexRooms, scanRooms } from "./lookup-model.js";

const turkish = new URLSearchParams(location.search).get("lang") === "tr";
const say = (en, tr) => turkish ? tr : en;
const element = id => document.getElementById(id);
const events = [
  { title: say("Robotics Night", "Robotik Gecesi"), roomCode: "ENG-101" },
  { title: say("Optics Demo", "Optik Gösterimi"), roomCode: "SCI-101" },
  { title: say("Web Clinic", "Web Atölyesi"), roomCode: "ENG-101" },
  { title: say("Design Studio", "Tasarım Atölyesi"), roomCode: "ART-201" },
];
const baseRooms = [
  { code: "ENG-101", name: say("Engineering Lab", "Mühendislik Laboratuvarı") },
  { code: "SCI-101", name: say("Science Lab", "Fen Laboratuvarı") },
];
const studio = { code: "ART-201", name: say("Arts Studio", "Sanat Stüdyosu") };
let rooms = baseRooms;

if (turkish) {
  document.documentElement.lang = "tr";
  document.title = "Salon eşleme atölyesi | Campus Hub";
  const labels = {
    course: "Campus Hub · 4. hafta",
    heading: "Salon eşleme atölyesi",
    intro: "Her etkinliği koduyla bir salona bağlayın ve iki algoritmanın yaptığı işlemleri karşılaştırın.",
    add: "ART-201'i ekle",
    duplicate: "Yinelenen salon kodunu dene",
    reset: "Salon listesini başa al",
    "rows-title": "Girdi sırasına göre etkinlikler",
    "counts-title": "Salon listesinde yapılan işlemler",
    "comparisons-label": "Tekrarlanan taramalarda kod karşılaştırması",
    "entries-label": "Map'e eklenen salon girdisi",
    "reads-label": "Etkinlikler için Map araması",
  };
  for (const [id, label] of Object.entries(labels)) element(id).textContent = label;
}

function render() {
  const index = indexRooms(rooms);
  const rows = attachRooms(events, index);
  const { comparisons } = scanRooms(events, rooms);
  const list = element("rows");
  list.replaceChildren();
  for (const row of rows) {
    const title = document.createElement("dt");
    const detail = document.createElement("dd");
    title.textContent = row.title;
    const name = row.room?.name ?? say("Room unavailable", "Salon bilgisi bulunamadı");
    detail.textContent = `${row.roomCode} · ${name}`;
    list.append(title, detail);
  }
  element("comparisons").textContent = comparisons;
  element("entries").textContent = index.size;
  element("reads").textContent = rows.length;
  element("state").textContent = rows.some(row => row.room === null)
    ? say("One event has a code with no matching room.", "Bir etkinliğin kodu salon listesinde bulunamadı.")
    : say("All four events now have room records.", "Dört etkinliğin de salon kaydı bulundu.");
  element("add").disabled = index.has(studio.code);
}

element("add").addEventListener("click", () => {
  rooms = [...rooms, studio];
  render();
});
element("duplicate").addEventListener("click", () => {
  try {
    indexRooms([...rooms, { ...rooms[0] }]);
  } catch (error) {
    if (!(error instanceof RangeError)) throw error;
    element("state").textContent = say(
      "ENG-101 was rejected as a duplicate. The displayed schedule is unchanged.",
      "Yinelenen ENG-101 kaydı reddedildi. Ekrandaki çizelge değişmedi."
    );
  }
});
element("reset").addEventListener("click", () => {
  rooms = baseRooms;
  render();
});
render();
