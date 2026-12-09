import assert from "node:assert/strict";
import { once } from "node:events";
import { fileURLToPath } from "node:url";
import { createStaticServer } from "./serve-static.mjs";

const server = createStaticServer(fileURLToPath(new URL("../labs/week-03-layout/", import.meta.url)));
server.listen(0, "127.0.0.1");
await once(server, "listening");
const origin = `http://127.0.0.1:${server.address().port}`;

try {
  for (const [language, route] of [["en", "/"], ["tr", "/tr.html"]]) {
    const page = await fetch(origin + route);
    assert.equal(page.status, 200);
    const markup = await page.text();
    assert.match(markup, new RegExp(`<html lang="${language}">`));
    const cards = [...markup.matchAll(/<article class="event-card">[\s\S]*?<\/article>/g)];
    assert.equal(cards.length, 2);
    assert.equal(cards[0][0], cards[1][0], "Both frames must contain identical cards.");
    assert.match(markup, /<legend>[^<]+<\/legend>/);
    assert.match(markup, /name="rule" id="wrap" checked/);
    assert.match(markup, /href="styles\.css"/);
    assert.doesNotMatch(markup, /<script\b/i);
  }
  const sheet = await fetch(origin + "/styles.css");
  assert.match(sheet.headers.get("content-type"), /^text\/css/);
  const css = await sheet.text();
  assert.match(css, /@media \(min-width: 54rem\)/);
  assert.match(css, /@container event-frame \(inline-size >= 26rem\)/);
  assert.match(css, /minmax\(0, 1fr\) auto/);
  assert.match(css, /overflow-wrap: anywhere/);
  const svg = await fetch(origin + "/workshop.svg");
  assert.match(svg.headers.get("content-type"), /^image\/svg\+xml/);
  assert.match(await svg.text(), /<svg /);
} finally {
  const closed = once(server, "close");
  server.close();
  await closed;
}
console.log("Layout context passed: both languages, identical card markup, three probe modes and shared assets.");
