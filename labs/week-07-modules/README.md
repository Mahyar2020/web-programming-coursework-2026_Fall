# Native module diagnosis / Yerel modüllerde hata tanılama

From the coursework root, run the static server and leave its terminal open.
Ders deposunun ana klasöründe statik sunucuyu çalıştırıp terminali açık bırakın.

```text
node scripts/serve-static.mjs labs/week-07-modules 8087
```

Open the [English workshop](http://127.0.0.1:8087/) and Developer Tools.
Run **Valid preview** twice. It shows five available seats and one evaluation
mark on the first attempt. The second attempt adds zero marks. In the
other trials, compare the Network request status and Content-Type with
the browser error and evaluation log. The missing dependency returns 404.
The text file downloads with status 200, but its media type is plain text.
The wrong export prevents the entry module from evaluating. The final trial
throws a seat-count error after recording an evaluation mark.

[Türkçe atölyeyi](http://127.0.0.1:8087/tr.html) açıp Geliştirici Araçları'na
geçin. **Geçerli önizleme** seçeneğini iki kez çalıştırın. İlk deneme beş boş
koltuk ve bir değerlendirme kaydı gösterir. İkinci deneme yeni kayıt eklemez.
Diğer denemelerde Network durum kodunu ve Content-Type başlığını tarayıcı
hatasıyla ve değerlendirme kaydıyla karşılaştırın. Eksik bağımlılık 404
döndürür. Metin dosyası 200 durumuyla gelir, ancak medya türü düz metindir.
Yanlış dışa aktarma adı giriş modülünün değerlendirilmesini engeller.
Son deneme bir değerlendirme kaydı ekledikten sonra koltuk sayısı hatası verir.

Run the focused tests from the coursework root.
Odak testlerini ders deposunun ana klasöründen çalıştırın.

```text
node --test labs/week-07-modules/modules.test.mjs
```

## Checked JavaScript / Denetlenen JavaScript

Keep the same static server running. Open the [English workshop](http://127.0.0.1:8087/checked/)
or [Türkçe atölye](http://127.0.0.1:8087/checked/tr.html). Try the source object
and the numeric JSON response. Both produce five available seats. The string
count fails the field check, while 13 registrations for a capacity of 12
passes the field check and fails the seat-count rule.

Aynı statik sunucu çalışırken denetlenen JavaScript sayfasını açın. Koddaki
nesneyi ve sayı içeren JSON yanıtını deneyin. Her iki örnekte beş boş koltuk
görünür. Metin olarak gelen kayıt sayısı alan denetiminde elenir. Kapasite
12 iken 13 kayıt içeren veri alan denetimini geçer ve koltuk sayısı kuralında
elenir.

Run these commands from the repository root after installing dependencies.
Bağımlılıkları kurduktan sonra komutları deponun ana klasöründe çalıştırın.

```text
node node_modules/typescript/bin/tsc --project labs/week-07-modules/checked/tsconfig.json --pretty false
node node_modules/typescript/bin/tsc --project labs/week-07-modules/checked/tsconfig.diagnostic.json --pretty false
node --test labs/week-07-modules/checked/checked.test.mjs
```

The first check exits successfully without output. The second deliberately
reports TS2322 for a string argument field and TS2345 for an unvalidated
`unknown` argument. The four automated tests should pass.

İlk denetim çıktı vermeden başarıyla biter. İkincisi, metin türündeki alan
için TS2322 ve henüz daraltılmamış `unknown` argüman için TS2345 tanısını
bilerek üretir. Dört otomatik test de geçmelidir.
