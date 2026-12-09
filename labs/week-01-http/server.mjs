import { createHash } from "node:crypto";
import { readFileSync } from "node:fs";
import { createServer } from "node:http";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";

const files = new Map([
  ["/lab/", ["index.html", "text/html; charset=utf-8"]],
  ["/tr/lab/", ["index.html", "text/html; charset=utf-8"]],
  ["/app.js", ["app.js", "text/javascript; charset=utf-8"]],
  ["/styles.css", ["styles.css", "text/css; charset=utf-8"]],
]);

export function createJourneyServer() {
  return createServer((request, response) => {
    const { method } = request;
    const target = request.url;
    const send = (status, fields, body = "") => {
      response.writeHead(status, fields);
      response.end(method === "HEAD" || status === 304 ? undefined : body);
    };
    if (method !== "GET" && method !== "HEAD") {
      send(405, { Allow: "GET, HEAD", "Cache-Control": "no-store" });
      return;
    }
    const [path, query] = target.split("?", 2);
    if (path === "/" || path === "/start" || path === "/tr/start") {
      const languagePrefix = path === "/tr/start" ? "/tr" : "";
      send(302, {
        Location: `${languagePrefix}/lab/?topic=web#network`,
        "Cache-Control": "no-store",
      });
      return;
    }
    if (path === "/api/events") {
      const topic = new URLSearchParams(query).get("topic") ?? "web";
      const events = topic === "web" ? ["Accessible Web Studio"] : [];
      const body = JSON.stringify({ requestTarget: target, events });
      const etag = `"${createHash("sha256").update(body).digest("hex").slice(0, 16)}"`;
      const fields = { ETag: etag, "Cache-Control": "no-cache" };
      // Teaching subset: the lab sends one exact validator (or no validator).
      if (request.headers["if-none-match"] === etag) {
        send(304, fields);
      } else {
        send(200, {
          ...fields, "Content-Type": "application/json; charset=utf-8",
        }, body);
      }
      return;
    }
    const file = files.get(path);
    if (file) {
      const [name, type] = file;
      const body = readFileSync(new URL(name, import.meta.url));
      send(200, { "Content-Type": type, "Cache-Control": "no-store" }, body);
      return;
    }
    send(404, { "Content-Type": "text/plain; charset=utf-8", "Cache-Control": "no-store" }, "Fixture not found.\n");
  });
}

if (process.argv[1] && import.meta.url === pathToFileURL(resolve(process.argv[1])).href) {
  const server = createJourneyServer();
  server.listen(8081, "127.0.0.1", () => {
    console.log("Campus Hub HTTP journey. Listening on http://127.0.0.1:8081/");
    console.log("English /start | Türkçe /tr/start");
  });
}
