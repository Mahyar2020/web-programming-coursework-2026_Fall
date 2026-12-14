# Response workshop / Yanıt atölyesi

The local server sends response headers and begins the JSON body. You choose
when to finish the body or cancel the read. Yerel sunucu yanıt başlıklarını ve
gövdenin ilk parçasını gönderir. Gövdeyi tamamlatmayı veya okumayı iptal etmeyi
siz seçersiniz.

## Run / Çalıştırın

In the course folder containing `package.json`, open a terminal.
`package.json` içeren ders klasöründe bir terminal açın.

```text
npm run serve:response-workshop
```

Leave the server running. Open the address in the browser. Sunucuyu açık
bırakıp adresi tarayıcıda açın.

- English: http://127.0.0.1:8086/
- Türkçe: http://127.0.0.1:8086/tr.html

If 8086 is in use, run `node labs/week-06-response/server.mjs 8186` and use
8186 in the address. 8086 kullanımdaysa aynı komutla 8186'yı seçip adresi
değiştirin. Use Ctrl+C in the server terminal when done. İşiniz bitince
sunucunun çalıştığı terminalde Ctrl+C tuşlarına basın.

## Observe / Gözlemleyin

- Start **Valid event** and wait for HTTP 200 and the body-read step.
  **Geçerli etkinlik** ile başlayıp HTTP 200 ve gövde okuma adımını bekleyin.
- Release the body. The original GET completes and a separate POST returns
  204. Gövdeyi tamamlatın. İlk GET tamamlanır, ayrı POST 204 döner.
- Start again and cancel after headers. There should be no decoded result.
  Yeniden başlatıp başlıklardan sonra iptal edin. Çözümlenmiş sonuç olmamalıdır.
- Compare the HTTP, media type, syntax, shape, and empty outcomes.
  HTTP, medya türü, sözdizimi, yapı ve boş liste sonuçlarını karşılaştırın.

The run identifier connects each data request to its release control.
Changing the scenario affects the next request, not a body already held.
Çalışma kimliği veri isteğini kendi tamamlatma denetimiyle eşleştirir.
Senaryoyu değiştirmek bekleyen gövdeyi değil, sonraki isteği etkiler.

## Verify / Doğrulayın

```text
npm run test:response-workshop
```

The tests use the package's real local server rather than any public API.
They prove the body gate, abort after headers, and earliest rejection.
Testler bir dış hizmete bağlanmaz. Gövde beklemesini, başlıklardan sonra
iptali ve ilk başarısız denetimin hangisi olduğunu sınarlar.
