// Run a temporary Chrome profile with localhost remote debugging on port 9342.
// Set CAPTURE_SEAT_CHECK=1 when refreshing the book's figures.
import assert from "node:assert/strict";
import { once } from "node:events";
import { writeFile } from "node:fs/promises";
import { fileURLToPath } from "node:url";
import { createStaticServer } from "./serve-static.mjs";

const debug = "http://127.0.0.1:9342";
const opened = await fetch(`${debug}/json/new?about:blank`, { method: "PUT" });
assert.ok(opened.ok);
const { id: tabId, webSocketDebuggerUrl } = await opened.json();
const socket = new WebSocket(webSocketDebuggerUrl);
const server = createStaticServer(fileURLToPath(new URL("../labs/week-04-seat-check/", import.meta.url)));
const replies = new Map();
let sequence = 0;
socket.addEventListener("message", ({ data }) => {
  const { id, result, error } = JSON.parse(data);
  if (!replies.has(id)) return;
  const { resolve, reject } = replies.get(id);
  replies.delete(id);
  if (error) reject(new Error(error.message));
  else resolve(result);
});

function command(method, params = {}) {
  const id = ++sequence;
  const reply = new Promise((resolve, reject) => replies.set(id, { resolve, reject }));
  socket.send(JSON.stringify({ id, method, params }));
  return reply;
}

async function evaluate(expression) {
  const { result, exceptionDetails } = await command("Runtime.evaluate", { expression, returnByValue: true });
  assert.ok(!exceptionDetails, exceptionDetails?.exception?.description);
  return result.value;
}

const resize = (width) => command("Emulation.setDeviceMetricsOverride", {
  width, height: 760, mobile: false, deviceScaleFactor: 1,
});

try {
  await new Promise((resolve, reject) => {
    socket.addEventListener("open", resolve, { once: true });
    socket.addEventListener("error", reject, { once: true });
  });
  server.listen(0, "127.0.0.1");
  await once(server, "listening");
  const origin = `http://127.0.0.1:${server.address().port}`;
  for (const [lang, path] of [["en", "/"], ["tr", "/tr.html"]]) {
    await resize(1040);
    const response = await command("Page.navigate", { url: origin + path });
    assert.ok(!response.errorText, response.errorText);
    let ready = false;
    for (let cycle = 0; cycle < 60 && !ready; cycle += 1) {
      ready = await evaluate(`document.documentElement.lang === "${lang}"
        && document.querySelectorAll("tbody tr[data-kind]").length === 8`);
      if (!ready) await new Promise(resolve => setTimeout(resolve, 100));
    }
    assert.ok(ready, `${lang} lab did not render all eight rows.`);
    const rows = await evaluate(`Array.from(document.querySelectorAll("tbody tr"), row => ({
      kind: row.dataset.kind,
      cells: Array.from(row.cells, cell => cell.textContent),
    }))`);
    assert.deepEqual(rows.map(row => row.kind), [
      "invalid", "invalid", "fits", "not-enough", "invalid", "invalid", "invalid", "invalid",
    ]);
    assert.deepEqual(rows.map(row => row.cells[1]), ["0", "0", "3", "4", "1", "NaN", "9007199254740992", "9"]);
    assert.equal(rows[2].cells[0], '" 003 "');
    assert.match(rows[2].cells[2], lang === "en" ? /0 left/ : /0 boş yer/);
    assert.match(rows[3].cells[2], lang === "en" ? /short by 1/ : /1 yer daha/);
    assert.match(rows[6].cells[2], lang === "en" ? /safe integer/ : /tam sayı/);
    if (process.env.CAPTURE_SEAT_CHECK === "1") {
      const clip = await evaluate(`(() => {
        const rect = document.querySelector("main").getBoundingClientRect();
        return { x: rect.x, y: 0, width: rect.width, height: rect.height, scale: 1 };
      })()`);
      const { data } = await command("Page.captureScreenshot", { format: "png", captureBeyondViewport: true, clip });
      await writeFile(new URL(`../assets/images/week-04-seat-check-${lang}.png`, import.meta.url), Buffer.from(data, "base64"));
    }
    await resize(320);
    assert.equal(await evaluate("document.documentElement.scrollWidth === document.documentElement.clientWidth"), true);
    assert.equal(await evaluate('document.querySelector(".samples").scrollWidth > document.querySelector(".samples").clientWidth'), true);
    assert.equal(await evaluate('document.querySelector(".samples").tabIndex'), 0);
    console.log(`${lang} browser passed: eight expected decisions and 320-pixel contained table.`);
  }
} finally {
  socket.close();
  if (server.listening) {
    const closed = once(server, "close");
    server.close();
    await closed;
  }
  await fetch(`${debug}/json/close/${tabId}`);
}
