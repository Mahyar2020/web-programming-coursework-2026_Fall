import assert from "node:assert/strict";
import { once } from "node:events";
import { fileURLToPath } from "node:url";
import { createStaticServer } from "./serve-static.mjs";

const server = createStaticServer(fileURLToPath(new URL("../labs/week-05-submit-trace/", import.meta.url)));
server.listen(0, "127.0.0.1");
await once(server, "listening");
const origin = `http://127.0.0.1:${server.address().port}`;

try {
  for (const [lang, page, receipt] of [["en", "/", "receipt.html"], ["tr", "/tr.html", "receipt-tr.html"]]) {
    const response = await fetch(origin + page);
    assert.equal(response.status, 200);
    const html = await response.text();
    assert.match(html, new RegExp(`<html lang="${lang}">`));
    assert.match(html, new RegExp(`<form id="seat-form" action="${receipt.replace(".", "\\.")}" method="get">`));
    assert.match(html, /id="party" name="party" type="number" min="1" max="8" step="1" required/);
    assert.match(html, /<button type="submit" id="check" form="seat-form" name="intent" value="check">/);
    assert.match(html, /<fieldset id="script-controls" hidden>/);
    assert.match(html, /role="status"/);
    const target = await fetch(`${origin}/${receipt}?party=2&intent=check`);
    assert.equal(target.status, 200);
    assert.match(await target.text(), /<h1>[^<]+<\/h1>/);
  }
  const script = await fetch(origin + "/trace.js");
  assert.match(script.headers.get("content-type"), /javascript/);
  const source = await script.text();
  assert.match(source, /capture: true/);
  assert.match(source, /new FormData\(form, button\)/);
  assert.match(source, /event\.preventDefault\(\)/);
} finally {
  const closed = once(server, "close");
  server.close();
  await closed;
}
console.log("Submission trace passed: bilingual markup, form ownership, and static destinations.");
