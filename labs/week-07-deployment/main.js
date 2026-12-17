const status = document.getElementById("deployment-status");
const base = document.getElementById("built-base");
const path = document.getElementById("data-path");
const http = document.getElementById("data-status");
const title = document.getElementById("event-title");
const rootButton = document.getElementById("root-data");
const baseButton = document.getElementById("base-data");

base.textContent = import.meta.env.BASE_URL;
status.textContent = status.dataset.ready;
rootButton.disabled = baseButton.disabled = false;

async function loadEvent(url) {
  rootButton.disabled = baseButton.disabled = true;
  status.textContent = status.dataset.loading;
  path.textContent = url;
  http.textContent = title.textContent = "—";
  try {
    const response = await fetch(url);
    http.textContent = String(response.status);
    if (!response.ok) {
      status.textContent = status.dataset.missing;
      return;
    }
    const event = await response.json();
    if (typeof event?.title !== "string") throw new Error("Invalid event title.");
    title.textContent = event.title;
    status.textContent = status.dataset.loaded;
  } catch {
    status.textContent = status.dataset.failed;
  } finally {
    rootButton.disabled = baseButton.disabled = false;
  }
}

rootButton.addEventListener("click", () => loadEvent("/data/event.json"));
baseButton.addEventListener("click", () => loadEvent(`${import.meta.env.BASE_URL}data/event.json`));
