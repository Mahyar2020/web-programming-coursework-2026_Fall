const isTurkish = new URLSearchParams(location.search).get("lang") === "tr";
const labels = isTurkish ? {
  heading: "İstekten yanıta",
  intro: "Express sunucusuna bir istek gönderin. Dönen durum kodunu, başlıkları ve gövdeyi inceleyin.",
  actions: "İstek gönder",
  result: "Sunucu yanıtı",
  "request-label": "İstek",
} : {};

for (const [id, text] of Object.entries(labels)) document.getElementById(id).textContent = text;

const buttons = [...document.querySelectorAll("[data-action]")];
if (isTurkish) {
  document.documentElement.lang = "tr";
  document.title = "Campus Hub | HTTP Laboratuvarı";
  const language = document.querySelector("#language");
  language.href = "/";
  language.lang = "en";
  language.textContent = "English";
  const actions = { list: "Etkinlikleri listele", create: "Etkinlik oluştur", invalid: "Boş başlık gönder" };
  for (const button of buttons) button.textContent = actions[button.dataset.action];
}

async function send(action) {
  for (const button of buttons) button.disabled = true;
  const method = action === "list" ? "GET" : "POST";
  const path = "/api/events";
  const options = { method };
  if (method === "POST") {
    options.headers = { "Content-Type": "application/json" };
    options.body = JSON.stringify({ title: action === "create" ? "Open Lab" : "  ", room: "Lab 110" });
  }

  const show = (id, text) => { document.getElementById(id).textContent = text; };
  show("request", `${method} ${path}`);
  show("status", isTurkish ? "Yanıt bekleniyor…" : "Waiting for response…");
  for (const id of ["content-type", "location", "body"]) show(id, "");
  try {
    const response = await fetch(path, options);
    const body = await response.text();
    show("status", `${response.status} ${response.statusText}`.trim());
    show("content-type", response.headers.get("content-type") ?? "—");
    show("location", response.headers.get("location") ?? "—");
    show("body", body ? JSON.stringify(JSON.parse(body), null, 2) : "");
  } catch (error) {
    show("status", isTurkish ? "İstek veya yanıt okunamadı" : "Could not complete the exchange");
    show("body", error.message);
  } finally {
    for (const button of buttons) button.disabled = false;
  }
}

for (const button of buttons) button.addEventListener("click", () => send(button.dataset.action));
send("list");
