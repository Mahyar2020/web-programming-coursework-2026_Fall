// Requires a local Chrome debug profile and npm run serve:clinic.
// Start Chrome with --remote-debugging-port=9338 and a fresh --user-data-dir.
// Then run: node scripts/check-clinic-browser.mjs
import assert from "node:assert/strict";

const endpoint = "http://127.0.0.1:9338";
const clinic = "http://127.0.0.1:8078/";
const tab = await fetch(`${endpoint}/json/new?${clinic}`, { method: "PUT" })
  .then((response) => {
    assert.ok(response.ok, "Start a local Chrome debug profile on port 9338.");
    return response.json();
  });
const socket = new WebSocket(tab.webSocketDebuggerUrl);
const pending = new Map();
let sequence = 0;
socket.addEventListener("message", ({ data }) => {
  const { id, error, result } = JSON.parse(data);
  if (!pending.has(id)) return;
  const { resolve, reject } = pending.get(id);
  pending.delete(id);
  if (error) reject(new Error(error.message));
  else resolve(result);
});
await new Promise((resolve, reject) => {
  socket.addEventListener("open", resolve, { once: true });
  socket.addEventListener("error", reject, { once: true });
});

function command(method, params = {}) {
  const id = ++sequence;
  const answer = new Promise((resolve, reject) => pending.set(id, { resolve, reject }));
  socket.send(JSON.stringify({ id, method, params }));
  return answer;
}

async function run(expression) {
  const result = await command("Runtime.evaluate", { expression, returnByValue: true });
  assert.ok(!result.exceptionDetails, expression);
  return result.result.value;
}

async function until(condition, message) {
  for (let attempt = 0; attempt < 50; attempt += 1) {
    if (await run(condition)) return;
    await new Promise((resolve) => setTimeout(resolve, 100));
  }
  assert.fail(message);
}

try {
  await command("Page.enable");
  await until('document.querySelector("#events")?.children.length === 2', "Ready cards");
  assert.equal(await run(`document.querySelector('label[for="minimum"]').click();
    document.activeElement.id`), "minimum");
  await run(`document.querySelector("#minimum").value = "6";
    document.querySelector("#filter").requestSubmit()`);
  await until('document.querySelector("#status")?.textContent.startsWith("0 of 3")', "Empty result");
  assert.equal(await run('document.querySelector("#events").children.length'), 0);
  await run('document.querySelector("#missing").click()');
  await until('document.querySelector("#status")?.textContent.includes("HTTP 404")', "Missing-file state");
  await run(`document.querySelector("#minimum").value = "2";
    document.querySelector("#reload").click()`);
  await until('document.querySelector("#events")?.children.length === 2', "Recovered cards");
  await command("Emulation.setDeviceMetricsOverride", {
    width: 420, height: 850, deviceScaleFactor: 1, mobile: false,
  });
  await command("Page.navigate", { url: `${clinic}?lang=tr` });
  await until(`document.documentElement.lang === "tr" &&
    document.querySelector("#events")?.children.length === 2`, "Turkish ready state");
  assert.equal(await run(`getComputedStyle(document.querySelector("#events"))
    .gridTemplateColumns.split(" ").length`), 1);
  assert.equal(await run("document.documentElement.scrollWidth <= innerWidth"), true);
  console.log("Browser clinic passed: label focus, empty result, 404, recovery, Turkish and narrow layout.");
} finally {
  socket.close();
  const closed = await fetch(`${endpoint}/json/close/${tab.id}`);
  await closed.text();
}
