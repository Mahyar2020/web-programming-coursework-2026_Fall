# Ek E - Oturum 1 için HTTP isteğinin yolculuğu

Tek bir Campus Hub sayfası, bir belge yanıtından ibaret değildir. Bu
etkinlikte önce bir yönlendirme, sonra belgenin kendisi, ardından bir
stil dosyası, bir betik ve ayrı veri istekleri göreceksiniz. Amaç durum
kodlarını ezberlemek değil, bir sonucun hangi isteğe ait olduğunu
kanıtla açıklamaktır.

## E.1 Adresin tarayıcıya ve sunucuya ait parçaları

Bir Tekdüzen Kaynak Konumlayıcısında (Uniform Resource Locator, URL)
şema, sunucu adı ya da adresi, bağlantı noktası, yol, sorgu ve parça
ayrı görevler üstlenir. `http://127.0.0.1:8081/lab/?topic=web#network`
adresindeki `127.0.0.1` bu bilgisayarı, `8081` bu sunucunun bağlantı
noktasını, `/lab/` ise kaynağı seçen yolu belirtir. `?topic=web` yolun
ardındaki sorgudur. `#network` tarayıcının sayfada kullanacağı parçadır.
Sunucuya gönderilen istek hedefi `/lab/?topic=web` biçimindedir.

Sunucu yolu her zaman disk üzerindeki klasör değildir. Bu örnekte
`/start` yolu bir yönlendirme üretir. `/lab/` yolu ise diskteki
`index.html` dosyasını gönderir. Göreli bağlantılar çözülürken son
eğik çizgi önemlidir. Örneğin `/labs/week01` temel adresine göre
`notes.html`, `/labs/notes.html` olur. Temel adres `/labs/week01/`
ise sonuç `/labs/week01/notes.html` olur.

## E.2 Ağ yolu, ad çözümleme ve güvenli bağlantı

Yerel döngü adresindeki bu laboratuvar için genel Alan Adı Sistemi
(Domain Name System, DNS) sorgusu gerekmez. Başka bir sitede bir alan adı
hem İnternet Protokolü sürüm 4 (IPv4), hem de sürüm 6 (IPv6) adresine
çözümlenebilir. İki DNS kaydının bulunması iki bağlantının da çalıştığını
göstermez. Tarayıcı, geciken ya da çalışmayan yolun tüm gezinmeyi
bekletmesini önlemek için bağlantı denemelerini farklı zamanlarda
başlatabilir. Geliştirici araçlarında görünüyorsa uzak adrese bakın.

Bant genişliği, belirli bir sürede taşınabilen veri miktarını, gecikme ise
verinin ulaşması için geçen süreyi anlatır. Gidiş dönüşü 100 milisaniye
süren ve küçük yanıtın aktarımı 2 milisaniye alan bir örnekte, hat hızı
iki katına çıktığında aktarım yaklaşık 1 milisaniye kısalır. Gidiş
dönüş süresi kendiliğinden yarıya inmez. Büyük bir görsel aktarımında
ise hat hızı toplam sürenin daha büyük bir kısmını etkileyebilir.

Güvenli bir web adresinde Aktarım Katmanı Güvenliği (Transport Layer
Security, TLS), istemciyle sunucu arasındaki veri aktarımını korur ve
sunucunun kimliğinin doğrulanmasını sağlar. Tarayıcı kurulmuş uygun bir
bağlantıyı yeniden kullanabilir. Ayrıca önbellekten karşılanan bazı
istekler sunucuya ulaşmaz. Bir dosyanın zamanlama görünümünde yeni bir
TLS görüşmesinin yer almaması, bağlantının şifresiz olduğu anlamına gelmez.

## E.3 Yönlendirme ile önbellek doğrulamasını ayırın

`302 Found` yanıtındaki `Location` alanını okuyun. Tarayıcı belirtilen
konuma yeni bir istek gönderebilir. Önbellek doğrulaması başka bir
işlemdir. Örneğin, tarayıcı daha önce aldığı etkinlik listesini
saklamış olabilir. Yanıt hâlâ tazeyse, geçerli önbellek kuralları
altında sunucuyla yeniden konuşmadan bunu kullanabilir.

Doğrulama gerekiyorsa istemci önceki yanıttaki varlık etiketini
(`ETag`) yeni isteğin `If-None-Match` başlığında gönderir. Sunucunun
seçtiği gösterim etiketle eşleşirse `304 Not Modified` yanıtı yeni
bir gövde getirmez. Önbellek, doğrulamayı daha önceki yanıtla birleştirir.
İçerik değişmişse sunucu `200` ile yeni gösterimi gönderebilir.
`304` durum kodu 3xx ailesindedir, fakat başka bir adrese gitme talimatı
değildir. Bu yönüyle `302` yanıtından ayrılır.

`Cache-Control: no-cache`, normal yeniden kullanımdan önce doğrulama
ister. Saklamayı bütünüyle yasaklamaz. `no-store` ise yanıtın önbellekte
saklanmamasını ister. Sunucu, içeriğe karar verirken `Accept-Language`
gibi istek başlıklarını kullanıyorsa, bunları `Vary` alanında
belirtebilir. Bu etkinlikte Türkçe görünüm ayrı bir yoldadır. Tarayıcı
dili ayarını değiştirmek gerekmez.

## E.4 Laboratuvar - isteği kaydedin ve gövdeyi inceleyin

Komutu proje kökünde çalıştırın ve sunucu terminalini açık bırakın.

```text
npm run serve:http-journey
```

Tarayıcıda geliştirici araçlarını açın, **Network** panelini seçin ve
**Preserve log** seçeneğini etkinleştirin. Eski satırları temizleyip
`http://127.0.0.1:8081/tr/start` adresine gidin. Bu bağlantı noktası,
Birinci Hafta'nın önceki çalışmasındaki 8000 numaralı bağlantı noktasından
farklıdır. Zaten son adresteyseniz ilk yönlendirmeyi yeniden görmek için
`/tr/start` yolunu tekrar açın. Son sayfayı yenilemek yönlendirmeyi
tekrarlamaz.

`/tr/start` satırında **Headers** sekmesini açın, `302` ve
`Location: /tr/lab/?topic=web#network` değerlerini bulun. Ardından
belge, stil dosyası, betik ve veri isteklerinin ayrı satırlarda
olduğunu görün. Şekil 1.19 gerçek tarayıcı çıktısıdır. Sol kutudaki
adres açık belgeye, sağ kutudaki istek hedefi başka bir isteğe, yani
etkinlik verisine aittir. Veri isteği de bir parça
(`#client-only`) ile başlatılmıştır, ancak sunucuya ulaşan hedefte
bu parça yoktur. Görseldeki oklar tarayıcı ile sunucu arasındaki
istek ve yanıt yönlerini temsil eder.

<!-- media:http-journey -->

İlk veri yanıtının **Response Headers** bölümündeki `ETag`
ile ikinci veri isteğinin **Request Headers** bölümündeki
`If-None-Match` değerlerini karşılaştırın. İki değer eşleşir.
Deney kodu, tarayıcının olağan önbelleğini devre dışı bırakarak
doğrulayıcıyı açıkça gönderir. Böylece betik `304` yanıtını
ve yanıt gövdesinin sıfır bayt olduğunu gösterebilir. Olağan
kullanımda tarayıcı doğrulamayı önbellekteki içerikle birleştirip
betiğe yeniden kullanılabilir yanıtı sunabilir.

Aşağıdaki kayıt gerçek tarayıcı gözleminden alınmıştır. Stil dosyası
ve betik istekleri bu kısa kayıttan çıkarılmıştır.

```text
GET /tr/start -> 302
GET /tr/lab/?topic=web -> 200
GET /api/events?topic=web -> 200
GET /api/events?topic=web -> 304
GET /missing-event -> 404
```

Son isteğin `404` dönmesi belgeyi silmez. O istek başka bir kaynağa
aittir. Hangi isteğin sayfa tarafından, hangisinin betik tarafından
başlatıldığını **Initiator** sütunundan inceleyin. Sadece yerel
laboratuvar verisini paylaşın. Başka sitelerden oturum bilgisi,
çerez veya kimlik doğrulama başlığı kopyalamayın.

İkinci terminalde `npm run test:http-journey` komutunu çalıştırın.
Test, aynı etiketi farklı sorguyla gönderdiğinde farklı içerik için
`200` ve yeni bir etiket bekler. Ayrıca `HEAD` yanıtının alanları
taşıdığı hâlde gövde göndermediğini sınar. Bu yüzden gövdesiz her
yanıtın önbellekle ilgili olduğu düşünülmemelidir. Sunucuyu Ctrl+C
ile durdurun.

## E.5 Alıştırmalar ve gerekçeli yanıtlar

1. **İki 3xx yanıtı.** `302` ile `304` neden aynı tarayıcı davranışını
   oluşturmaz?
2. **Farklı sorgu.** İlk etiket `topic=web` ile alınmıştır. Aynı etiket
   `topic=all` ile gönderilirse ne olur? Yanıtınızı iki gözlemle destekleyin.
3. **Eksik bağımlılık.** İlk denemede sayfa başlığı var ama durum
   kartları dolmuyor. İkinci denemede değerler var ama biçim yok.
   İlk kontrolünüz hangi dosya veya istek olur?

**Yanıtlar.** (1) `302`, tarayıcının isteyebileceği başka bir konumu
gösterir. `304`, aynı istek hedefinin eldeki gösterimini doğrular,
yeni bir adres veya gövde getirmez. (2) Bu laboratuvarda `200`
beklenir. Yeni etiketi ve JSON gövdesindeki boş etkinlik dizisini
önceki yanıtla karşılaştırın. (3) İlk durumda `app.js` isteğini
ve onun başlattığı veri isteklerini inceleyin. İkinci durumda
`styles.css` yanıtının durumuna ve ortam türüne bakın.

**Hızlı yoklama.** İlk belge isteği başarısız mı olmuştur? Hayır.
Belge `200` ile gelmiştir. `404` başka bir kaynağa, `304` ise
verinin ikinci isteğine aittir.

**Öğretim önerisi.** Öğrencilerden önce üç durum kartını tahmin
etmelerini isteyin. Bir öğrenci adres çubuğundaki parçayı, diğeri
Network panelindeki sorguyu ve durum kodlarını açıklasın. Ekran
görüntüsü yerine komut çıktısı da kabul edilebilir. Ölçüt, doğru
isteği doğru açıklamayla eşleştirmektir.

**Teknik inceleme tarihi: 9 Aralık 2026.** Durum kodları ve doğrulayıcılar
için [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html), önbellek
için [RFC 9111](https://www.rfc-editor.org/rfc/rfc9111.html), tarayıcı
isteklerini incelemek için [Chrome Network kılavuzu](https://developer.chrome.com/docs/devtools/network/)
kullanılabilir.
