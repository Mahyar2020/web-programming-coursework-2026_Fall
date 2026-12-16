import { groupRoomEvents, summarizeRooms } from "./grouping-model.js";

const turkish = new URLSearchParams(location.search).get("lang") === "tr";
const say = (en, tr) => turkish ? tr : en;
const element = id => document.getElementById(id);
const engineering = { code: "ENG-101", name: "Lab 1" };
const science = { code: "SCI-101", name: engineering.name };
const events = [
  { title: say("Robotics Night", "Robotik Gecesi"), room: engineering, registered: 5 },
  { title: say("Web Clinic", "Web Atölyesi"), room: engineering, registered: 7 },
  { title: say("Optics Demo", "Optik Gösterimi"), room: science, registered: 4 },
];
const copiedRoom = { ...engineering };

if (turkish) {
  document.documentElement.lang = "tr";
  document.title = "Salon gruplama atölyesi | Campus Hub";
  const labels = {
    course: "Campus Hub · 4. hafta",
    heading: "Salon gruplama atölyesi",
    intro: "İki binada da Lab 1 adlı bir salon var. Salon adına, nesnesine ve koduna göre oluşan grupları karşılaştırın.",
    copy: "Web Atölyesi'nin salon nesnesini kopyala",
    restore: "Ortak salon nesnesine dön",
    "name-title": "Salon adı",
    "reference-title": "Salon nesnesi",
    "code-title": "Salon kodu",
  };
  for (const [id, label] of Object.entries(labels)) element(id).textContent = label;
}

function showGroups(id, entries) {
  const list = element(id);
  list.replaceChildren();
  for (const [key, group] of entries) {
    const title = document.createElement("dt");
    const description = document.createElement("dd");
    title.textContent = key;
    description.textContent = group.map(event => event.title).join(" · ");
    list.append(title, description);
  }
}

function render(copy) {
  const schedule = copy ? [
    events[0],
    { ...events[1], room: copiedRoom },
    events[2],
  ] : events;
  const { byName, byReference, byCode } = groupRoomEvents(schedule);
  showGroups("name-groups", Object.entries(byName));
  showGroups("reference-groups", [...byReference].map(([room, group]) => [
    room === copiedRoom ? `${room.code} · ${say("copy", "kopya")}` : room.code,
    group,
  ]));
  showGroups("code-groups", Object.entries(byCode));
  element("totals").textContent = summarizeRooms(schedule)
    .map(({ code, registrations }) => `${code} · ${registrations} ${say("registrations", "kayıt")}`)
    .join(" / ");
  element("state").textContent = copy
    ? say("Web Clinic now holds a different object with the same room fields.",
      "Web Atölyesi artık alanları aynı olan ayrı bir salon nesnesi kullanıyor.")
    : say("Robotics Night and Web Clinic share one ENG-101 object.",
      "Robotik Gecesi ve Web Atölyesi aynı ENG-101 nesnesini kullanıyor.");
  element("copy").disabled = copy;
  element("restore").disabled = !copy;
}

if (typeof Object.groupBy === "function" && typeof Map.groupBy === "function") {
  element("copy").addEventListener("click", () => render(true));
  element("restore").addEventListener("click", () => render(false));
  render(false);
} else {
  element("copy").disabled = true;
  element("state").textContent = say(
    "This browser lacks a grouping method. Open the workshop in a current browser.",
    "Bu tarayıcı gruplama yöntemlerinden birini desteklemiyor. Atölyeyi güncel bir tarayıcıda açın."
  );
}
