// Run npm run serve:http-journey and start a fresh local Chrome debug profile
// with --remote-debugging-port=9339 before running this optional browser check.
import assert from "node:assert/strict";

const debug = "http://127.0.0.1:9339";
const origin = "http://127.0.0.1:8081";
const opened = await fetch(`${debug}/json/new?about:blank`, { method: "PUT" });
assert.ok(opened.ok, "Start the local Chrome debug profile on port 9339.");
const tab = await opened.json();
const socket = new WebSocket(tab.webSocketDebuggerUrl);
const pending = new Map();
const seen = [];
let sequence = 0;

socket.addEventListener("message", ({ data }) => {
  const { id, method, params, error, result } = JSON.parse(data);
  const redirect = params?.redirectResponse;
  const observed = method === "Network.responseReceived" ? params.response : redirect;
  if (observed?.url.startsWith(origin + "/")) {
    const url = new URL(observed.url);
    seen.push({ path: url.pathname + url.search, status: observed.status });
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

async function read(expression) {
  const result = await command("Runtime.evaluate", { expression, returnByValue: true });
  return result.exceptionDetails ? undefined : result.result.value;
}

try {
  await command("Network.enable");
  for (const prefix of ["", "/tr"]) {
    seen.length = 0;
    await command("Page.navigate", { url: `${origin}${prefix}/start` });
    const finalPath = `${prefix}/lab/?topic=web#network`;
    const ready = `location.pathname + location.search + location.hash === ${JSON.stringify(finalPath)}
      && document.documentElement.lang === "${prefix ? "tr" : "en"}"
      && document.getElementById("first")?.textContent === "200 OK"
      && document.getElementById("conditional")?.textContent.startsWith("304 / 0 ")
      && document.getElementById("missing")?.textContent === "404 Not Found"`;
    let finished = false;
    for (let i = 0; i < 60 && !finished; i += 1) {
      finished = await read(ready);
      if (!finished) await new Promise((resolve) => setTimeout(resolve, 100));
    }
    assert.ok(finished, `Expected a rendered lab at ${finalPath}`);
    assert.equal(await read('document.getElementById("request").textContent'), "/api/events?topic=web");
    const expected = [
      [`${prefix}/start`, 302],
      [`${prefix}/lab/?topic=web`, 200],
      ["/api/events?topic=web", 200],
      ["/api/events?topic=web", 304],
      ["/missing-event", 404],
    ];
    for (let i = 0, cursor = 0; i < expected.length; i += 1) {
      const [path, status] = expected[i];
      const next = seen.findIndex((item, index) => index >= cursor && item.path === path && item.status === status);
      assert.ok(next >= cursor, `Missing or out-of-order network event: ${path}, ${status}`);
      cursor = next + 1;
      console.log(`GET ${path} -> ${status}`);
    }
  }
} finally {
  socket.close();
  const closed = await fetch(`${debug}/json/close/${tab.id}`);
  await closed.text();
}
