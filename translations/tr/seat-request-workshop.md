# Ek H - Oturum 4 için JavaScript yer isteği atölyesi

Campus Hub tasarım atölyesinde üç boş yer var. Başvuru sayfası bir ile
sekiz arasında yer istenebileceğini söylüyor. Bir öğrenci beş, bir
başkası sıfır yazıyor. İkisi de olumlu yanıt almıyor, fakat nedenleri
farklı. Beş yer istemek kurala uygun. O oturumda yeterli yer yok.
Sıfır yazan öğrencinin ise girişini düzeltmesi gerekiyor. Bu örnek,
bu iki yanıtı ayırır ve gerçek bir rezervasyon yapmaz.

## H.1 Metni, sayıyı ve kararı ayırın

JavaScript, `Number("1e0")` ifadesinden `1` üretir. Üslü gösterimi
anlaması, bu alanın o yazımı kabul etmek zorunda olduğu anlamına gelmez.
Benzer biçimde `Number("")` sonucu `0` olsa da boş bir alan ile yazılmış
bir sıfır aynı şey değildir. Önce yazımı denetleyin. Ardından metni sayıya
çevirip sayının geçerli aralıkta ve güvenli tam sayı olduğuna bakın.
Son olarak isteği mevcut yer sayısıyla karşılaştırın.

Bir işlev bu kararları tek bir nesneyle bildirebilir. Nesnenin `kind`
özelliği karar türünü belirtir. `invalid` sonucundaki `reason`, geçersizliğin
nedenidir. `fits` sonucundaki `remaining`, onaydan sonra kalacak yer
sayısıdır ve sıfır olabilir. `not-enough` sonucundaki `shortBy` ise kaç
yerin eksik olduğunu gösterir. Önce `kind` değerini okuyun. Sonra o sonuca
ait özelliği kullanın. Her olumsuz sonuç için `false` dönseydik arayüz bu
ayrımı yapamazdı.

## H.2 Aynı hesabı terminalde ve tarayıcıda çalıştırın

Visual Studio Code'da **File > Open Folder** ile ders deposunun klasörünü
açın. Gezgin panelinde `package.json` ve `labs` aynı düzeyde görünmelidir.
**Terminal > New Terminal** ile komut panelini açın. Şu komutları
düzenleyiciye veya adres çubuğuna değil, terminale yazın:

```text
dir package.json
node labs/week-04-seat-check/trace.mjs
```

İlk komut dosyayı listeler. Dosyayı göremiyorsanız doğru klasörü açın.
İkinci komut Node.js'i başlatır ve `trace.mjs` dosyasını ona verir.
Giriş dosyası için `MODULE_NOT_FOUND` görürseniz kodu değiştirmeden önce
klasörü ve deponun güncel kopyasını kontrol edin. Sekiz satırlık çıktının
üçü şöyledir:

```text
"" -> {"kind":"invalid","reason":"blank"}
" 003 " -> {"kind":"fits","requested":3,"remaining":0}
"4" -> {"kind":"not-enough","requested":4,"shortBy":1}
```

JavaScript Nesne Gösterimi (JavaScript Object Notation, JSON) biçimine
çeviren `JSON.stringify()`, tırnakları görünür kılar. İkinci satırda
tırnakların içindeki boşluklar girdiye aittir. `trace.mjs`, girdileri
`cases.js` dosyasından, hesabı `seat-check.js` dosyasından alır.
Her satır üç boş yer üzerinden ayrı ayrı hesaplanır. Bir grubun sığması,
sonraki satırdaki yer sayısını azaltmaz.

Aynı terminalde `npm run serve:seat-check` komutunu çalıştırın.
`Open http://localhost:8084/` satırını gördüğünüzde terminali açık bırakın.
Tarayıcının adres çubuğuna `http://localhost:8084/tr.html` yazın. İngilizce
sayfaya **English** bağlantısıyla geçebilirsiniz. 8084 başka bir hizmete
aitse `node scripts/serve-static.mjs labs/week-04-seat-check 8184`
komutunu çalıştırıp tarayıcıda `http://localhost:8184/tr.html` adresini açın.

Şekil 4.18'de orta sütun yalnızca `Number(raw)` dönüşümünü gösterir.
Son sütunda ise terminalde çalıştırdığınız karar işlevinin sonucu yer
alır. `render.js` modülü bu verileri Hiper Metin İşaretleme Dili
(HyperText Markup Language, HTML) tablosuna yerleştirir. Kararı veren modül
belgeye erişmez. Bu nedenle aynı işlevler Node.js'te de çalışır. Tabloyu
oluşturan tarayıcı işlemlerini 5. oturumda inceleyeceğiz.

<!-- media:seat-check-workshop -->

“JavaScript modülü bekleniyor…” iletisi kalırsa **F12** veya
**Ctrl+Shift+I** ile Geliştirici Araçları'nı açın. **Network** (Ağ)
panelinde sayfayı yenileyin. `render.js`, `cases.js` ve `seat-check.js`
dosyalarının yüklendiğini kontrol edin. **Console** (Konsol) panelinde
ilk hata iletisine, dosya adına ve satır numarasına bakın.
Adres `file:` ile başlıyorsa sayfayı sunucu yerine doğrudan dosyadan
açmışsınız demektir. Adres çubuğunda sunucunun verdiği adresi kullanın.

## H.3 Her denetim adımını izleyin

1. `parseSeatRequest(raw)` önce girdinin metin olup olmadığına bakar.
   `trim()` baştaki ve sondaki boşlukları çıkarıp yeni bir dize verir.
   Sonuç boşsa girdi eksiktir. Bunu sıfır kişilik bir istek saymayın.
2. `/^[0-9]+$/` deseninde `^` başlangıcı, `$` sonu işaretler.
   `[0-9]` temel Latin rakamlarından birini, `+` ise bu öğenin bir
   veya daha çok kez yinelenmesini ister. Baştaki sıfırlar kabul edilir.
   Nokta, işaret, üs gösterimi ve başka yazı sistemlerindeki rakamlar
   kabul edilmez. Bu bir alan kuralıdır. Çok dilli bir ürün farklı
   yazımları kabul edecekse dönüştürme kurallarını açıkça belirler ve sınar.
3. `Number(text)` dönüşümünden sonra `Number.isSafeInteger(requested)`
   değerine bakın. Ardından bir ve sekiz dâhil olmak üzere aralığı
   denetleyin. İlk başarısız denetim kendi nedenini döndürür.
4. `previewSeats()`, mevcut yer sayısının geçerli olduğunu denetler ve
   istek sonucunun `ok` alanını okur. Yer varsa `available - requested`,
   yetmiyorsa `requested - available` hesaplanır. `<=` eşitliği de
   kapsadığı için üç yer varken üç kişilik grup sığar.

Güvenli en büyük `Number` tam sayısı 9.007.199.254.740.991'dir.
Daha büyük bazı tam sayılar temsil edilebilir, ancak komşu sayılar
birbirinden ayırt edilemeyebilir. Şekil 4.18'de `"9007199254740993"`
bir alt tam sayıya yuvarlanır. `Number.isInteger()` bu değeri tam sayı
sayar. `Number.isSafeInteger()` daha dar koşulu denetler. Büyük tam
sayıyla hesap yapacaksanız özgün metni denetleyip doğrudan `BigInt`
türüne dönüştürün. Kimliği dize olarak saklayıp JSON'da tırnak içinde
gönderin. Dönüşümde kaybolan rakamlar geri gelmez.

Yanlış yazılan istek, nedenini bildiren bir sonuç nesnesi döndürür.
Negatif boş yer sayısı ise çağıran kodun hatasıdır ve `RangeError`
oluşturur. Yan etkisiz önizleme kayıt yapmaz. Gerçek rezervasyonda
sunucu güncel boş yerleri denetler ve kaydı tutarlı biçimde günceller.

## H.4 Bir girdiyi değiştirip sınırları sınayın

Sunucu açıkken **Terminal > New Terminal** ile aynı ders klasöründe
ikinci terminali açıp şu komutu çalıştırın.

```text
npm run test:seat-check
```

`tests 7`, `pass 7` ve `fail 0` satırlarını arayın. Bu komut
tarayıcıyı değil, hesabı yapan işlevleri sınar.

Çalışma kopyanızda `cases.js` içindeki `"2 seats"` girdisini
`"2.0"` yapın. İki sütunu tahmin edin, kaydedin, terminal izini
yeniden çalıştırın ve sayfayı yenileyin. Dönüşüm `2` verir, karar
yazımı reddeder. Dosyayı eski hâline getirin. `previewSeats("1", 0)`
sonucunu tahmin edip yer yetersizliği testinden doğrulayın.

Teslimde `" 003 "`, `"9"` ve `"9007199254740993"` için üç aşamayı
ve test özetini kaydedin. Ekran görüntüsü tarayıcı çıktısını gösterir.
Test, kapsadığı koşullardaki davranışı doğrular. İkisi de rezervasyon yapmaz.

## H.5 Çalışma soruları ve açıklamalı yanıtları

**Soru 37.** Üç boş yer varken `""`, `"0"`, `" 003 "` ve `"4"`
için tablonun orta ve son sütunlarını tahmin edin. Hangi ilk denetim
geçersiz girdiyi durdurur? `"4"` için hangi sonuç alanını okursunuz?

**Yanıt 37.** `Number("")` ve `Number("0")` sonuçları `0` olur.
Atölye ilkini boş girişte, ikincisini aralık denetiminde reddeder.
`" 003 "` temizlenip `3`e dönüşür. `fits` sonucundaki `remaining: 0`
grubun tam sığdığını gösterir. `"4"` geçerli bir istektir. `kind`
alanı `not-enough` olduğunda `shortBy: 1` bir yerin eksik olduğunu bildirir.

**Soru 38.** Kimlik numarası `"9007199254740993"` önce `Number()`,
sonra `BigInt()` ile dönüştürülüyor. Sonuç neden yanlıştır? Programda
ve JSON iletisinde hangi temsili kullanırsınız?

**Yanıt 38.** İlk dönüşüm 9.007.199.254.740.992 sonucunu verir.
`BigInt` artık bu yuvarlanmış sayıyı alır. Kimliği dize olarak saklayın
ve JSON'da tırnak içinde gönderin. Hesap yapmak gerekiyorsa denetlenmiş
özgün metni doğrudan `BigInt` türüne dönüştürün.

**Soru 39.** Yeni kurala göre `"003"` geçersiz, `"3"` geçerli olsun.
Denetimi nereye koyarsınız ve hangi testler değişir? Sıfır boş yer
olmasının anlamı değişir mi?

**Yanıt 39.** İki yazım da `3`e dönüştüğünden boşlukları aldıktan sonra,
dönüşümden önce `/^(0|[1-9][0-9]*)$/` desenini uygulayın. Tek başına sıfırı
aralık denetimi reddeder. Baştaki sıfır testi artık `syntax` bekler.
Üç kişilik grubun sığması ve dört kişilik grubun bir yer eksiği değişmez.
Boş yer sayısı sıfır olabilir, istek sayısı en az bir olmalıdır.

**Öğretim önerisi.** Her sonuçta kullanıcıya ne söylerdiniz? Yanlış
girdiyi, yer yetersizliğini ve çağıran koddaki hatayı ayırın.

**Teknik inceleme (10 Aralık 2026).**
[Stanford CS142](https://web.stanford.edu/class/cs142/lectures/JavaScriptBasics.pdf),
[MDN JavaScript](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide),
[güvenli tam sayılar](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/isSafeInteger)
ve [JSON](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON/parse).
[Atölye kodu ve testleri](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall/tree/main/labs/week-04-seat-check).
