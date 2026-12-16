import { completionRows, reconcileRoster, registrationRows } from "./roster-model.js";

const turkish = new URLSearchParams(location.search).get("lang") === "tr";
const say = (en, tr) => turkish ? tr : en;
const element = id => document.getElementById(id);
const registered = new Set(registrationRows);
const completed = new Set(completionRows);

document.documentElement.lang = turkish ? "tr" : "en";
document.title = say("Training roster workshop | Campus Hub", "Eğitim listesi atölyesi | Campus Hub");
const labels = {
  course: say("Campus Hub · Week 4", "Campus Hub · 4. hafta"),
  heading: say("Training roster workshop", "Eğitim listesi atölyesi"),
  intro: say("Compare workshop registrations with completed training.",
    "Atölye kayıtlarını eğitimi tamamlayanların listesiyle karşılaştırın."),
  "source-title": say("Input lists", "Girdi listeleri"),
  "rows-label": say("Registration rows", "Kayıt satırları"),
  "registered-label": say("Unique registrations", "Benzersiz kayıtlar"),
  "completed-label": say("Completed training", "Eğitimi tamamlayanlar"),
  "results-title": say("Set results", "Küme sonuçları"),
  "eligible-label": say("In both sets", "Her iki kümede"),
  "pending-label": say("Registered and awaiting training", "Kayıtlı, eğitimi bekliyor"),
  "unregistered-label": say("Trained without a registration", "Eğitimi tamamlamış, kaydı yok"),
  "display-title": say("Attendance order", "Katılım sırası"),
  "ordered-label": say("Eligible in registration order", "Katılabilecekler kayıt sırasıyla"),
  complete: say("Record training for S-02", "S-02 için eğitimi kaydet"),
};
for (const [id, label] of Object.entries(labels)) element(id).textContent = label;

function showList(target, values) {
  const items = [...values];
  element(target).textContent = items.length ? items.join(", ") : say("None", "Yok");
}

function render() {
  const result = reconcileRoster(registered, completed);
  showList("rows", registrationRows);
  showList("registered", registered);
  showList("completed", completed);
  showList("eligible", result.eligible);
  showList("pending", result.pending);
  showList("unregistered", result.unregistered);
  showList("ordered", result.eligibleInRegistrationOrder);
}

const complete = element("complete");
complete.addEventListener("click", () => {
  completed.add("S-02");
  render();
  complete.disabled = true;
  element("status").textContent = say("S-02 is now eligible to attend.", "S-02 artık atölyeye katılabilir.");
});
render();
