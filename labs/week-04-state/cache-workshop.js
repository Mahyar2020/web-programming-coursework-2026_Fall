import { createSeatReader } from "./cache-model.js";

const turkish = new URLSearchParams(location.search).get("lang") === "tr";
const say = (en, tr) => turkish ? tr : en;
const element = id => document.getElementById(id);

if (turkish) {
  document.documentElement.lang = "tr";
  document.title = "Boş yer önbelleği atölyesi | Campus Hub";
  const labels = {
    course: "Campus Hub · 4. hafta",
    heading: "Boş yer önbelleği atölyesi",
    intro: "Robotik Gecesi sekiz kişilik. Kayıtlar değiştikçe etkinlik kartının kullandığı değeri izleyin.",
    read: "Yeniden oku",
    mutate: "Aynı nesneye kayıt ekle",
    replace: "Yeni nesneyle kayıt ekle",
    invalidate: "Girdiyi sil ve yeniden oku",
    reset: "Başa dön",
    "record-title": "Güncel kayıt",
    "version-label": "Bellekteki nesne",
    "registered-label": "Kayıtlı kişi",
    "cache-title": "Boş yer okuyucu",
    "cached-label": "Önbellekli okuma sonucu",
    "computed-label": "Okuyucunun hesaplama sayısı",
    "check-title": "Bağımsız kontrol",
    "fresh-label": "Güncel alanlardan hesaplanan",
    "result-label": "Sonuç",
  };
  for (const [id, label] of Object.entries(labels)) element(id).textContent = label;
}

let reader, event, version;

function render() {
  const cached = reader.read(event);
  const fresh = event.capacity - event.registered;
  element("version").textContent = `${say("Object", "Nesne")} ${version}`;
  element("registered").textContent = `${event.registered} / ${event.capacity}`;
  element("cached").textContent = cached;
  element("computed").textContent = reader.computations;
  element("fresh").textContent = fresh;
  element("result").textContent = cached === fresh
    ? say("Values agree", "Değerler eşit")
    : say("Stale cache entry", "Önbellekte eski değer");
  element("mutate").disabled = element("replace").disabled = fresh === 0;
}

function reset() {
  reader = createSeatReader();
  event = { id: "robotics", capacity: 8, registered: 5 };
  version = 1;
  render();
}

element("read").addEventListener("click", render);
element("mutate").addEventListener("click", () => {
  event.registered += 1;
  render();
});
element("replace").addEventListener("click", () => {
  event = { ...event, registered: event.registered + 1 };
  version += 1;
  render();
});
element("invalidate").addEventListener("click", () => {
  reader.invalidate(event);
  render();
});
element("reset").addEventListener("click", reset);
reset();
