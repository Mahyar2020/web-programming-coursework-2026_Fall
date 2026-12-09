import assert from "node:assert/strict";
import { once } from "node:events";
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";
import { createStaticServer } from "./serve-static.mjs";
import { inspectPages } from "./check-workstation.mjs";

const root = new URL("../", import.meta.url);
const script = fileURLToPath(new URL("scripts/check-workstation.mjs", root));
const run = (cwd) => spawnSync(process.execPath, [script], { cwd, encoding: "utf8" });
const good = run(fileURLToPath(root));
assert.equal(good.status, 0, good.stderr);
assert.match(good.stdout, /^ROOT OK/m);
assert.match(good.stdout, /^HTTP SKIP/m);
const wrong = run(fileURLToPath(new URL("labs/", root)));
assert.equal(wrong.status, 1);
assert.match(wrong.stderr, /^ROOT FAIL/m);

async function serve(folder, verify) {
  const server = createStaticServer(fileURLToPath(new URL(folder, root)));
  server.listen(0, "127.0.0.1");
  await once(server, "listening");
  try {
    await verify(server.address().port);
  } finally {
    await new Promise((resolve, reject) =>
      server.close((error) => error ? reject(error) : resolve()),
    );
  }
}

await serve("labs/orientation/", async (port) => {
  const result = await inspectPages(port);
  assert.deepEqual(result.map((row) => row.status), [200, 200, 404]);
  assert.ok(result.every((row) => row.matches));
  const css = await fetch(`http://127.0.0.1:${port}/styles.css`);
  assert.equal(css.status, 200);
  assert.match(css.headers.get("content-type"), /^text\/css\b/);
  await css.text();
});
await serve("labs/foundations-clinic/", async (port) => {
  const [page] = await inspectPages(port);
  assert.equal(page.status, 200);
  assert.equal(page.matches, false, "A 200 response for the other lab must not pass.");
});
console.log("Orientation checks passed: directory, both documents, stylesheet, expected 404 and wrong-page rejection.");
