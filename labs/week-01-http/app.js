const tr = location.pathname.startsWith("/tr/");
const say = (en, turkish) => tr ? turkish : en;
const byId = (id) => document.getElementById(id);
const button = byId("run");

if (tr) {
  document.documentElement.lang = "tr";
  document.title = "Campus Hub | HTTP yolculuğu";
  byId("results").setAttribute("aria-label", "HTTP kanıtları");
  for (const node of document.querySelectorAll("[data-tr]")) {
    node.textContent = node.dataset.tr;
  }
}

// This fragment stays in the client; the server echoes the actual request target.
const dataUrl = "/api/events?topic=web#client-only";
byId("address").textContent = location.pathname + location.search + location.hash;

async function run() {
  button.disabled = true;
  byId("summary").textContent = say("Waiting for responses…", "Yanıtlar bekleniyor…");
  for (const id of ["first", "conditional", "missing", "request"]) byId(id).textContent = "–";
  try {
    const first = await fetch(dataUrl, { cache: "no-store" });
    const tag = first.headers.get("ETag");
    if (first.status !== 200 || !tag) throw new Error("Expected initial data and validator.");
    const data = await first.json();
    byId("first").textContent = `${first.status} OK`;
    byId("request").textContent = data.requestTarget;

    // Explicit validator and cache bypass let us see the 304 itself.
    const conditional = await fetch(dataUrl, {
      cache: "no-store",
      headers: { "If-None-Match": tag },
    });
    const bytes = (await conditional.arrayBuffer()).byteLength;
    if (conditional.status !== 304 || bytes !== 0) throw new Error("Expected a bodyless 304.");
    byId("conditional").textContent = say(`304 / ${bytes} bytes`, `304 / ${bytes} bayt`);

    const missing = await fetch("/missing-event", { cache: "no-store" });
    await missing.text();
    if (missing.status !== 404) throw new Error("Expected intentional 404.");
    byId("missing").textContent = "404 Not Found";
    byId("summary").textContent = say("Three statuses verified.", "Üç durum kodu doğrulandı.");
  } catch {
    byId("summary").textContent = say("Check the local server and Network panel.", "Yerel sunucuyu ve Network panelini kontrol edin.");
  } finally {
    button.disabled = false;
  }
}

button.addEventListener("click", run);
run();
