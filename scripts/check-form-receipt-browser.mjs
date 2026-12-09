// Start npm run serve:form-receipt and a fresh local Chrome debug profile on
// port 9340. Set CAPTURE_FORM_RECEIPT=1 to refresh the textbook captures.
import assert from "node:assert/strict";
import { writeFile } from "node:fs/promises";

const debug = "http://127.0.0.1:9340";
const origin = "http://127.0.0.1:8082";
const opened = await fetch(`${debug}/json/new?about:blank`, { method: "PUT" });
assert.ok(opened.ok);
const tab = await opened.json();
const socket = new WebSocket(tab.webSocketDebuggerUrl);
const pending = new Map();
const documents = [];
let sequence = 0;
socket.addEventListener("message", ({ data }) => {
  const { id, method, params, error, result } = JSON.parse(data);
  if (method === "Network.responseReceived" && params.type === "Document" &&
      params.response.url.startsWith(origin + "/")) {
    documents.push(params.response.status);
  }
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

async function evaluate(expression) {
  const result = await command("Runtime.evaluate", { expression, returnByValue: true });
  return result.exceptionDetails ? undefined : result.result.value;
}

async function waitFor(expression) {
  for (let i = 0; i < 60; i += 1) {
    if (await evaluate(expression)) return;
    await new Promise((resolve) => setTimeout(resolve, 100));
  }
  assert.fail(expression);
}

async function enter() {
  const main = { windowsVirtualKeyCode: 13, key: "Enter", code: "Enter" };
  await command("Input.dispatchKeyEvent", { type: "keyDown", ...main, text: "\r" });
  await command("Input.dispatchKeyEvent", { type: "keyUp", ...main });
}

async function activate(id) {
  await evaluate(`document.getElementById("${id}").focus()`);
  await enter();
}

async function capture(name) {
  if (process.env.CAPTURE_FORM_RECEIPT !== "1") return;
  const height = name.includes("correction") ? 750 : 668;
  await command("Emulation.setDeviceMetricsOverride", {
    width: 1140, height, deviceScaleFactor: 1, mobile: false,
  });
  await evaluate("window.scrollTo(0, 0)");
  const screenshot = await command("Page.captureScreenshot", { format: "png", fromSurface: true });
  await writeFile(new URL(`../assets/images/${name}.png`, import.meta.url), Buffer.from(screenshot.data, "base64"));
}

try {
  await command("Network.enable");
  await command("Emulation.setDeviceMetricsOverride", {
    width: 1140, height: 668, deviceScaleFactor: 1, mobile: false,
  });
  for (const language of ["en", "tr"]) {
    await command("Page.navigate", { url: `${origin}/${language}` });
    await waitFor(`document.documentElement.lang === "${language}" && !!document.getElementById("preview")`);
    assert.equal(await evaluate("document.scripts.length"), 0);
    await evaluate('document.querySelector(\'label[for="party"]\').click()');
    assert.equal(await evaluate("document.activeElement.id"), "party");
    const { root } = await command("DOM.getDocument");
    const { nodeId } = await command("DOM.querySelector", { nodeId: root.nodeId, selector: "#party" });
    const { nodes } = await command("Accessibility.getPartialAXTree", { nodeId, fetchRelatives: false });
    assert.equal(nodes[0].role.value, "spinbutton");
    assert.ok(nodes[0].name.value.startsWith(language === "en" ? "Number of seats" : "Yer sayısı"));
    assert.ok(nodes[0].description.value);

    const before = documents.length;
    await evaluate('document.getElementById("party").value = "0"');
    await activate("preview");
    assert.equal(await evaluate('document.getElementById("party").validity.rangeUnderflow'), true);
    assert.equal(documents.length, before, "Native constraint must prevent navigation.");

    await evaluate('document.getElementById("party").value = "2"');
    await activate("preview");
    await waitFor('document.getElementById("receipt-status")?.dataset.method === "GET"');
    assert.equal(documents.at(-1), 200);
    const rows = await evaluate('Array.from(document.querySelectorAll("tbody tr"), tr => Array.from(tr.cells, cell => cell.textContent))');
    assert.deepEqual(rows, [
      ["party", "2"], ["event", "studio"], ["interest", "web"], ["interest", "design"], ["intent", "preview"],
    ]);
    assert.ok((await evaluate("location.search")).includes("interest=web&interest=design"));
    await capture(`week-02-form-receipt-${language}`);

    await evaluate('document.getElementById("party").value = "6"');
    assert.equal(await evaluate('document.getElementById("party").validity.valid'), true);
    await activate("check");
    await waitFor('document.getElementById("receipt-status")?.dataset.method === "POST"');
    assert.equal(documents.at(-1), 422);
    assert.equal(await evaluate("location.search"), "");
    assert.equal(await evaluate('document.getElementById("party").value'), "6");
    assert.equal(await evaluate('document.getElementById("party").getAttribute("aria-invalid")'), "true");
    assert.equal(await evaluate('document.querySelector(\'input[value="design"]\').checked'), true);
    assert.ok(await evaluate('document.querySelector("#party-error").textContent'));
    await capture(`week-02-form-correction-${language}`);

    await evaluate('document.querySelector(\'.problem a\').focus()');
    await enter();
    await waitFor('location.hash === "#party" && document.activeElement.id === "party"');
    await evaluate('document.getElementById("party").value = "4"');
    await activate("check");
    await waitFor('document.getElementById("receipt-status")?.dataset.status === "200"');
    assert.equal(documents.at(-1), 200);
    assert.equal(await evaluate('document.getElementById("party").hasAttribute("aria-invalid")'), false);
    console.log(`${language}: accessible name, native constraint, GET pairs, server correction, keyboard return and valid POST verified.`);
  }
} finally {
  socket.close();
  const closed = await fetch(`${debug}/json/close/${tab.id}`);
  await closed.text();
}
