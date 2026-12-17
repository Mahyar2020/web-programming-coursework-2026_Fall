# Deployment base path / Dağıtım taban yolu

From the coursework root, install the project dependencies if needed
with `npm ci`. Start the workshop in that same terminal.

Ders deposunun ana klasöründe, eksikse proje bağımlılıklarını
`npm ci` ile kurun. Atölyeyi aynı terminalde başlatın.

```text
node labs/week-07-deployment/serve.mjs
```

The script builds the same source with `base: "/"` and `base: "/campus/"`,
then serves each result from a separate port under `/campus/`.

- **8088** · [English](http://127.0.0.1:8088/campus/) · [Türkçe](http://127.0.0.1:8088/campus/tr.html)
- **8089** · [English](http://127.0.0.1:8089/campus/) · [Türkçe](http://127.0.0.1:8089/campus/tr.html)

Open Developer Tools, select **Network**, and reload each page. On 8088,
the HTML loads but its generated entry script requests `/assets/…` and
gets 404. On 8089, the entry script loads from `/campus/assets/…`. Click
**Use a root-relative URL** to see the data request fail with 404. Click
**Use the build base** to read **Web Studio** from
`/campus/data/event.json`.

Betik aynı kaynağı `base: "/"` ve `base: "/campus/"` ile derler.
İki çıktıyı da ayrı bağlantı noktalarından, `/campus/` yolu altında sunar.
Geliştirici Araçları'nda **Network** sekmesini açıp her sayfayı yeniden
yükleyin. 8088'de HTML yüklenir, ancak giriş betiği `/assets/…` adresinden
404 alır. 8089'da giriş betiği `/campus/assets/…` adresinden yüklenir.
**Köke göre adres kullan** düğmesi veri isteğinde 404 gösterir.
**Derleme taban yolunu kullan** düğmesi `/campus/data/event.json`
adresinden **Web Studio** etkinliğini okur.

```text
node --test labs/week-07-deployment/deployment.test.mjs
```
