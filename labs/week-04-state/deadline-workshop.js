import { canRegisterAt, deadline, deadlineCases } from "./deadline-model.js";

const turkish = new URLSearchParams(location.search).get("lang") === "tr";
const say = (en, tr) => turkish ? tr : en;
const element = id => document.getElementById(id);
const rule = element("rule");

document.documentElement.lang = turkish ? "tr" : "en";
document.title = say("Deadline testing workshop | Campus Hub", "Son kayıt sınırı atölyesi | Campus Hub");
const labels = {
  course: say("Campus Hub · Week 4", "Campus Hub · 4. hafta"),
  heading: say("Deadline testing workshop", "Son kayıt sınırı atölyesi"),
  intro: say("Registration closes at the published deadline.", "Kayıtlar ilan edilen bitiş anında kapanır."),
  "test-title": say("Three boundary cases", "Üç sınır durumu"),
  "deadline-label": say("Deadline (UTC)", "Bitiş anı (UTC)"),
  "rule-label": say("Comparison rule", "Karşılaştırma kuralı"),
  reference: say("Closes at deadline (<)", "Bitiş anında kapanır (<)"),
  fault: say("Faulty rule (<=)", "Hatalı kural (<=)"),
  "case-heading": say("Case", "Durum"),
  "expected-heading": say("Expected", "Beklenen"),
  "observed-heading": say("Observed", "Gözlenen"),
  "result-heading": say("Result", "Sonuç"),
};
for (const [id, label] of Object.entries(labels)) element(id).textContent = label;
element("deadline").textContent = new Date(deadline).toISOString();
const cases = {
  before: say("1 ms before", "1 ms önce"),
  exact: say("At deadline", "Bitiş anı"),
  after: say("1 ms after", "1 ms sonra"),
};
const state = allowed => allowed ? say("Open", "Açık") : say("Closed", "Kapalı");

function render() {
  let passCount = 0;
  const rows = deadlineCases.map(({ name, offset, expected }) => {
    const now = deadline + offset;
    const observed = rule.value === "fault" ? now <= deadline : canRegisterAt(now, deadline);
    const passed = observed === expected;
    if (passed) passCount += 1;

    const row = document.createElement("tr");
    const heading = document.createElement("th");
    heading.scope = "row";
    heading.textContent = cases[name];
    row.append(heading);
    row.dataset.result = passed ? "pass" : "fail";
    for (const text of [state(expected), state(observed), passed ? say("Pass", "Geçti") : say("Fail", "Kaldı")]) {
      row.insertCell().textContent = text;
    }
    return row;
  });
  element("cases").replaceChildren(...rows);
  element("summary").textContent = say(
    `${passCount} of ${deadlineCases.length} cases passed.`,
    `${deadlineCases.length} durumdan ${passCount} tanesi geçti.`,
  );
}

rule.addEventListener("change", render);
render();
