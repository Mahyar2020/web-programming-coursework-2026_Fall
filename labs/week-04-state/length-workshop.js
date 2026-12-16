import { measureTitle } from "./length-model.js";

const turkish = new URLSearchParams(location.search).get("lang") === "tr";
const say = (en, tr) => turkish ? tr : en;
const element = id => document.getElementById(id);
const example = "A\u0301\u{1F469}\u200D\u{1F4BB}\u{1F39F}!";

if (turkish) {
  document.documentElement.lang = "tr";
  document.title = "Başlık uzunluğu atölyesi | Campus Hub";
  const labels = {
    course: "Campus Hub · 4. hafta",
    heading: "Başlık uzunluğu atölyesi",
    intro: "Aynı Campus Hub başlığını bayt, kod birimi, kod noktası ve görünen karakter cinsinden ölçün.",
    "input-heading": "Taslak başlık",
    "title-label": "Ölçülecek metin",
    "limit-label": "Önizleme sınırı",
    cafe: "Ayrışık café örneğini dene",
    reset: "Başa dön",
    "counts-heading": "Dört ölçüm",
    "bytes-label": "UTF-8 baytı",
    "units-label": "UTF-16 kod birimi",
    "points-label": "Unicode kod noktası",
    "clusters-label": "Grafem kümesi",
    "preview-heading": "İki önizleme",
    "safe-label": "Grafem sınırından kesim",
    "raw-label": "JSON olarak kod birimi kesimi",
  };
  for (const [id, label] of Object.entries(labels)) element(id).textContent = label;
}

function render() {
  const limit = Number(element("limit").value);
  const result = measureTitle(element("title-text").value, limit);
  element("limit-value").textContent = limit;
  element("bytes").textContent = result.bytes;
  element("units").textContent = result.codeUnits;
  element("points").textContent = result.codePoints;
  element("clusters").textContent = result.clusters.length;
  element("safe").textContent = result.preview || '""';
  element("raw").textContent = JSON.stringify(result.codeUnitCut);
  element("observation").textContent = result.preview === result.codeUnitCut
    ? say("Both methods stop at the same boundary here.", "Bu örnekte iki yöntem de aynı sınırda durur.")
    : say("The same numeric limit gives two different cuts.", "Aynı sayısal sınır iki farklı kesim verir.");
}

function reset() {
  element("title-text").value = example;
  element("limit").value = "3";
  render();
}

element("title-text").addEventListener("input", render);
element("limit").addEventListener("input", render);
element("cafe").addEventListener("click", () => {
  element("title-text").value = "Cafe\u0301";
  element("limit").value = "4";
  render();
});
element("reset").addEventListener("click", reset);
reset();
