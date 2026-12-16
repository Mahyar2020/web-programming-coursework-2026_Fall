import { compareReplacements, formatRoomLabels } from "./replacement-model.js";

const turkish = new URLSearchParams(location.search).get("lang") === "tr";
const element = id => document.getElementById(id);
const sign = "A.1 | A.1 | AB1";
const roomNote = "EN-203 → SC-114";

if (turkish) {
  document.documentElement.lang = "tr";
  document.title = "Metin değiştirme atölyesi | Campus Hub";
  const labels = {
    course: "Campus Hub · 4. hafta",
    heading: "Metin değiştirme atölyesi",
    intro: "Tabeladaki etiketleri düzenleyin. İlk eşleşmeyi, tüm eşleşmeleri ve yeni metnin aynen yazılmasını karşılaştırın.",
    "sign-label": "Özgün tabela",
    "inputs-heading": "Etiketi düzenleyin",
    "search-label": "Aranan metin",
    "replacement-label": "Yeni metin",
    "outputs-heading": "Üç sonuç",
    "first-label": "Metinle replace",
    "all-label": "Metinle replaceAll",
    "literal-label": "İşlevle replaceAll",
    "trace-heading": "Eşleşmelerin başlangıcı",
    "offset-note": "Konumlar özgün tabeladaki kod birimlerine göre sayılır.",
    "room-heading": "Düzenli ifade grupları",
  };
  for (const [id, label] of Object.entries(labels)) element(id).textContent = label;
}

function render() {
  const { first, all, literal, offsets } = compareReplacements(
    sign, element("search").value, element("replacement").value
  );
  element("first").textContent = first;
  element("all").textContent = all;
  element("literal").textContent = literal;
  element("offsets").textContent = offsets.length
    ? offsets.join(", ")
    : turkish ? "Eşleşme yok" : "No matches";
}

element("sign").textContent = sign;
element("room-source").textContent = roomNote;
element("room-output").textContent = formatRoomLabels(roomNote);
element("search").addEventListener("input", render);
element("replacement").addEventListener("input", render);
render();
