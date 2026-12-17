# Week 8 - From an HTTP Listener to an Express API

Open a terminal in the coursework repository root, where `package.json` is
visible. Use the Node.js version in `.nvmrc`. Run `npm ci` to install the
locked dependencies, then `npm run serve:week08:native`. Leave that terminal
running and open `http://127.0.0.1:8090/health` in a browser. The response is
`{"service":"campus-hub","status":"ok"}`. Try `/missing` for a 404.

Stop the native listener with `Ctrl+C`. Run `npm run serve:week08` and open
`http://127.0.0.1:8091/` for English or `http://127.0.0.1:8091/?lang=tr` for
Turkish. Open Developer Tools (`F12` or the browser menu), choose **Network**
and click **List events**, **Create an event**, then **Submit an empty title**.
For the three corresponding `events` rows, compare the method, status, request
payload, response headers and response body. Follow the first `201` response's
`Location` at `http://127.0.0.1:8091/api/events/2`. Reloading the page preserves
the events. Restarting the process restores the original fixture.

| File | Read it to explain |
| --- | --- |
| `native.mjs`, `serve-native.mjs` | HTTP exchange and process startup |
| `app.mjs`, `serve.mjs` | Express middleware, routes, responses and startup |
| `events.mjs` | Pure validation and normalization |
| `public/client.js` | Fetch and browser rendering |
| `openapi.yaml` | The interface visible to API consumers |
| `api.test.mjs` | Real HTTP integration tests using ephemeral ports |

In a second terminal, run `npm run test:week08`. The three tests exercise the
native server, creation and retrieval on Express, and rejected exchanges.

## Laboratory tasks and checkpoints

1. Trace the difference between typing `/health?source=lab` and `/other` into
   the native server's browser address. Record the path and received status.
2. Predict which fields in the new event come from the request and which come
   from the server. Use the `201` body and the subsequent `GET` to check.
3. After one valid creation, list the events before and after an invalid
   submission. Explain why the `422` in Network leaves the list unchanged.
4. Use an automated test to distinguish malformed JSON from a valid JSON string
   where an object is required. The test file contains a worked reference.
5. Match the `X-Request-Id` header to a line in the Express server terminal.
   Explain what the terminal log and Network each tell you.
6. In your own branch add `GET /api/events?room=Lab%20201`. Match room names
   exactly after URL decoding. Keep the unfiltered response when no `room` is
   provided. Add a test and document the optional query parameter. Compare with
   the chapter's worked lab answer after testing your own version.

## Türkçe çalışma özeti

Ders deponuzun `package.json` dosyasını içeren ana klasöründe `npm ci` çalıştırın.
`npm run serve:week08:native` komutunu verdikten sonra tarayıcıda
`http://127.0.0.1:8090/health` adresini açın. `Ctrl+C` ile bu sunucuyu durdurun.
`npm run serve:week08` komutunu çalıştırın ve
`http://127.0.0.1:8091/?lang=tr` adresine gidin. Geliştirici araçlarında
**Network/Ağ** sekmesini açın. Üç düğmeye sırayla basıp `200`, `201` ve `422`
yanıtlarının başlıklarını ve gövdelerini karşılaştırın. `201` yanıtının
`Location` başlığındaki yolu tarayıcıda açın. İkinci bir terminalde
`npm run test:week08` ile üç otomatik denetimin sonucunu görün. Bölüm 8'deki
laboratuvar adımlarını izleyin ve kayıt numarası, doğrulama ve süreç belleğiyle
ilgili çıkarımlarınızı gerçek yanıtlarla gerekçelendirin.
