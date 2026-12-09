import assert from "node:assert/strict";
import { once } from "node:events";
import { createFormReceiptServer } from "../labs/week-02-forms/server.mjs";

const server = createFormReceiptServer();
server.listen(0, "127.0.0.1");
await once(server, "listening");
const base = `http://127.0.0.1:${server.address().port}`;
const values = (party = "2") => new URLSearchParams([
  ["party", party],
  ["event", "studio"],
  ["interest", "web"],
  ["interest", "design"],
]);

try {
  for (const language of ["en", "tr"]) {
    const start = await fetch(`${base}/${language}`);
    assert.equal(start.status, 200);
    const markup = await start.text();
    assert.match(markup, new RegExp(`<html lang="${language}">`));
    assert.match(markup, /<label for="party">/);
    assert.match(markup, /<button id="check" type="submit" form="workshop" formmethod="post"/);
    assert.doesNotMatch(markup, /<script\b/i, "Keep the exercise independent of client JavaScript.");
    const receiptPath = `${base}/${language}/receipt`;
    const preview = values();
    preview.append("intent", "preview");
    const get = await fetch(`${receiptPath}?${preview}`);
    assert.equal(get.status, 200);
    const getPage = await get.text();
    assert.match(getPage, /data-method="GET" data-status="200"/);
    assert.match(getPage, /<code>interest<\/code>.*<code>web<\/code>.*<code>interest<\/code>.*<code>design<\/code>/);
    assert.match(getPage, /<code>intent<\/code>.*<code>preview<\/code>/);
    assert.doesNotMatch(getPage, /<code>(internal|note)<\/code>/);

    const send = (party) => {
      const body = values(party);
      body.append("intent", "check");
      return fetch(receiptPath, { method: "POST", body });
    };
    const post = await send("4");
    assert.equal(post.status, 200);
    assert.match(await post.text(), /data-method="POST" data-status="200"/);
    const sameCount = await send("4.0");
    assert.equal(sameCount.status, 200, "An equivalent decimal spelling is the same whole count.");
    await sameCount.text();
    const invalidFormat = await send("0x4");
    assert.equal(invalidFormat.status, 422, "Only the form's decimal numeric syntax is accepted.");
    await invalidFormat.text();
    const invalid = await send("6");
    assert.equal(invalid.status, 422);
    const error = await invalid.text();
    assert.match(error, /href="#party"/);
    assert.match(error, /value="6" aria-describedby="party-hint party-error" aria-invalid="true"/);
    assert.match(error, /value="design" checked/);
    const wrongFormat = await fetch(receiptPath, { method: "POST", body: "party=2" });
    assert.equal(wrongFormat.status, 415);
    await wrongFormat.text();
  }
} finally {
  await new Promise((resolve, reject) =>
    server.close((error) => error ? reject(error) : resolve()),
  );
}
console.log("Form receipt passed: native markup, both languages, GET, POST, ordered repeated names and correction.");
