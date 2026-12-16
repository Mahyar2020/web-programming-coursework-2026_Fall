import { parseRoomCode, scanRoomNotes, traceSearchPosition } from "./room-model.js";

const turkish = new URLSearchParams(location.search).get("lang") === "tr";
const say = (en, tr) => turkish ? tr : en;
const element = id => document.getElementById(id);
document.documentElement.lang = turkish ? "tr" : "en";
document.title = say("Room code workshop | Campus Hub", "Derslik kodu atölyesi | Campus Hub");
const labels = {
  course: say("Campus Hub · Week 4", "Campus Hub · 4. hafta"),
  heading: say("Room code workshop", "Derslik kodu atölyesi"),
  "validation-title": say("Validate one code", "Bir kodu doğrulayın"),
  "code-label": say("Room code", "Derslik kodu"),
  "scan-title": say("Scan a schedule note", "Program notunu tarayın"),
  "candidates-label": say("Pattern matches", "Desen eşleşmeleri"),
  "accepted-label": say("Accepted rooms", "Kabul edilen derslikler"),
  "trace-title": say("Repeat a global search", "Genel aramayı tekrarlayın"),
};
for (const [id, label] of Object.entries(labels)) element(id).textContent = label;

const codeInput = element("room-code");
const messages = {
  shape: say("Use the format EN-203.", "EN-203 biçimini kullanın."),
  building: say("Use building EN or SC.", "EN veya SC binasını kullanın."),
  floor: say("Choose a floor from 0 to 4.", "0 ile 4 arasında bir kat seçin."),
  room: say("Choose a room from 01 to 30.", "01 ile 30 arasında bir derslik seçin."),
};
function updateRoom() {
  const result = parseRoomCode(codeInput.value);
  element("validation-output").textContent = result.ok
    ? say(
      `Building ${result.building}, floor ${result.floor}, room ${result.room}`,
      `Bina ${result.building}, kat ${result.floor}, derslik ${result.room}`,
    )
    : messages[result.reason];
}
codeInput.addEventListener("input", updateRoom);
updateRoom();

const notes = say("Meet at EN-203 or SC-105. Check EN-299.", "EN-203 veya SC-105'te buluşun. EN-299'u denetleyin.");
const candidates = scanRoomNotes(notes);
element("notes").textContent = notes;
element("candidates").textContent = candidates.map(({ code }) => code).join(", ");
element("accepted").textContent = candidates.filter(({ code }) => parseRoomCode(code).ok)
  .map(({ code }) => code).join(", ");

for (const [index, result] of traceSearchPosition().entries()) {
  const term = document.createElement("dt");
  term.textContent = say(`Call ${index + 1}`, `${index + 1}. çağrı`);
  const detail = document.createElement("dd");
  detail.textContent = `${result.matched} · lastIndex = ${result.lastIndex}`;
  element("trace").append(term, detail);
}
