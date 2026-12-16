import { applyEventEdit } from "./edit-model.js";

const turkish = new URLSearchParams(location.search).get("lang") === "tr";
const say = (en, tr) => turkish ? tr : en;
const element = id => document.getElementById(id);
const original = {
  id: "0042",
  title: say("Robotics Night", "Robotik Gecesi"),
  seats: 3,
  note: say("Bring a laptop.", "Dizüstü bilgisayar getirin."),
};
const examples = {
  keep: "{}",
  clear: '{\n  "note": null,\n  "seats": 0\n}',
  empty: '{"note":""}',
  invalid: '{"note":null,"seats":"0"}',
};
const messages = {
  syntax: say("Enter valid JSON text.", "Geçerli bir JSON metni girin."),
  shape: say("The edit must be a JSON object.", "Düzenleme bir JSON nesnesi olmalıdır."),
  field: say("Only note and seats can be edited here.", "Burada yalnızca note ve seats alanları düzenlenebilir."),
  seats: say("seats must be a nonnegative safe integer.", "seats, negatif olmayan güvenli bir tam sayı olmalıdır."),
  note: say("note must be text or null.", "note, metin ya da null olmalıdır."),
};
let current = original;

if (turkish) {
  document.documentElement.lang = "tr";
  document.title = "Etkinlik düzenleme atölyesi | Campus Hub";
  const labels = {
    course: "Campus Hub · 4. hafta",
    heading: "Etkinlik düzenleme atölyesi",
    intro: "Robotik Gecesi'nin boş yer sayısını ve düzenleyici notunu değiştirin.",
    "example-label": "Örnek",
    "keep-option": "İki alanı da gönderme",
    "clear-option": "Notu kaldır ve boş yeri sıfırla",
    "empty-option": "Notu boş metin yap",
    "invalid-option": "Boş yer sayısını metin olarak gönder",
    apply: "Düzenlemeyi uygula",
    reset: "Etkinliği başa al",
    "edit-heading": "Gönderilen düzenleme",
    "payload-label": "JSON metni",
    "before-heading": "Son denemeden önce",
    "after-heading": "Güncel etkinlik",
    "before-seats-label": "Boş yer",
    "after-seats-label": "Boş yer",
    "before-note-label": "Not değeri",
    "after-note-label": "Not değeri",
  };
  for (const [id, label] of Object.entries(labels)) element(id).textContent = label;
}

function showEvent(prefix, event) {
  element(`${prefix}-seats`).textContent = event.seats;
  element(`${prefix}-note`).textContent = JSON.stringify(event.note);
}

function loadExample() {
  element("payload").value = examples[element("example").value];
}

function reset() {
  current = original;
  element("example").value = "keep";
  loadExample();
  showEvent("before", current);
  showEvent("after", current);
  element("status").textContent = say("Ready to apply an edit.", "Düzenleme uygulanmaya hazır.");
}

element("example").addEventListener("change", loadExample);
element("apply").addEventListener("click", () => {
  showEvent("before", current);
  const result = applyEventEdit(current, element("payload").value);
  if (result.ok) {
    current = result.event;
    element("status").textContent = say("Edit applied.", "Düzenleme uygulandı.");
  } else {
    element("status").textContent = messages[result.reason];
  }
  showEvent("after", current);
});
element("reset").addEventListener("click", reset);
reset();
