import { handlersWithId, handlersWithLet, handlersWithVar } from "./handler-model.js";

const turkish = new URLSearchParams(location.search).get("lang") === "tr";
const say = (en, tr) => turkish ? tr : en;
const element = id => document.getElementById(id);
const events = [
  { id: "robotics", title: say("Robotics Night", "Robotik Gecesi") },
  { id: "web", title: say("Web Clinic", "Web Atölyesi") },
  { id: "music", title: say("Campus Orchestra", "Kampüs Orkestrası") },
];
const panels = {
  var: handlersWithVar(events),
  let: handlersWithLet(events),
  id: handlersWithId(events),
};

document.documentElement.lang = turkish ? "tr" : "en";
document.title = say("Callback binding workshop | Campus Hub", "Geri çağırım bağlaması atölyesi | Campus Hub");
const labels = {
  course: say("Campus Hub · Week 4", "Campus Hub · 4. hafta"),
  heading: say("Callback binding workshop", "Geri çağırım bağlaması atölyesi"),
  intro: say("The first callback was created for Robotics Night in all three panels.",
    "Üç panelde de ilk geri çağırım Robotik Gecesi için oluşturuldu."),
  run: say("Run the first callback in each panel", "Her panelde ilk geri çağırımı çalıştır"),
  reverse: say("Reverse the event array", "Etkinlik dizisini ters çevir"),
  "order-label": say("Current array order", "Dizinin güncel sırası"),
  "var-title": say("Shared var index", "Ortak var dizini"),
  "let-title": say("Per-iteration let index", "Her yinelemeye ayrı let dizini"),
  "id-title": say("Captured event ID", "Saklanan etkinlik kimliği"),
};
for (const [id, label] of Object.entries(labels)) element(id).textContent = label;
for (const panel of Object.keys(panels)) {
  element(`${panel}-key-label`).textContent = say("Value read by callback", "Geri çağırımın okuduğu değer");
  element(`${panel}-event-label`).textContent = say("Selected event", "Seçilen etkinlik");
}

function showOrder() {
  element("order").textContent = events.map(event => event.title).join(" · ");
}

function runCallbacks() {
  for (const [panel, callbacks] of Object.entries(panels)) {
    const { key, event } = callbacks[0]();
    element(`${panel}-key`).textContent = key;
    element(`${panel}-event`).textContent = event?.title ?? say("No event", "Etkinlik yok");
  }
}

element("run").addEventListener("click", runCallbacks);
element("reverse").addEventListener("click", () => {
  events.reverse();
  showOrder();
  runCallbacks();
});
showOrder();
runCallbacks();
