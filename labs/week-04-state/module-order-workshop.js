const turkish = new URLSearchParams(location.search).get("lang") === "tr";
const say = (en, tr) => turkish ? tr : en;
const element = id => document.getElementById(id);
const variants = {
  eager: async () => (await import("./module-order/eager-plan.js")).plannedSeats,
  deferred: async () => (await import("./module-order/deferred-plan.js")).buildPlan(),
  independent: async () => (await import("./module-order/independent-summary.js")).remaining,
};

if (turkish) {
  document.documentElement.lang = "tr";
  document.title = "Modül sırası atölyesi | Campus Hub";
  const labels = {
    course: "Campus Hub · 4. hafta",
    heading: "Modül sırası atölyesi",
    intro: "Sekiz kişilik ve beş kayıtlı bir etkinlik için üç modül düzenini karşılaştırın.",
    run: "Üç modül örneğini çalıştır",
    "eager-heading": "Değerlendirme sırasında oku",
    "deferred-heading": "Değerlendirme bitince oku",
    "independent-heading": "Ortak bağımlılık kullan",
  };
  for (const [id, label] of Object.entries(labels)) element(id).textContent = label;
}

for (const key of Object.keys(variants)) {
  element(`${key}-entry-label`).textContent = say("Entry module", "Giriş modülü");
  element(`${key}-result-label`).textContent = say("Result", "Sonuç");
  element(`${key}-result`).textContent = say("Ready", "Hazır");
}

element("run").addEventListener("click", async () => {
  element("run").disabled = true;
  element("status").textContent = say("Importing the examples…", "Örnekler içe aktarılıyor…");
  const entries = Object.entries(variants);
  const outcomes = await Promise.allSettled(entries.map(([, load]) => load()));
  for (const [index, [key]] of entries.entries()) {
    const outcome = outcomes[index];
    element(`${key}-result`).textContent = outcome.status === "fulfilled"
      ? `${outcome.value} ${say("seats left", "boş yer")}`
      : outcome.reason.name;
  }
  element("status").textContent = say("All three import attempts completed.", "Üç içe aktarma denemesi tamamlandı.");
  element("run").disabled = false;
});
