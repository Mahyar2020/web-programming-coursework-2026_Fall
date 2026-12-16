const key = "campus-hub:two-tab-lab:v1";
const tr = document.documentElement.lang === "tr";
const label = new URLSearchParams(location.search).get("tab") === "B" ? "B" : "A";
const byId = (id) => document.getElementById(id);
const status = byId("status");
let snapshot;
let notifications = 0;

byId("tab-title").textContent = tr ? `Sekme ${label}` : `Tab ${label}`;
byId("language-link").search = `tab=${label}`;

function readSaved() {
  const raw = localStorage.getItem(key);
  if (raw === null) return [];
  const ids = JSON.parse(raw);
  if (!Array.isArray(ids) || ids.some((id) => id !== "robotics" && id !== "web")) {
    throw new Error("Unexpected event list");
  }
  return ids;
}

function showSaved(ids) {
  byId("current").textContent = JSON.stringify(ids);
}

function attempt(operation) {
  try {
    operation();
  } catch {
    status.textContent = tr
      ? "Depolama alanına erişilemedi veya listedeki veri geçersiz."
      : "Storage is unavailable or the event list contains invalid data.";
  }
}

function save(id, base, action) {
  const next = [...new Set([...base, id])];
  localStorage.setItem(key, JSON.stringify(next));
  showSaved(next);
  byId("local-action").textContent = action;
  status.textContent = tr ? "Bu sekme kaydı yazdı." : "This tab wrote the list.";
}

byId("capture").addEventListener("click", () => attempt(() => {
  snapshot = readSaved();
  byId("snapshot").textContent = JSON.stringify(snapshot);
  byId("from-snapshot").disabled = false;
  byId("local-action").textContent = tr ? "Liste kopyalandı." : "Captured the list.";
  status.textContent = "";
}));
byId("robotics").addEventListener("click", () => attempt(() => {
  save("robotics", readSaved(), tr ? "Robotics kaydedildi." : "Saved Robotics.");
}));
byId("from-snapshot").addEventListener("click", () => attempt(() => {
  save("web", snapshot, tr ? "Web, kopyadan kaydedildi." : "Saved Web from the snapshot.");
}));
byId("from-current").addEventListener("click", () => attempt(() => {
  save("web", readSaved(), tr ? "Web, güncel listeden kaydedildi." : "Saved Web from a fresh read.");
}));
byId("remove").addEventListener("click", () => attempt(() => {
  localStorage.removeItem(key);
  showSaved([]);
  byId("local-action").textContent = tr ? "Atölye anahtarı silindi." : "Removed the workshop key.";
  status.textContent = "";
}));

window.addEventListener("storage", (event) => attempt(() => {
  if (event.storageArea !== localStorage || (event.key !== key && event.key !== null)) return;
  byId("event-count").textContent = String(++notifications);
  byId("key").textContent = event.key ?? "null";
  byId("old").textContent = event.oldValue ?? "null";
  byId("new").textContent = event.newValue ?? "null";
  showSaved(readSaved());
  status.textContent = tr ? "Bu sekme depolamayı yeniden okudu." : "This tab reread storage.";
}));

byId("workshop").hidden = false;
attempt(() => showSaved(readSaved()));
