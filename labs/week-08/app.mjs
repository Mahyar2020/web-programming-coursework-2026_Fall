import { randomUUID } from "node:crypto";
import { performance } from "node:perf_hooks";
import { fileURLToPath } from "node:url";
import express from "express";
import { validateEvent } from "./events.mjs";

const publicDirectory = fileURLToPath(new URL("./public/", import.meta.url));

function problem(res, status, title, code, extensions = {}) {
  return res.status(status).type("application/problem+json").json({
    type: "about:blank",
    title,
    status,
    code,
    requestId: res.locals.requestId,
    ...extensions,
  });
}

function methodNotAllowed(allow) {
  return (_req, res) => {
    res.set("Allow", allow);
    return problem(res, 405, "Method Not Allowed", "method_not_allowed");
  };
}

function requireJson(req, res, next) {
  const type = req.get("Content-Type")?.split(";", 1)[0].trim().toLowerCase();
  if (type !== "application/json") {
    return problem(res, 415, "Unsupported Media Type", "json_required");
  }
  next();
}

export function createApp({ log = console.log } = {}) {
  const app = express();
  const events = [{ id: 1, title: "Web Studio", room: "Lab 201" }];
  let nextId = 2;

  app.use((req, res, next) => {
    const started = performance.now();
    const requestId = randomUUID();
    res.locals.requestId = requestId;
    res.set("X-Request-Id", requestId);
    res.once("finish", () => {
      log(JSON.stringify({
        requestId, method: req.method, route: req.route?.path ?? "unmatched",
        status: res.statusCode, durationMs: Math.round(performance.now() - started),
      }));
    });
    next();
  });

  app.use("/api", (_req, res, next) => {
    res.set("Cache-Control", "no-store");
    next();
  });

  app.get("/health", (_req, res) => res.json({ service: "campus-hub", status: "ok" }));
  app.all("/health", methodNotAllowed("GET, HEAD"));
  app.get("/api/events", (_req, res) => res.json(events));
  app.post("/api/events", requireJson,
    express.json({ limit: 2048, strict: false, inflate: false }), (req, res) => {
      const result = validateEvent(req.body);
      if (result.errors) {
        return problem(res, 422, "Unprocessable Content", "invalid_event", { errors: result.errors });
      }
      const event = { id: nextId++, ...result.event };
      events.push(event);
      return res.location(`/api/events/${event.id}`).status(201).json(event);
    });
  app.all("/api/events", methodNotAllowed("GET, HEAD, POST"));

  app.get("/api/events/:id", (req, res) => {
    const event = events.find((entry) => String(entry.id) === req.params.id);
    if (!event) return problem(res, 404, "Not Found", "event_not_found");
    res.json(event);
  });
  app.all("/api/events/:id", methodNotAllowed("GET, HEAD"));

  app.use(express.static(publicDirectory));
  app.use((_req, res) => problem(res, 404, "Not Found", "route_not_found"));

  app.use((error, _req, res, next) => {
    if (res.headersSent) return next(error);
    switch (error.type) {
      case "entity.parse.failed": return problem(res, 400, "Bad Request", "invalid_json");
      case "entity.too.large": return problem(res, 413, "Content Too Large", "body_too_large");
      case "charset.unsupported":
      case "encoding.unsupported":
        return problem(res, 415, "Unsupported Media Type", "unsupported_encoding");
    }
    if (error instanceof URIError && error.status === 400) {
      return problem(res, 400, "Bad Request", "invalid_path");
    }
    log(JSON.stringify({ requestId: res.locals.requestId, error: "internal_error" }));
    return problem(res, 500, "Internal Server Error", "internal_error");
  });
  return app;
}
