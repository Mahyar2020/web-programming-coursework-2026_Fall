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

### Bounded retry / Sınırlı yeniden deneme

With the same server, open the [English retry page](http://127.0.0.1:8086/retry.html)
or [Türkçe yeniden deneme sayfası](http://127.0.0.1:8086/retry-tr.html).
Open **Network** in browser developer tools and filter by `retry-events`.
Start **503 then success** and look for 503 followed by 200. Repeat and
click **Cancel run** while the client waits. Only the first request should
appear in this run. Compare the one-request 429 and 404 cases with the
two-request case where both attempts return 503.

Aynı sunucu çalışırken [Türkçe sayfayı](http://127.0.0.1:8086/retry-tr.html)
açın. Geliştirici araçlarında **Network** paneline geçin ve
`retry-events` ile filtreleyin. **503, ardından başarı** denemesinde
önce 503, sonra 200 görmelisiniz. Deneyi tekrarlayın ve istemci beklerken
**Denemeyi durdur** düğmesine basın. Bu kez yalnızca ilk istek görünür.
Tek istekle biten 429 ve 404 durumlarını, iki isteğin de 503 döndürdüğü
durumla karşılaştırın.

### Request ownership / İstek sahipliği

With the same server running, open the
[English ownership page](http://127.0.0.1:8086/ownership.html) or
[Türkçe istek sahipliği sayfası](http://127.0.0.1:8086/ownership-tr.html).
Start both requests. Wait until both release buttons are enabled.
With **No ownership check**, release B before A and watch the earlier
event replace the newer one. With **Protect outcomes only**, release
A first and compare **Bodies still pending** with `aria-busy`.
With **Protect outcomes and cleanup**, choose an invalid body for A.
Release A before B. The trace records A's error and cleanup while
B remains the owner and stays busy until its body is released.

Aynı sunucu çalışırken [Türkçe sayfayı](http://127.0.0.1:8086/ownership-tr.html)
açın ve iki isteği başlatın. Tamamlatma düğmelerinin etkinleşmesini
bekleyin. **Sahiplik denetimi yok** seçeneğinde önce B'yi, sonra A'yı
tamamlatın. Eski etkinlik yeni etkinliğin yerini alır. **Yalnızca
sonuçları ve hataları koru** seçeneğinde önce A'yı tamamlatın ve
bekleyen isteklerle `aria-busy` değerini karşılaştırın. Son olarak
**Sonuçları, hataları ve temizliği koru** seçeneğini kullanıp A için
geçersiz bir gövde seçin. A'yı önce tamamlatın. İşlem izi A'nın
hatasını ve temizliğini kaydederken B'nin görünümü, gövdesi
tamamlanana kadar meşgul kalır.

### Framing a stream / Akışta kayıt sınırlarını bulma

With the same server running, open [the English stream page](http://127.0.0.1:8086/stream.html).
Start the stream. **Web Studio** appears while the second line waits for
more bytes. Send the second part to complete **Göl Atölyesi**, then send
the last part to finish the list. Repeat with **Final record has no newline**.
Observe that the earlier two events remain visible with a partial-list notice.

Aynı sunucu çalışırken [Türkçe akış sayfasını](http://127.0.0.1:8086/stream-tr.html)
açıp akışı başlatın. İkinci satır yeni baytları beklerken **Web Studio**
görünür. İkinci parçayı gönderip **Göl Atölyesi** kaydını tamamlayın.
Son parçayla liste tamamlanır. Deneyi **Son kaydın satır sonu eksik**
seçeneğiyle yineleyin. İlk iki etkinlik görünür kalır ve sayfa
listenin kısmi olduğunu bildirir.

### A bounded request pool / Sınırlı istek havuzu

Open [the English concurrency page](http://127.0.0.1:8086/concurrency.html)
with the same server running. Choose **Two at a time** and **Give B invalid JSON**.
Start the batch. Only A and B begin. Release B and wait for C's release
button to become available. Release C, then A, then D. The settlement
order shows **B → C → A → D**, while the results remain in input order.
Compare with **All four at once** and cancel that batch after inspecting
the active count.

Aynı sunucu çalışırken [Türkçe eşzamanlılık sayfasını](http://127.0.0.1:8086/concurrency-tr.html)
açın. **Aynı anda iki** ve **B geçersiz JSON döndürsün** seçeneklerini
işaretleyip işlemi başlatın. Yalnızca A ve B başlar. B'yi tamamlatıp C'nin
düğmesinin etkinleşmesini bekleyin. Ardından C'yi, A'yı ve D'yi bu
sırayla tamamlatın. Sonuçlanma sırası **B → C → A → D** görünür, tablo
ise girdi sırasını korur. **Dördü aynı anda** seçeneğinde etkin istek
sayısını gözlemleyin ve toplu işlemi iptal edin.

### Cursor pagination / Belirteçle sayfalama

Open [the English pagination page](http://127.0.0.1:8086/pagination.html).
Choose **First three events** with normal cursors, then read the events.
Two page requests supply three displayed records. The trace ends with
**Iterator closed**. Read all events to see three requests and five
records. Select **Repeated cursor on page two** with **All events**
to see the iterator reject the repeated cursor before a third request.

[Türkçe sayfalama sayfasını](http://127.0.0.1:8086/pagination-tr.html)
açın. Normal belirteçlerle **İlk üç etkinlik** seçeneğini çalıştırın.
İki sayfa isteğinden sonra üç kayıt görünür ve işlem izi
**Yineleyici kapandı** ile biter. **Tüm etkinlikler** seçeneğinde üç
istek ve beş kayıt görünür. Ardından **İkinci sayfada tekrarlanan
belirteç** seçeneğini deneyin. Yineleyici üçüncü istek gönderilmeden
önce tekrarlanan belirteci hata olarak bildirir.

### HTTP cache / HTTP önbelleği

Open [the English cache page](http://127.0.0.1:8086/cache.html) with
the response workshop server running. If Developer Tools is open, leave
**Disable cache** unchecked on the **Network** tab. Read the event
twice. The second read should leave the event GET count at one.
Choose **Revalidate now** and compare the server's 304 with Fetch's
200. Publish room B, then read normally and revalidate once more.
Room A can still come from the fresh cache entry. Revalidation detects
the new entity tag and delivers room B. Use **New trial** to repeat.

Aynı sunucu çalışırken [Türkçe önbellek sayfasını](http://127.0.0.1:8086/cache-tr.html)
açın. Geliştirici Araçları açıksa **Network** sekmesinde **Disable cache**
kutusunu boş bırakın. Etkinliği iki kez okuyun. İkinci okumada etkinlik
için GET sayısı birde kalmalıdır. **Şimdi doğrula** düğmesine basın ve
sunucudaki 304 ile Fetch'in döndürdüğü 200'ü karşılaştırın. B salonunu
yayımlayıp normal okumayı ve doğrulamayı yineleyin. Normal okuma taze
önbellek kaydından A salonunu gösterebilir. Doğrulama yeni varlık etiketini
saptar ve B salonunu getirir. **Yeni deneme** ile başa dönün.

### Performance timeline / Performans zaman çizelgesi

With the response workshop server running, open the
[English timing page](http://127.0.0.1:8086/timing.html).
Keep the tab visible and run **Wait for the server**, **Run one long task**,
and **Run short slices**. Each trial prepares the same event. Compare the
time to prepare the result with the actual firing time of the 100 ms probe
timer. For one long task they are close together. In the network and sliced
trials the probe normally runs well before the result is ready.
Record the three trials in Chrome Developer Tools on **Performance**, then
compare the **Timings**, **Network**, and **Main** tracks. Search for
`timing-event` to find the request and `campus-continuous` to find the
long-task trial's marks.

Yanıt atölyesi sunucusu çalışırken
[Türkçe zamanlama sayfasını](http://127.0.0.1:8086/timing-tr.html)
açın. Sekmeyi görünür tutun ve **Sunucuyu bekle**, **Tek uzun görev
çalıştır**, **Kısa dilimler çalıştır** seçeneklerini deneyin. Her deneme
aynı etkinliği hazırlar. Sonucun hazırlanma süresini 100 ms'lik
zamanlayıcının çalıştığı anla karşılaştırın. Uzun görevde bu değerler
birbirine yakındır. Ağ ve dilimli çalışma denemelerinde zamanlayıcı
çoğu zaman sonuçtan önce çalışır. Chrome Geliştirici Araçları'nda
**Performance** sekmesinden üç denemeyi kaydedin. **Timings**,
**Network** ve **Main** satırlarını karşılaştırın. İsteği
`timing-event`, uzun görevin işaretlerini `campus-continuous`
adıyla bulun.

### Controlled completion / Kontrollü sonuçlanma

With the response workshop server running, open the
[English testing page](http://127.0.0.1:8086/panel.html).
Start a trial and deliver the required event. The page shows **Web Studio**
while the optional notice is pending. Fail the notice and verify that the event
stays visible. Start again, deliver the notice first, and pause before delivering
the event. The notice is hidden while the event is pending. If the event
then fails, the notice remains hidden. The buttons settle local promises.
The app and the automated tests both use `panel.js`.

Yanıt atölyesi sunucusu çalışırken
[Türkçe test sayfasını](http://127.0.0.1:8086/panel-tr.html) açın.
Denemeyi başlatıp önce etkinliği getirin. Duyuru beklenirken
**Web Studio** görünür. Duyuruyu hatayla bitirin ve etkinliğin
görünür kaldığını doğrulayın. Yeni denemede önce duyuruyu getirin.
Etkinlik beklenirken duyuru gizli kalır. Etkinlik alınamazsa duyuru
gösterilmez. Düğmeler sayfadaki promise'leri sonuçlandırır.
Atölye ve otomatik testler aynı `panel.js` dosyasını kullanır.

Run the four focused tests from the repository root. Dört odak testini
deponun ana klasöründen çalıştırın.

```text
node --test labs/week-06-response/panel.test.mjs
```

### Response diagnosis / Yanıt tanılama

With the response workshop server running, open the
[English debugging page](http://127.0.0.1:8086/clinic.html). Open
**Network** in Developer Tools and inspect **Redirect to HTML**
and **HTML at the original address**. Both return final status
200 with HTML. Only the first has a 302 hop to `/clinic-sign-in`.
Compare the response body in Network with the reader's diagnosis.
Then inspect **JSON with the wrong fields** and **Valid empty list**.
The reader decodes both bodies and accepts only the valid event list.

Yanıt atölyesi sunucusu çalışırken
[Türkçe hata ayıklama sayfasını](http://127.0.0.1:8086/clinic-tr.html)
açın. Geliştirici Araçları'nda **Network** sekmesine geçin ve
**HTML sayfasına yönlendirme** ile **İlk adreste HTML** örneklerini
inceleyin. İkisinde de son durum kodu 200 ve gövde HTML'dir.
Yalnızca ilk örnekte `/clinic-sign-in` yoluna 302 yönlendirmesi
vardır. Network sekmesinde gördüğünüz gövdeyi okuyucunun
tanısıyla karşılaştırın. Ardından **Yanlış alan adları içeren
JSON** ve **Geçerli boş liste** örneklerini inceleyin. Okuyucu iki
gövdeyi de çözümler ve geçerli etkinlik listesini kabul eder.

Run the focused tests from the repository root. Odak testlerini
deponun ana klasöründen çalıştırın.

```text
node --test labs/week-06-response/clinic.test.mjs
```

### Tests / Testler

```text
npm run test:response-workshop
```

The tests use the package's real local server rather than any public API.
They prove the body gate, abort after headers, and earliest rejection.
Testler bir dış hizmete bağlanmaz. Gövde beklemesini, başlıklardan sonra
iptali ve ilk başarısız denetimin hangisi olduğunu sınarlar.
