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
