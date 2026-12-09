# Seat-request workshop / Yer isteği atölyesi

This Week 4 companion shows why text conversion is not the same as validation.
The browser and Node.js both import the side-effect-free decision in
`seat-check.js`. There is no reservation and no data is stored.

Bu ek atölyede metni sayıya çevirmekle girdiyi denetlemek arasındaki farkı
göreceksiniz. Tarayıcı ve Node.js, `seat-check.js` dosyasındaki aynı
yan etkisiz karar işlevini kullanır. Rezervasyon yapılmaz ve veri saklanmaz.

## Run / Çalıştırın

Open the course folder that contains `package.json`, then open a terminal
in that folder. `package.json` dosyasını içeren ders klasörünü açıp o
klasörde bir terminal açın.

```text
node labs/week-04-seat-check/trace.mjs
npm run test:seat-check
npm run serve:seat-check
```

The first command prints eight examples. The second runs seven tests.
The third starts the local file server. Leave it running and open the
language you want in your browser.

İlk komut sekiz örneği terminalde gösterir. İkinci komut yedi test
çalıştırır. Son komut yerel dosya sunucusunu başlatır. Terminal açık
kalırken istediğiniz dili tarayıcıda açın.

- English: http://localhost:8084/
- Türkçe: http://localhost:8084/tr.html

If port 8084 is in use, check whether the lab is already running.
To start it on another port, run
`node scripts/serve-static.mjs labs/week-04-seat-check 8184` and replace
8084 with 8184 in the browser address. Use Ctrl+C in the server terminal
when finished.

8084 kullanımdaysa önce atölyenin çalışıp çalışmadığına bakın. Başka bir
bağlantı noktası için `node scripts/serve-static.mjs labs/week-04-seat-check 8184`
komutunu kullanın. Tarayıcı adresinde de 8084 yerine 8184 yazın.
İşiniz bitince sunucunun çalıştığı terminalde Ctrl+C tuşlarına basın.

## Compare / Karşılaştırın

- `cases.js` supplies the inputs and fixed availability. Girdiler ve sabit
  boş yer sayısı burada tanımlanır.
- `seat-check.js` checks the written form, number, and availability.
  Yazımı, sayıyı ve boş yer durumunu denetler.
- `trace.mjs` prints outcomes in Node.js. Sonuçları Node.js terminalinde gösterir.
- `render.js` places them in the browser table. Sonuçları tarayıcı tablosuna yerleştirir.
- `seat-check.test.js` tests the shared functions. Ortak işlevleri sınar.

Explain why the two `0` values in the conversion column do not mean the
same thing. Then compare `"4"` and `"9"` with three seats available.
Change `"2 seats"` to `"2.0"` in a practice copy and predict the
conversion and validation results before refreshing.

Dönüşüm sütunundaki iki `0` değerinin neden aynı anlama gelmediğini
açıklayın. Üç boş yer varken `"4"` ve `"9"` girdilerini karşılaştırın.
Bir çalışma kopyasında `"2 seats"` yerine `"2.0"` yazın. Yenilemeden
önce dönüşüm ve denetim sonuçlarını tahmin edin.

Optional instructor check. Start a temporary Chrome profile with
`--remote-debugging-address=127.0.0.1 --remote-debugging-port=9342` and
a separate `--user-data-dir`. Run `node scripts/check-seat-check-browser.mjs`
from the repository root. This starts its own local server, verifies
both sets of rows and checks that the narrow table scroll stays inside
the table region. Close the temporary Chrome instance when done.
