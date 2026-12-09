import { writeFile } from "node:fs/promises";

const endpoint = process.env.CHROME_DEBUG_URL ?? "http://127.0.0.1:9333";
const tabs = await fetch(`${endpoint}/json/list`).then((response) => response.json());
const target = tabs.find(
  (tab) => tab.url?.endsWith("/concepts.html") || tab.url?.endsWith("/concepts-tr.html"),
);

if (!target?.webSocketDebuggerUrl) {
  throw new Error("Open the Week 7 concepts page in the debug browser first.");
}

const socket = new WebSocket(target.webSocketDebuggerUrl);
await new Promise((resolve, reject) => {
  socket.addEventListener("open", resolve, { once: true });
  socket.addEventListener("error", reject, { once: true });
});

let nextId = 1;
const pending = new Map();
socket.addEventListener("message", ({ data }) => {
  const message = JSON.parse(data);
  const handlers = pending.get(message.id);
  if (!handlers) return;
  pending.delete(message.id);
  if (message.error) handlers.reject(new Error(message.error.message));
  else handlers.resolve(message.result);
});

function command(method, params = {}) {
  const id = nextId++;
  const result = new Promise((resolve, reject) => pending.set(id, { resolve, reject }));
  socket.send(JSON.stringify({ id, method, params }));
  return result;
}

await command("Page.enable");
await command("Emulation.setDeviceMetricsOverride", {
  width: 1440,
  height: 1350,
  deviceScaleFactor: 1,
  mobile: false,
});

async function capture(url, outputName) {
  await command("Page.navigate", { url });
  await new Promise((resolve) => setTimeout(resolve, 800));
  await command("Runtime.evaluate", {
    expression: "document.fonts.ready",
    awaitPromise: true,
  });
  const { data } = await command("Page.captureScreenshot", {
    format: "png",
    captureBeyondViewport: true,
    fromSurface: true,
  });
  await writeFile(
    new URL(`../assets/images/${outputName}`, import.meta.url),
    Buffer.from(data, "base64"),
  );
}

await capture("http://127.0.0.1:8000/concepts.html", "week-07-concepts-output.png");
await capture("http://127.0.0.1:8000/concepts-tr.html", "week-07-concepts-output-tr.png");
socket.close();
console.log("Captured English and Turkish Week 7 concept evidence.");
