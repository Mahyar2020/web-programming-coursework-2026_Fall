import http from "node:http";
import { fileURLToPath, pathToFileURL } from "node:url";
import path from "node:path";
import { createStaticServer } from "../../scripts/serve-static.mjs";

const directory = fileURLToPath(new URL(".", import.meta.url));
const bodyTails = new Map([
  ["ready", '[{"id":"wc-01","title":"Web Studio"}]}'],
  ["robotics", '[{"id":"rc-01","title":"Robotics Night"}]}'],
  ["music", '[{"id":"ms-03","title":"Music Lab"}]}'],
  ["design", '[{"id":"ds-04","title":"Design Lab"}]}'],
  ["empty", "[]}"],
  ["syntax", "[}"],
  ["shape", '"not an array"}'],
]);
const scenarios = new Set([...bodyTails.keys(), "status", "media"]);
const retryCases = new Set(["recover", "budget", "missing", "exhausted"]);
const clinicCases = new Map([
  ["known", [200, '{"events":[{"id":"wc-01","title":"Web Studio"}]}']],
  ["empty", [200, '{"events":[]}']],
  ["missing", [404, '{"error":"Event list not found"}']],
  ["shape", [200, '{"events":[{"id":"wc-01","name":"Web Studio"}]}']],
]);
const eventPages = new Map([
  [null, {
    events: [{ id: "wc-01", title: "Web Studio" }, { id: "rc-01", title: "Robotics Night" }],
    nextCursor: "m2/X+",
  }],
  ["m2/X+", {
    events: [{ id: "ms-03", title: "Music Lab" }, { id: "ds-04", title: "Design Lab" }],
    nextCursor: "p3=K",
  }],
  ["p3=K", {
    events: [{ id: "dc-05", title: "Data Clinic" }],
    nextCursor: null,
  }],
]);
const streamPrefix = Buffer.from(
  '{"id":"wc-01","title":"Web Studio"}\n{"id":"gl-02","title":"Göl Atölyesi"}\n',
);
const split = streamPrefix.indexOf(Buffer.from("ö")) + 1;

function send(response, status, body = "", headers = {}) {
  response.writeHead(status, {
    "Content-Type": "text/plain; charset=utf-8",
    "Cache-Control": "no-store",
    ...headers,
  });
  response.end(body);
}

export function createWorkshopServer({ holdLimitMs = 90000 } = {}) {
  // The same local server serves the pages and their teaching fixtures.
  const serveFiles = createStaticServer(directory).listeners("request")[0];
  const held = new Map();
  const cacheTrials = new Map();

  function serveCacheTrial(request, response, url) {
    const publish = url.pathname === "/api/cache-revision";
    const read = url.pathname === "/api/cache-events";
    const method = publish ? "POST" : "GET";
    if (request.method !== method) return send(response, 405, "Method not allowed", { Allow: method });
    const run = url.searchParams.get("run") ?? "";
    if (!/^[a-z0-9-]{1,64}$/.test(run)) return send(response, 400, "Missing or invalid run ID");

    let trial = cacheTrials.get(run);
    if (!trial) {
      if (!read) return send(response, 404, "Read the event list in a new trial first");
      // Keep the local fixture bounded even if students reload it repeatedly.
      if (cacheTrials.size === 64) cacheTrials.delete(cacheTrials.keys().next().value);
      trial = { revision: 1, gets: 0, lastStatus: null, lastTag: null };
      cacheTrials.set(run, trial);
    }
    if (publish) {
      trial.revision = 2;
      return send(response, 204);
    }
    const json = { "Content-Type": "application/json; charset=utf-8" };
    if (!read) return send(response, 200, JSON.stringify(trial), json);

    const etag = `"campus-r${trial.revision}"`;
    const cacheHeaders = { ETag: etag, "Cache-Control": "private, max-age=300" };
    const received = request.headers["if-none-match"] ?? null;
    // This local fixture compares the single tag that the browser cached for this URL.
    const status = received === etag ? 304 : 200;
    trial.gets += 1;
    trial.lastStatus = status;
    trial.lastTag = received;
    if (status === 304) return send(response, status, "", cacheHeaders);

    const room = trial.revision === 1 ? "A" : "B";
    return send(response, status, JSON.stringify({ title: "Web Studio", room }), {
      ...cacheHeaders,
      ...json,
    });
  }

  function hold(run, response, advance) {
    const timer = setTimeout(() => response.destroy(), holdLimitMs);
    timer.unref();
    const pending = { timer, advance };
    held.set(run, pending);
    response.once("close", () => {
      clearTimeout(timer);
      if (held.get(run) === pending) held.delete(run);
    });
  }

  return http.createServer((request, response) => {
    const url = new URL(request.url, "http://localhost");
    if (["/api/cache-events", "/api/cache-observation", "/api/cache-revision"].includes(url.pathname)) {
      return serveCacheTrial(request, response, url);
    }
    if (["/api/clinic-events", "/clinic-sign-in"].includes(url.pathname)) {
      if (request.method !== "GET") return send(response, 405, "Method not allowed", { Allow: "GET" });
      const html = { "Content-Type": "text/html; charset=utf-8" };
      if (url.pathname === "/clinic-sign-in") {
        return send(response, 200, "<!doctype html><h1>Campus Hub sign-in (demonstration)</h1>", html);
      }
      const selected = url.searchParams.get("case");
      if (selected === "redirect") return send(response, 302, "", { Location: "/clinic-sign-in" });
      if (selected === "fallback") {
        return send(response, 200, "<!doctype html><h1>Campus Hub navigation (demonstration)</h1>", html);
      }
      const fixture = clinicCases.get(selected);
      if (!fixture) return send(response, 400, "Unknown clinic case");
      const [status, body] = fixture;
      return send(response, status, body, { "Content-Type": "application/json; charset=utf-8" });
    }
    if (url.pathname === "/api/timing-event") {
      if (request.method !== "GET") return send(response, 405, "Method not allowed", { Allow: "GET" });
      // Simulate a slow reply without occupying either process with a busy loop.
      const timer = setTimeout(() => {
        send(response, 200, '{"title":"Web Studio","room":"B"}', {
          "Content-Type": "application/json; charset=utf-8",
        });
      }, 700);
      response.once("close", () => clearTimeout(timer));
      return;
    }
    if (url.pathname === "/api/event-pages") {
      if (request.method !== "GET") return send(response, 405, "Method not allowed", { Allow: "GET" });
      const cursor = url.searchParams.get("cursor");
      const scenario = url.searchParams.get("case");
      const page = eventPages.get(cursor);
      if (!page || !["normal", "repeat"].includes(scenario)) {
        return send(response, 400, "Unknown cursor or pagination scenario");
      }
      const nextCursor = scenario === "repeat" && cursor === "m2/X+" ? cursor : page.nextCursor;
      return send(response, 200, JSON.stringify({ events: page.events, nextCursor }), {
        "Content-Type": "application/json; charset=utf-8",
      });
    }
    if (url.pathname === "/api/retry-events") {
      if (request.method !== "GET") return send(response, 405, "Method not allowed", { Allow: "GET" });
      const scenario = url.searchParams.get("case");
      const attempt = url.searchParams.get("attempt");
      if (!retryCases.has(scenario) || !["1", "2"].includes(attempt)) {
        return send(response, 400, "Unknown retry case or attempt");
      }
      if (scenario === "missing") return send(response, 404, "Events not found");
      if (scenario === "budget") return send(response, 429, "Too many requests", { "Retry-After": "15" });
      if (scenario === "exhausted") return send(response, 503, "Still unavailable");
      if (attempt === "1") return send(response, 503, "Temporarily unavailable", { "Retry-After": "3" });
      return send(response, 200, '{"events":[{"id":"wc-01","title":"Web Studio"}]}', {
        "Content-Type": "application/json; charset=utf-8",
      });
    }
    if (!["/api/events", "/api/stream-events", "/api/release"].includes(url.pathname)) {
      return serveFiles(request, response);
    }

    const method = url.pathname === "/api/release" ? "POST" : "GET";
    if (request.method !== method) return send(response, 405, "Method not allowed", { Allow: method });
    const run = url.searchParams.get("run") ?? "";
    if (!/^[a-z0-9-]{1,64}$/.test(run)) return send(response, 400, "Missing or invalid run ID");

    if (url.pathname === "/api/release") {
      const waiting = held.get(run);
      if (!waiting) return send(response, 404, "No body is waiting for this run");
      if (waiting.advance()) {
        held.delete(run);
        clearTimeout(waiting.timer);
      }
      return send(response, 204);
    }

    const scenario = url.searchParams.get("case");
    if (url.pathname === "/api/stream-events") {
      if (!["complete", "unterminated"].includes(scenario)) {
        return send(response, 400, "Unknown stream scenario");
      }
      if (held.has(run)) return send(response, 409, "This run is already waiting");
      let releasedMiddle = false;
      const lastLine = '{"id":"ms-03","title":"Music Lab"}';
      hold(run, response, () => {
        if (!releasedMiddle) {
          releasedMiddle = true;
          response.write(streamPrefix.subarray(split));
          return false;
        }
        response.end(scenario === "complete" ? lastLine + "\n" : lastLine);
        return true;
      });
      response.writeHead(200, {
        "Content-Type": "application/x-ndjson; charset=utf-8",
        "Cache-Control": "no-store",
        // Fixture byte offsets let the controls advance only after each part is read.
        "X-Workshop-Gates": `${split},${streamPrefix.length}`,
      });
      response.write(streamPrefix.subarray(0, split));
      return;
    }
    if (!scenarios.has(scenario)) return send(response, 400, "Unknown workshop scenario");
    if (scenario === "status") return send(response, 503, "Try again later", { "Retry-After": "2" });
    if (scenario === "media") {
      return send(response, 200, "<h1>This is HTML, not JSON</h1>", { "Content-Type": "text/html; charset=utf-8" });
    }
    if (held.has(run)) return send(response, 409, "This run is already waiting");

    hold(run, response, () => {
      response.end(bodyTails.get(scenario));
      return true;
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
