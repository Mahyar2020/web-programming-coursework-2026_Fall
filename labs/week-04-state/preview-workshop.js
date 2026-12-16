import { attemptPreview } from "./preview-model.js";

const turkish = new URLSearchParams(location.search).get("lang") === "tr";
const say = (en, tr) => turkish ? tr : en;
const element = id => document.getElementById(id);
const scenario = element("scenario");
const button = element("preview");

document.documentElement.lang = turkish ? "tr" : "en";
document.title = say("Preview error workshop | Campus Hub", "Önizleme hatası atölyesi | Campus Hub");
const labels = {
  course: say("Campus Hub · Week 4", "Campus Hub · 4. hafta"),
  heading: say("Preview error workshop", "Önizleme hatası atölyesi"),
  intro: say("Trace a preview failure through its cause, result, and cleanup.",
    "Önizleme hatasının nedenini, sonucunu ve işlem sonundaki temizliği izleyin."),
  "input-title": say("Run a scenario", "Bir durum çalıştırın"),
  "scenario-label": say("Event capacity", "Etkinlik kapasitesi"),
  "valid-option": say("Valid capacity (4)", "Geçerli kapasite (4)"),
  "invalid-option": say("Invalid capacity (0)", "Geçersiz kapasite (0)"),
  preview: say("Build preview", "Önizleme oluştur"),
  "result-title": say("Student-facing result", "Öğrenciye gösterilen sonuç"),
  "diagnostic-title": say("Lab diagnostics", "Laboratuvar tanısı"),
  "context-label": say("Context error", "Bağlam hatası"),
  "cause-label": say("Original cause", "Asıl neden"),
  "cleanup-label": say("Busy flag", "Meşgul durumu"),
};
for (const [id, label] of Object.entries(labels)) element(id).textContent = label;

function render() {
  const event = {
    title: say("Robotics night", "Robotik gecesi"),
    capacity: scenario.value === "valid" ? 4 : 0,
    registered: 1,
  };
  const phases = [];
  const result = attemptPreview(event, busy => {
    button.disabled = busy;
    phases.push(busy);
  });

  element("outcome").textContent = result.ok
    ? say(`${result.preview.title} has ${result.preview.remaining} seats available.`,
      `${result.preview.title} etkinliğinde ${result.preview.remaining} boş yer var.`)
    : say("Preview unavailable. Ask the organizer to review the event capacity.",
      "Önizleme kullanılamıyor. Düzenleyiciden etkinlik kapasitesini denetlemesini isteyin.");
  element("context").textContent = result.ok ? "—" : result.error.name;
  element("cause").textContent = result.ok ? "—" : `${result.error.cause.name} · capacity`;
  element("cleanup").textContent = phases.join(" → ");
}

button.addEventListener("click", render);
render();
