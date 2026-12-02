import { access, readFile } from "node:fs/promises";
import { spawnSync } from "node:child_process";

const requiredFiles = [
  "labs/week-06/index.html",
  "labs/week-06/app.js",
  "labs/week-06/api.js",
  "labs/week-06/storage.js",
  "labs/week-06/styles.css",
  "labs/week-06/data/events.json",
  "labs/week-06/advanced-lab.md",
  "labs/week-06/advanced-lab-tr.md",
  "labs/starters/week-06/index.html",
  "labs/starters/week-06/app.js",
  "labs/starters/week-06/api.js",
  "labs/starters/week-06/storage.js",
  "labs/starters/week-06/advanced-lab.md",
  "labs/starters/week-06/advanced-lab-tr.md",
  "labs/solutions/week-06/index.html",
  "labs/solutions/week-06/app.js",
  "labs/solutions/week-06/api.js",
  "labs/solutions/week-06/api.test.js",
  "labs/solutions/week-06/storage.js",
  "labs/solutions/week-06/storage.test.js",
  "labs/solutions/week-06/data/events.json",
  "labs/solutions/week-06/advanced-lab-answers.md",
  "labs/solutions/week-06/advanced-lab-answers-tr.md",
  "book/part-2-browser-programming/06-asynchronous-javascript-and-web-apis.md",
  "translations/tr/chapter-06-asynchronous-javascript-and-web-apis.md",
];

for (const path of requiredFiles) await access(path);

const app = await readFile("labs/solutions/week-06/app.js", "utf8");
const api = await readFile("labs/solutions/week-06/api.js", "utf8");
const storage = await readFile("labs/solutions/week-06/storage.js", "utf8");
const html = await readFile("labs/solutions/week-06/index.html", "utf8");
const starter = await readFile("labs/starters/week-06/app.js", "utf8");
const chapter = await readFile("book/part-2-browser-programming/06-asynchronous-javascript-and-web-apis.md", "utf8");
const turkish = await readFile("translations/tr/chapter-06-asynchronous-javascript-and-web-apis.md", "utf8");

const evidence = [
  [api, "response.ok"], [api, "application/json"],
  [api, "2 ** attempt"], [app, "AbortController"], [app, "AbortError"], [app, "requestNumber"],
  [app, 'state.phase = "loading"'], [app, 'state.phase = "error"'], [app, '"empty" : "ready"'],
  [app, 'state.phase === "ready"'], [app, 'addEventListener("storage"'],
  [app, 'setAttribute("aria-busy"'], [app, "could not be saved in browser storage"],
  [storage, "JSON.parse"], [storage, "JSON.stringify"], [html, 'role="status"'],
  [storage, "return false"],
  [starter, "TODO 12"], [chapter, "Table 6.5 - Failure taxonomy"],
  [chapter, "Figure 6.12"], [chapter, "Answer 50"], [chapter, "Cross-Origin Resource Sharing"],
  [chapter, "AbortSignal.any"], [chapter, "response.bodyUsed"], [chapter, "QuotaExceededError"],
  [turkish, "Şekil 6.12"], [turkish, "Yanıt 50"], [turkish, "Kaynaklar Arası Kaynak Paylaşımı"],
  [turkish, "AbortSignal.any"], [turkish, "response.bodyUsed"], [turkish, "QuotaExceededError"],
];

for (const [source, expected] of evidence) {
  if (!source.includes(expected)) throw new Error(`Week 6 evidence missing: ${expected}`);
}

const tests = spawnSync(process.execPath, [
  "--test",
  "labs/solutions/week-06/api.test.js",
  "labs/solutions/week-06/storage.test.js",
], { stdio: "inherit" });
if (tests.status !== 0) process.exit(tests.status ?? 1);
console.log("Week 6 asynchronous JavaScript, Fetch, storage, and resilience checks passed.");
