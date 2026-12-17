import { createServer } from "node:http";

export function createNativeServer() {
  return createServer((req, res) => {
    res.setHeader("Content-Type", "application/json; charset=utf-8");
    const target = URL.parse(req.url, "http://127.0.0.1");
    if (!target) {
      res.statusCode = 400;
      return res.end(JSON.stringify({ error: "Invalid request target" }));
    }

    if (target.pathname !== "/health") {
      res.statusCode = 404;
      return res.end(JSON.stringify({ error: "Route not found" }));
    }
    if (req.method !== "GET" && req.method !== "HEAD") {
      res.statusCode = 405;
      res.setHeader("Allow", "GET, HEAD");
      return res.end(JSON.stringify({ error: "Method not allowed" }));
    }
    res.statusCode = 200;
    res.end(JSON.stringify({ service: "campus-hub", status: "ok" }));
  });
}
