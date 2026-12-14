import http from "node:http";
import { fileURLToPath, pathToFileURL } from "node:url";
import path from "node:path";
import { createStaticServer } from "../../scripts/serve-static.mjs";

const directory = fileURLToPath(new URL(".", import.meta.url));
const bodyTails = new Map([
  ["ready", '[{"id":"wc-01","title":"Web Studio"}]}'],
  ["empty", "[]}"],
  ["syntax", "[}"],
  ["shape", '"not an array"}'],
]);
const scenarios = new Set([...bodyTails.keys(), "status", "media"]);

function send(response, status, body = "", headers = {}) {
  response.writeHead(status, {
    "Content-Type": "text/plain; charset=utf-8",
    "Cache-Control": "no-store",
    ...headers,
  });
  response.end(body);
}

export function createWorkshopServer({ holdLimitMs = 90000 } = {}) {
  // Reuse the course static server for local pages. This listener handles
  // only the two API routes, never proxying traffic to another network host.
  const serveFiles = createStaticServer(directory).listeners("request")[0];
  const held = new Map();
  return http.createServer((request, response) => {
    const url = new URL(request.url, "http://localhost");
    if (!["/api/events", "/api/release"].includes(url.pathname)) {
      return serveFiles(request, response);
    }

    const method = url.pathname === "/api/events" ? "GET" : "POST";
    if (request.method !== method) return send(response, 405, "Method not allowed", { Allow: method });
    const run = url.searchParams.get("run") ?? "";
    if (!/^[a-z0-9-]{1,64}$/.test(run)) return send(response, 400, "Missing or invalid run ID");

    if (url.pathname === "/api/release") {
      const waiting = held.get(run);
      if (!waiting) return send(response, 404, "No body is waiting for this run");
      held.delete(run);
      clearTimeout(waiting.timer);
      waiting.response.end(waiting.tail);
      return send(response, 204);
    }

    const scenario = url.searchParams.get("case");
    if (!scenarios.has(scenario)) return send(response, 400, "Unknown workshop scenario");
    if (scenario === "status") return send(response, 503, "Try again later", { "Retry-After": "2" });
    if (scenario === "media") {
      return send(response, 200, "<h1>This is HTML, not JSON</h1>", { "Content-Type": "text/html; charset=utf-8" });
    }
    if (held.has(run)) return send(response, 409, "This run is already waiting");

    const timer = setTimeout(() => response.destroy(), holdLimitMs);
    timer.unref();
    const pending = { response, timer, tail: bodyTails.get(scenario) };
    held.set(run, pending);
    response.once("close", () => {
      clearTimeout(timer);
      if (held.get(run) === pending) held.delete(run);
    });
    response.writeHead(200, {
      "Content-Type": "application/json; charset=utf-8",
      "Cache-Control": "no-store",
    });
    // Flush metadata and the first bytes; the selected tail will complete
    // the body only after the matching control request.
    response.write('{"events":');
  });
}

if (process.argv[1] && import.meta.url === pathToFileURL(path.resolve(process.argv[1])).href) {
  const port = Number(process.argv[2] ?? "8086");
  if (!Number.isInteger(port) || port < 1 || port > 65535) throw new RangeError("Port must be 1–65535.");
  const server = createWorkshopServer();
  server.listen(port, "127.0.0.1", () => {
    console.log("Campus Hub response workshop");
    console.log(`Open http://127.0.0.1:${port}/`);
    console.log("Press Ctrl+C to stop.");
  });
}
