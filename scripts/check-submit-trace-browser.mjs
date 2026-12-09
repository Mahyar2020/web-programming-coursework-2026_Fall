// Use a temporary Chrome profile with localhost remote debugging on port 9343.
// Set CAPTURE_SUBMIT_TRACE=1 to refresh the textbook figures.
import assert from "node:assert/strict";
import { once } from "node:events";
import { writeFile } from "node:fs/promises";
import { fileURLToPath } from "node:url";
import { createStaticServer } from "./serve-static.mjs";

const debug = "http://127.0.0.1:9343";
const opened = await fetch(`${debug}/json/new?about:blank`, { method: "PUT" });
assert.ok(opened.ok);
const { id: tabId, webSocketDebuggerUrl } = await opened.json();
const socket = new WebSocket(webSocketDebuggerUrl);
const server = createStaticServer(fileURLToPath(new URL("../labs/week-05-submit-trace/", import.meta.url)));
const replies = new Map();
const documents = [];
let sequence = 0;
socket.addEventListener("message", ({ data }) => {
  const { id, method, params, result, error } = JSON.parse(data);
  if (method === "Network.responseReceived" && params.type === "Document") {
    documents.push([params.response.url, params.response.status]);
  }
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

async function waitFor(expression) {
  for (let i = 0; i < 50; i += 1) {
    if (await evaluate(expression)) return;
    await new Promise(resolve => setTimeout(resolve, 100));
  }
  assert.fail(expression);
}

const resize = (width) => command("Emulation.setDeviceMetricsOverride", {
  width, height: 750, mobile: false, deviceScaleFactor: 1,
});
const stages = () => evaluate('Array.from(document.querySelectorAll("#trace li"), li => li.dataset.stage)');
const line = (stage) => evaluate(`document.querySelector('[data-stage="${stage}"]')?.textContent`);
const click = (id) => evaluate(`document.getElementById("${id}").click()`);
const party = (value) => evaluate(`document.querySelector("#party").value = ${JSON.stringify(value)}`);

async function capture(state, lang) {
  if (process.env.CAPTURE_SUBMIT_TRACE !== "1") return;
  // Focus has already been checked. Let transient browser validation UI
  // clear so the figure records the page trace rather than a fading overlay.
  await evaluate("document.activeElement?.blur()");
  await new Promise(resolve => setTimeout(resolve, 350));
  const clip = await evaluate(`(() => {
    const rect = document.querySelector("main").getBoundingClientRect();
    return { x: rect.x, y: 0, width: rect.width, height: rect.height, scale: 1 };
  })()`);
  const { data } = await command("Page.captureScreenshot", { format: "png", captureBeyondViewport: true, clip });
  await writeFile(new URL(`../assets/images/week-05-submit-${state}-${lang}.png`, import.meta.url), Buffer.from(data, "base64"));
}

try {
  await new Promise((resolve, reject) => {
    socket.addEventListener("open", resolve, { once: true });
    socket.addEventListener("error", reject, { once: true });
  });
  server.listen(0, "127.0.0.1");
  await once(server, "listening");
  const origin = `http://127.0.0.1:${server.address().port}`;
  await command("Network.enable");
  for (const [lang, path, receipt] of [["en", "/", "/receipt.html"], ["tr", "/tr.html", "/receipt-tr.html"]]) {
    await resize(1040);
    await command("Page.navigate", { url: origin + path });
    await waitFor(`document.documentElement.lang === "${lang}" && document.querySelector("#script-controls")?.hidden === false`);
    const before = documents.length;
    await click("ask");
    assert.deepEqual(await stages(), ["action", "invalid", "validity"]);
    assert.match(await line("validity"), /valueMissing.*true/);
    assert.equal(await evaluate("document.activeElement.id"), "party");
    assert.equal(documents.length, before);
    await capture("blocked", lang);

    await party("2");
    await click("ask");
    assert.deepEqual(await stages(), ["action", "submit", "cancel", "data"]);
    assert.match(await line("submit"), /#check/);
    assert.match(await line("cancel"), /defaultPrevented = true/);
    assert.match(await line("data"), /party=2.*intent=check/);
    assert.equal(documents.length, before);
    await capture("handled", lang);

    await click("check");
    assert.equal(await line("action"), "click · #check");
    assert.match(await line("data"), /intent=check/);
    await click("ask-no-button");
    assert.doesNotMatch(await line("data"), /intent=/);
    assert.match(await line("data"), /party=2/);

    await evaluate('document.querySelector("#party").focus()');
    const enter = { key: "Enter", code: "Enter", windowsVirtualKeyCode: 13 };
    await command("Input.dispatchKeyEvent", { type: "keyDown", ...enter, text: "\r" });
    await command("Input.dispatchKeyEvent", { type: "keyUp", ...enter });
    assert.match(await line("submit"), /#preview/);
    assert.match(await line("data"), /intent=preview/);
    assert.equal(documents.length, before);

    await resize(320);
    assert.equal(await evaluate("document.documentElement.scrollWidth === document.documentElement.clientWidth"), true);
    await party("");
    await click("direct");
    await waitFor(`location.pathname === "${receipt}" && document.readyState === "complete"`);
    assert.equal(await evaluate("location.search"), "?party=");
    assert.deepEqual(documents.at(-1), [`${origin}${receipt}?party=`, 200]);

    // Test the real HTML fallback without running any page JavaScript.
    await command("Emulation.setScriptExecutionDisabled", { value: true });
    await command("Page.navigate", { url: origin + path });
    let inputId, checkId;
    for (let cycle = 0; cycle < 50; cycle += 1) {
      const { root } = await command("DOM.getDocument");
      const scope = { nodeId: root.nodeId };
      ({ nodeId: inputId } = await command("DOM.querySelector", { ...scope, selector: "#party" }));
      ({ nodeId: checkId } = await command("DOM.querySelector", { ...scope, selector: "#check" }));
      if (inputId && checkId) {
        const { nodeId } = await command("DOM.querySelector", { ...scope, selector: "#script-controls[hidden]" });
        assert.ok(nodeId, "The script-only controls remain hidden.");
        break;
      }
      await new Promise(resolve => setTimeout(resolve, 100));
    }
    assert.ok(inputId && checkId, "The form must load with JavaScript disabled.");
    await command("DOM.focus", { nodeId: inputId });
    await command("Input.insertText", { text: "2" });
    await command("DOM.focus", { nodeId: checkId });
    await command("Input.dispatchKeyEvent", { type: "keyDown", ...enter, text: "\r" });
    await command("Input.dispatchKeyEvent", { type: "keyUp", ...enter });
    const fallback = `${origin}${receipt}?party=2&intent=check`;
    for (let cycle = 0; cycle < 50 && documents.at(-1)?.[0] !== fallback; cycle += 1) {
      await new Promise(resolve => setTimeout(resolve, 100));
    }
    assert.deepEqual(documents.at(-1), [fallback, 200]);
    await command("Emulation.setScriptExecutionDisabled", { value: false });
    console.log(`${lang} browser passed: validation, submitters, cancellation, direct navigation, and no-script fallback.`);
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
