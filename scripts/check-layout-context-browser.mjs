// Start a fresh local Chrome debug profile on port 9341.
// Set CAPTURE_LAYOUT_CONTEXT=1 to refresh the textbook evidence.
import assert from "node:assert/strict";
import { once } from "node:events";
import { writeFile } from "node:fs/promises";
import { fileURLToPath } from "node:url";
import { createStaticServer } from "./serve-static.mjs";

const debug = "http://127.0.0.1:9341";
const server = createStaticServer(fileURLToPath(new URL("../labs/week-03-layout/", import.meta.url)));
const opened = await fetch(`${debug}/json/new?about:blank`, { method: "PUT" });
assert.ok(opened.ok, "Open Chrome with remote debugging on port 9341.");
const tab = await opened.json();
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

function command(method, params = {}) {
  const id = ++sequence;
  const reply = new Promise((resolve, reject) => pending.set(id, { resolve, reject }));
  socket.send(JSON.stringify({ id, method, params }));
  return reply;
}

async function evaluate(expression) {
  const result = await command("Runtime.evaluate", { expression, returnByValue: true, awaitPromise: true });
  assert.ok(!result.exceptionDetails, result.exceptionDetails?.exception?.description);
  return result.result.value;
}

async function resize(width) {
  await command("Emulation.setDeviceMetricsOverride", {
    width, height: 760, deviceScaleFactor: 1, mobile: false,
  });
}

const measure = () => evaluate(`(() => {
  const root = document.documentElement;
  const viewport = innerWidth;
  const frames = [...document.querySelectorAll(".frame")].map(frame => {
    const css = getComputedStyle(frame);
    const inline = frame.getBoundingClientRect().width -
      [css.borderLeftWidth, css.borderRightWidth, css.paddingLeft, css.paddingRight]
        .reduce((sum, value) => sum + parseFloat(value), 0);
    const card = frame.querySelector(".event-card");
    return [Math.round(inline * 10) / 10, getComputedStyle(card).gridTemplateColumns.trim().split(/ +/).length];
  });
  const grid = document.querySelector(".probe-grid");
  const token = document.querySelector(".probe-token");
  const windowBox = document.querySelector(".probe-window");
  return {
    viewport, pageOverflow: root.scrollWidth > root.clientWidth, frames,
    shellColumns: getComputedStyle(document.querySelector(".contexts")).gridTemplateColumns.split(/ +/).length,
    track: Math.round(token.getBoundingClientRect().width),
    grid: Math.round(grid.getBoundingClientRect().width),
    tokenOverflow: token.scrollWidth > token.clientWidth,
    probeOverflow: windowBox.scrollWidth > windowBox.clientWidth,
  };
})()`);

async function capture(language, kind, selector) {
  if (process.env.CAPTURE_LAYOUT_CONTEXT !== "1") return;
  const clip = await evaluate(`(() => {
    const rect = document.querySelector(${JSON.stringify(selector)}).getBoundingClientRect();
    if (${JSON.stringify(kind)} === "narrow") {
      return { x: 0, y: rect.top + scrollY - 10, width: innerWidth, height: rect.height + 20, scale: 1 };
    }
    return { x: rect.left, y: rect.top + scrollY, width: rect.width, height: rect.height, scale: 1 };
  })()`);
  const shot = await command("Page.captureScreenshot", { format: "png", captureBeyondViewport: kind === "wide", clip });
  await writeFile(new URL(`../assets/images/week-03-layout-${kind}-${language}.png`, import.meta.url), Buffer.from(shot.data, "base64"));
}

try {
  await new Promise((resolve, reject) => {
    socket.addEventListener("open", resolve, { once: true });
    socket.addEventListener("error", reject, { once: true });
  });
  server.listen(0, "127.0.0.1");
  await once(server, "listening");
  const local = `http://127.0.0.1:${server.address().port}`;
  for (const [language, route] of [["en", "/"], ["tr", "/tr.html"]]) {
    await resize(1140);
    await command("Page.navigate", { url: local + route });
    let ready = false;
    for (let i = 0; i < 50 && !ready; i += 1) {
      ready = await evaluate(`location.pathname === '${route}' && document.readyState === 'complete'
        && document.documentElement.lang === '${language}' && !!document.querySelector(".probe")`);
      if (!ready) await new Promise(resolve => setTimeout(resolve, 100));
    }
    assert.ok(ready);
    const wide = await measure();
    assert.deepEqual(wide.frames.map(frame => frame[1]), [1, 2]);
    assert.equal(wide.shellColumns, 2);
    assert.equal(wide.pageOverflow, false);
    assert.equal(wide.probeOverflow, false);
    assert.equal(wide.tokenOverflow, false);
    await capture(language, "wide", "main");

    await evaluate('document.querySelector("#automatic").click()');
    const automatic = await measure();
    assert.ok(automatic.track > automatic.grid, JSON.stringify(automatic));
    assert.equal(automatic.probeOverflow, true);
    await evaluate('document.querySelector("#shrink").click(); document.querySelector("#shrink").focus()');
    const shrink = await measure();
    assert.ok(shrink.track < shrink.grid);
    assert.equal(shrink.tokenOverflow, true);
    // Keyboard selection within the radio group should also restore the repair.
    await command("Input.dispatchKeyEvent", { type: "keyDown", key: "ArrowRight", code: "ArrowRight", windowsVirtualKeyCode: 39 });
    await command("Input.dispatchKeyEvent", { type: "keyUp", key: "ArrowRight", code: "ArrowRight", windowsVirtualKeyCode: 39 });
    assert.equal(await evaluate('document.activeElement.id'), "wrap");
    assert.equal(await evaluate('document.querySelector("#wrap").checked'), true);

    // Inline-size queries measure the content box, not the border box.
    const actual = await evaluate(`(() => {
      const frame = document.querySelector(".frame");
      const card = frame.querySelector(".event-card");
      const rem = parseFloat(getComputedStyle(document.documentElement).fontSize);
      frame.style.boxSizing = "content-box";
      const columns = [26 * rem - 1, 26 * rem].map(width => {
        frame.style.inlineSize = width + "px";
        return getComputedStyle(card).gridTemplateColumns.split(/ +/).length;
      });
      frame.removeAttribute("style");
      return columns;
    })()`);
    assert.deepEqual(actual, [1, 2]);

    await resize(700);
    const middle = await measure();
    assert.equal(middle.shellColumns, 1);
    assert.deepEqual(middle.frames.map(frame => frame[1]), [2, 2]);
    assert.equal(middle.pageOverflow, false);

    await resize(320);
    const narrow = await measure();
    assert.equal(narrow.viewport, 320);
    assert.equal(narrow.shellColumns, 1);
    assert.deepEqual(narrow.frames.map(frame => frame[1]), [1, 1]);
    assert.equal(narrow.pageOverflow, false);
    assert.equal(narrow.probeOverflow, false);
    assert.equal(narrow.tokenOverflow, false);
    await capture(language, "narrow", ".contexts");
    console.log(language, JSON.stringify({ wide, middle, narrow, automatic, shrink }));
  }
} finally {
  socket.close();
  if (server.listening) {
    const closed = once(server, "close");
    server.close();
    await closed;
  }
  await fetch(`${debug}/json/close/${tab.id}`);
}
console.log("Chrome confirmed both query levels, the exact container boundary, independent overflow failures and radio keyboard selection.");
