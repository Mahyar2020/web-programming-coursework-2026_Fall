import assert from "node:assert/strict";
import { once } from "node:events";
import { mkdtemp, rm } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { test } from "node:test";
import { createStaticServer } from "../../scripts/serve-static.mjs";
import { buildDeploymentCases } from "./build.mjs";

test("Two actual builds expose the host prefix in the browser's request addresses", async t => {
  const output = await mkdtemp(join(tmpdir(), "campus-deploy-"));
  const servers = [];
  t.after(async () => {
    await Promise.all(servers.map(server => new Promise(resolve => server.close(resolve))));
    await rm(output, { recursive: true });
  });
  await buildDeploymentCases(output);

  async function serve(directory) {
    const server = createStaticServer(join(output, directory));
    servers.push(server);
    server.listen(0, "127.0.0.1");
    await once(server, "listening");
    return `http://127.0.0.1:${server.address().port}`;
  }

  const root = await serve("root-build");
  const prefix = await serve("prefix-build");
  for (const entry of ["", "tr.html"]) {
    for (const [origin, scriptPrefix, expected] of [
      [root, "/assets/", 404],
      [prefix, "/campus/assets/", 200],
    ]) {
      const page = await fetch(`${origin}/campus/${entry}`);
      assert.equal(page.status, 200);
      const script = (await page.text()).match(/<script[^>]+src="([^"]+)"/)?.[1];
      assert.ok(script?.startsWith(scriptPrefix), script);
      const module = await fetch(new URL(script, page.url));
      assert.equal(module.status, expected);
      await module.text();
    }
  }
  const wrongData = await fetch(`${prefix}/data/event.json`);
  assert.equal(wrongData.status, 404);
  await wrongData.text();
  const correctData = await fetch(`${prefix}/campus/data/event.json`);
  assert.equal(correctData.status, 200);
  assert.deepEqual(await correctData.json(), { title: "Web Studio" });
});
