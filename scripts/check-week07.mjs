import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";
import { once } from "node:events";
import { readdir } from "node:fs/promises";
import { createStaticServer } from "./serve-static.mjs";

const root = new URL("../", import.meta.url);
const rootPath = fileURLToPath(root);
const solution = new URL("../labs/solutions/week-07/", import.meta.url);

function read(name) {
  return readFileSync(new URL(name, solution), "utf8");
}

function run(command, args) {
  const executable = process.platform === "win32" ? process.env.ComSpec : command;
  const commandArgs =
    process.platform === "win32" ? ["/d", "/s", "/c", [command, ...args].join(" ")] : args;
  const result = spawnSync(executable, commandArgs, {
    cwd: rootPath,
    encoding: "utf8",
    shell: false,
  });
  assert.equal(
    result.status,
    0,
    `${command} ${args.join(" ")} failed\n${result.error ?? ""}\n${result.stdout ?? ""}\n${result.stderr ?? ""}`,
  );
}

const types = read("types.ts");
const boundary = read("boundary.ts");
const model = read("model.ts");
const main = read("main.ts");
const html = read("index.html");
const concepts = read("concepts.ts");
const conceptsHtml = read("concepts.html");
const viteConfig = read("vite.config.ts");

assert.match(html, /type="module" src="\.\/main\.ts"/);
assert.match(types, /type LoadState\s*=\s*[\s\S]*kind: "loading"[\s\S]*kind: "ready"/);
assert.match(boundary, /value: unknown/);
assert.match(boundary, /value is EventRecord/);
assert.match(model, /indexBy<T, K extends PropertyKey>/);
assert.match(main, /assertNever\(current\)/);
assert.match(main, /const raw: unknown = await response\.json\(\)/);
assert.match(conceptsHtml, /type="module" src="\.\/concepts\.ts"/);
assert.match(concepts, /as const satisfies/);
assert.match(concepts, /Imported count after two increments/);
assert.match(concepts, /parseEvents\(invalidFixture\)/);
assert.match(viteConfig, /concepts: resolve\(import\.meta\.dirname, "concepts\.html"\)/);

run("npm", ["run", "typecheck:week07"]);
run("npm", ["run", "lint:week07"]);
run("npm", ["run", "format:week07:check"]);
run("npm", ["run", "test:week07:unit"]);
run("node", ["--test", "labs/week-07-modules/modules.test.mjs"]);
run("node", ["--test", "labs/week-07-modules/checked/checked.test.mjs"]);
run("node", ["--test", "labs/week-07-deployment/deployment.test.mjs"]);
run("npm", ["run", "build:week07"]);

// Test the production artifact with no Vite development server to fall back on.
const dist = new URL("dist/", solution);
const server = createStaticServer(fileURLToPath(dist));
server.listen(0, "127.0.0.1");
await once(server, "listening");
const origin = `http://127.0.0.1:${server.address().port}`;
try {
  for (const entry of ["index.html", "concepts.html", "concepts-tr.html"]) {
    const page = await fetch(`${origin}/${entry}`);
    assert.equal(page.status, 200, entry);
    const script = (await page.text()).match(/<script[^>]+src="([^"]+)"/)?.[1];
    assert.ok(script, `Missing bundled script in ${entry}`);
    const response = await fetch(new URL(script, page.url));
    assert.equal(response.status, 200, script);
    if (entry === "index.html") {
      const assets = await readdir(new URL("assets/", dist));
      const json = assets.find((name) => /^events-.+\.json$/.test(name));
      assert.ok(json, "Campus Hub JSON missing from production assets");
      assert.ok((await response.text()).includes(json), "Entry does not reference the JSON");
      const data = await fetch(`${origin}/assets/${json}`);
      assert.equal(data.status, 200);
      assert.match(data.headers.get("content-type") ?? "", /^application\/json/);
      assert.deepEqual(await data.json(), JSON.parse(read("data/events.json")));
    } else {
      await response.text();
    }
  }
} finally {
  await new Promise((resolve, reject) =>
    server.close((error) => (error ? reject(error) : resolve())),
  );
}

console.log("Week 7 checks passed: structure, types, lint, format, unit tests, build, and static artifact delivery.");
