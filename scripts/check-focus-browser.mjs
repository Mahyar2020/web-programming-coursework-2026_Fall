// Start Chrome with a temporary profile and localhost remote debugging on port 9344.
// Set CAPTURE_FOCUS=1 to refresh the actual browser figures used in the book.
import assert from "node:assert/strict";
import { once } from "node:events";
import { writeFile } from "node:fs/promises";
import { fileURLToPath } from "node:url";
import { createStaticServer } from "./serve-static.mjs";

const debug = "http://127.0.0.1:9344";
const opened = await fetch(`${debug}/json/new?about:blank`, { method: "PUT" });
assert.ok(opened.ok);
const { id: tabId, webSocketDebuggerUrl } = await opened.json();
const server = createStaticServer(fileURLToPath(new URL("../labs/week-05-focus/", import.meta.url)));
const socket = new WebSocket(webSocketDebuggerUrl);
const replies = new Map();
let sequence = 0;

socket.addEventListener("message", ({ data }) => {
  const { id, result, error } = JSON.parse(data);
  const reply = replies.get(id);
  if (!reply) return;
  replies.delete(id);
  if (error) reply.reject(new Error(error.message));
  else reply.resolve(result);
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

async function waitFor(expression) {
  for (let i = 0; i < 50; i += 1) {
    if (await evaluate(expression)) return;
    await new Promise(resolve => setTimeout(resolve, 100));
  }
  assert.fail(expression);
}

const keys = { Tab: 9, Enter: 13, " ": 32 };

async function press(key, modifiers = 0) {
  const code = key === " " ? "Space" : key;
  const event = { key, code, modifiers, windowsVirtualKeyCode: keys[key] };
  const text = key === "Enter" ? "\r" : key === " " ? " " : "";
  await command("Input.dispatchKeyEvent", { type: "keyDown", ...event, text });
  await command("Input.dispatchKeyEvent", { type: "keyUp", ...event });
}

const active = () => evaluate("document.activeElement.dataset.eventId || document.activeElement.id || document.activeElement.localName");
const count = () => evaluate('document.querySelectorAll("#events button").length');

async function capture(state, lang) {
  if (process.env.CAPTURE_FOCUS !== "1") return;
  const clip = await evaluate(`(() => {
    const { x, width, height } = document.querySelector("main").getBoundingClientRect();
    return { x, y: 0, width, height: Math.ceil(height), scale: 1 };
  })()`);
  const { data } = await command("Page.captureScreenshot", { format: "png", clip });
  await writeFile(new URL(`../assets/images/week-05-focus-${state}-${lang}.png`, import.meta.url), Buffer.from(data, "base64"));
}

try {
  await new Promise((resolve, reject) => {
    socket.addEventListener("open", resolve, { once: true });
    socket.addEventListener("error", reject, { once: true });
  });
  server.listen(0, "127.0.0.1");
  await once(server, "listening");
  const origin = `http://127.0.0.1:${server.address().port}`;
  await command("Page.bringToFront");
  for (const [lang, path] of [["en", "/"], ["tr", "/tr.html"]]) {
    await command("Emulation.setDeviceMetricsOverride", { width: 1120, height: 680, mobile: false, deviceScaleFactor: 1.5 });
    await command("Page.navigate", { url: origin + path });
    await waitFor(`document.documentElement.lang === "${lang}" && document.querySelectorAll("#events button").length === 3`);
    await press("Tab");
    assert.equal(await active(), "a");
    await press("Tab");
    assert.equal(await active(), "preserve");
    await press("Tab");
    assert.equal(await active(), "unsaved");
    await press("Tab");
    assert.equal(await active(), "robotics");
    await evaluate("window.beforeReplacement = document.activeElement");
    await press("Enter");
    assert.equal(await active(), "robotics");
    assert.equal(await evaluate("window.beforeReplacement.isConnected"), false);
    assert.equal(await evaluate("window.beforeReplacement === document.activeElement"), false);
    assert.equal(await evaluate('document.activeElement.getAttribute("aria-pressed")'), "true");
    assert.equal(await evaluate('document.activeElement.matches(":focus-visible")'), true);
    await capture("restored", lang);

    await press("Tab", 8);
    assert.equal(await active(), "unsaved");
    await press("Tab", 8);
    assert.equal(await active(), "preserve");
    await press(" ");
    await press("Tab");
    await press("Tab");
    await press("Enter");
    assert.equal(await active(), "body");
    assert.match(await evaluate('document.querySelector("#after").textContent'), /<body>/);

    // Reestablish the start of the tab sequence after the intentional focus loss.
    await evaluate('document.querySelector("header a").focus()');
    await press("Tab");
    assert.equal(await active(), "preserve");
    await press(" ");
    await press("Tab");
    await press(" ");
    assert.equal(await active(), "unsaved");
    assert.equal(await count(), 3);
    await press("Tab");
    assert.equal(await active(), "robotics");
    await press("Enter");
    assert.equal(await active(), "unsaved");
    assert.equal(await count(), 2);
    await capture("filtered", lang);

    for (const id of ["web", "music"]) {
      await press("Tab");
      assert.equal(await active(), id);
      await press("Enter");
      assert.equal(await active(), "unsaved");
    }
    assert.equal(await count(), 0);
    assert.equal(await evaluate('document.querySelector("#empty").hidden'), false);
    await press(" ");
    assert.equal(await count(), 3);
    assert.equal(await active(), "unsaved");
    await command("Emulation.setDeviceMetricsOverride", { width: 320, height: 760, mobile: false, deviceScaleFactor: 1 });
    assert.equal(await evaluate("document.documentElement.scrollWidth === document.documentElement.clientWidth"), true);
    console.log(`${lang} browser passed: tab order, same-event restoration, deliberate loss, filter fallback, empty results, and narrow layout.`);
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
