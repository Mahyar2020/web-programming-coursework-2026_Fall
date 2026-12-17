# Oturum 8 - HTTP dinleyicisinden Express API'sine

Oturum 6'daki **Etkinlikleri yükle** düğmesine bastığınızda tarayıcıdaki kod bir istek gönderip yanıtı bekliyordu. Bu oturuma iletişimin öbür ucundan başlayacağız. İsteği karşılayan süreci başlatacak, sürecin ne yapacağına karar verecek ve yanıtı sayfadan bağımsız olarak inceleyeceksiniz. Oturumun sonunda Campus Hub, etkinlikleri listeleyebilen ve yeni etkinlikleri kabul edebilen bir uygulama programlama arayüzüne (Application Programming Interface, API) sahip olacak.

İlk sunucuda Node.js'in yerleşik Hiper Metin Aktarım Protokolü (Hypertext Transfer Protocol, HTTP) modülünü kullanacağız. İkinci sunucuda aynı istek ve yanıt işlemlerini rotalar ve ara katman işlevleri hâlinde düzenleyen Express 5 çerçevesini kullanacağız. İki sunucu da kendi bilgisayarınızda çalışacak. Örnekler 1. Oturumdaki HTTP kavramlarına, 6. Oturumdaki `fetch` örneklerine ve 7. Oturumdaki modüllere ve paket kilit dosyasına dayanır.

## Öğrenme çıktıları

- Sunucu sürecini, dinlediği adresi, tarayıcıyı ve ikisini birbirine bağlayan isteği belirlemek.
- Yerleşik Node.js sunucusunda istek yönteminden ve hedefinden başlayıp yanıtın durum koduna, başlıklarına ve gövdesine kadar işlemleri izlemek.
- Express rotaları tanımlamak ve ara katman işlevlerini isteğin izlediği sıraya göre düzenlemek.
- JavaScript Nesne Gösterimi (JavaScript Object Notation, JSON) biçimindeki bir gövdeyi çözümlemeyi, etkinlik alanlarını denetlemeyi ve kaydı oluşturma kararını birbirinden ayırmak.
- `201 Created` yanıtı, `Location` başlığı ve ayrı bir okuma isteğiyle yeni kaydın oluşturulduğunu doğrulamak.
- Tarayıcı yanıtını yapılandırılmış bir günlük kaydıyla eşleştirmek, API'yi gerçek bir bağlantı üzerinden sınamak ve küçük bir OpenAPI sözleşmesini okumak.

# 1. İsteklere yanıt verebilecek bir süreç başlatın

## 1.1 İki ortamda aynı dil

Tarayıcıdaki JavaScript, sayfanın Belge Nesne Modelini (Document Object Model, DOM) okuyabilir, düğmeye tıklanmasını izleyebilir ve ağ üzerinden istek gönderebilir. Node.js süreci ise bir ağ soketi açıp bağlantı bekleyebilir, ortam ayarlarını okuyabilir ve çalıştığı süre boyunca birden çok istemciden gelen mesajları işleyebilir. Her iki ortam da JavaScript çalıştırır ve modül içe aktarabilir. Sunduğu olanaklar ortama göre değişir. Örneğin `document.querySelector` bir web sayfasına, `node:http` ise Node.js'e aittir. Laboratuvarda `public/client.js` tarayıcıda, `app.mjs` Node.js'te çalışır. İki ortam HTTP mesajlarıyla haberleşir. Başka bir dille yazılmış bir program da aynı isteği gönderebilir.

## 1.2 Depodan ilk yanıta

Kişisel ders deponuzun ana klasöründe bir terminal açın. Visual Studio Code'da **Dosya → Klasör Aç** ile depo klasörünü açın, ardından **Terminal → Yeni Terminal** seçeneğini kullanın. Terminal, komut yazmanız için bir istemin beklediği paneldir. Windows'ta `dir package.json` komutunu çalıştırın ve çıktıda `package.json` dosyasını arayın. macOS veya Linux'ta `ls package.json` kullanın. Dosya görünmüyorsa depo klasörünü açıp yeniden kontrol edin. `node --version` komutunun sonucunu `.nvmrc` dosyasıyla karşılaştırın. Yerleşik modülle hazırlanan örneği npm bağımlılıklarını kurmadan çalıştırabilirsiniz.

```text
npm run serve:week08:native
```

Terminalde şu satırın görünmesini bekleyin. Sunucu çalışırken komut istemi geri gelmez.

```text
Listening at http://127.0.0.1:8090/
```

Tarayıcının adres çubuğuna `http://127.0.0.1:8090/health` yazın. `127.0.0.1`, İnternet Protokolü sürüm 4 (IPv4) geri döngü adresidir. Bağlantı kendi bilgisayarınızda kalır. `8090` önündeki iki nokta işareti, bağlantı noktası numarasını adresten ayırır. `/health` ise o bağlantı noktasındaki programdan istenen yoldur. Program, bağlandığı adres ve bağlantı noktasında gelen bağlantıları beklediği için **dinleyici** olarak adlandırılır. Tarayıcıda aşağıdaki yanıt görünür. Tarayıcının JSON görüntüleyicisi boşluklar veya satır sonları ekleyebilir.

```json
{"service":"campus-hub","status":"ok"}
```

Bu sonuç, dinleyicinin bu isteği işleyebildiğini gösterir. İleride bir hazır olma denetiminin veritabanı gibi bağımlılıkları da incelemesi gerekebilir. Başlangıç satırı, sürecin adrese başarıyla bağlandığını bildirir. Bir rotanın çalıştığını anlamak için o rotaya istek göndermek gerekir. Öte yandan `404` yanıtı geldiğinde bir HTTP sunucusunun yanıt verdiğini zaten bilirsiniz. Bu örnekte kök yol `/` için `404` döner. Başarılı rotayı görmek için `/health` yolunu açın.

## 1.3 Sürecin ömrü ve yapılandırma

Tarayıcıyı kullanırken sunucu terminalini açık tutun. Dinleyici çalışırken başka bir komut yazmanız gerekirse terminal panelindeki **+** düğmesiyle ikinci bir terminal açın. Birinci terminali dinleme satırından, ikinci terminali de komut bekleyen istemden tanıyabilirsiniz. Sunucuyu durdurmak için sunucu terminaline tıklayıp `Ctrl+C` tuşlarına basın. `/health` sayfasını yenileyin. Bağlantı kurulamadığında görünen uyarıyı, sunucunun döndürdüğü HTTP hata yanıtıyla karşılaştırın.

Başlatma dosyaları `listen.mjs` içindeki `listen` işlevini çağırır. Bu yardımcı işlev `PORT` ortam değişkenini okur. Değişken tanımsızsa başlatma dosyasında belirtilen varsayılan bağlantı noktası kullanılır. Süreç, ortam değişkenlerini başlatılırken devralır. Bir değeri değiştirirseniz süreci yeniden başlatın ve terminalde yazan yeni adresi kullanın. `EADDRINUSE`, seçilen adres ve bağlantı noktasında başka bir dinleyicinin çalıştığını bildirir. Daha önce kendi başlattığınız sunucuyu tanıyorsanız durdurun ya da boş bir bağlantı noktası seçin. PowerShell'de tek bir deneme için 8092'yi seçmek üzere aşağıdaki komutları çalıştırabilirsiniz. Son komuttan önce sunucuyu `Ctrl+C` ile durdurun.

```powershell
$env:PORT = "8092"
npm run serve:week08:native
Remove-Item Env:PORT
```

macOS veya Linux'ta `PORT=8092 npm run serve:week08:native` komutu değeri o çalıştırma için belirler. İki durumda da başarı satırı `:8092/` ile biter. Ders örneği yerel çalışma için geri döngü adresine bağlanır. Barındırılan bir hizmette ağ, aktarım ve yapılandırma kararları ayrıca ele alınır. Bu konular dağıtım bölümlerinde işlenecek.

# 2. Yerleşik sunucudaki HTTP alışverişini izleyin

## 2.1 İsteği okuyun ve yanıtı tamamlayın

`labs/week-08/native.mjs` dosyasını açın. `createServer` işlevine verilen işlev, sunucuya ulaşan her HTTP isteği için çağrılır. Bu aşamada Node.js gelen istek satırını ve başlıkları ayrıştırmıştır. İstek nesnesi bu bilgileri işleyiciye sunar. İşleyici yanıt nesnesi üzerinden durum kodunu ve başlıkları belirleyip yanıtı tamamlar. Aşağıdaki satırlarda çalışan işleyicinin başarılı yanıtı hazırlayan kısmı yer alır. Yol ve yöntem kontrolleri `res.statusCode = 200` satırına gelmeden yapılır.

```js
res.setHeader("Content-Type", "application/json; charset=utf-8");
// /health yolundaki GET veya HEAD isteği için:
res.statusCode = 200;
res.end(JSON.stringify({ service: "campus-hub", status: "ok" }));
```

Başlık, içerik biçimini ve karakter kodlamasını bildirir. `utf-8`, 8 bitlik Unicode Dönüşüm Biçimini (8-bit Unicode Transformation Format, UTF-8) belirtir. `JSON.stringify` JavaScript nesnesini metne dönüştürür. `res.end` bu yanıtı tamamlar ve sunucu başka bir isteği işleyebilir. `HEAD` isteğinde Node.js gövdeyi göndermez. Böylece içerik baytlarını almadan yanıtın üst verilerini inceleyebilirsiniz. Laboratuvar testi gerçek bir `HEAD` isteği gönderip yanıt gövdesinin boş olduğunu kontrol eder.

`F12` tuşuyla ya da tarayıcı menüsündeki **Geliştirici araçları** seçeneğiyle araçları açın. **Network (Ağ)** sekmesi görünmüyorsa sekme çubuğundaki taşma okuna bakın. Ağ sekmesi açıkken `/health` sayfasını yenileyin. `health` satırını seçip **Headers (Başlıklar)** ve **Response (Yanıt)** panellerini inceleyin. Durum kodunu ve ortam türünü okuyarak tarayıcıda görünen yanıtı yukarıdaki kaynak satırlarıyla eşleştirin.

## 2.2 Yöntem, yol, sorgu ve işleyicinin kararı

`/health?source=lab` adresinde yol `/health`, sorgu ise `source=lab` bölümüdür. Kod, göreli istek hedefini çözümlemek için `URL.parse` işlevini bir taban adresiyle çağırır ve `target.pathname` değerini karşılaştırır. Sorgu parametreleri bir uç noktanın davranışını ayrıntılandırabilir. Sorgu ve yol, adresin ayrı parçalarıdır. İsteği işleyecek kodla isteği eşleştiren kurala **rota** denir. Yerleşik sunucu eşleştirmeyi koşul ifadeleriyle yapar. `GET /health` ve `HEAD /health` isteklerini karşılar. Bilinmeyen yol için `404` döner. Bilinen yolda başka bir yöntem kullanılırsa `405` durum kodunu ve `Allow: GET, HEAD` başlığını gönderir.

İstekler farklı zamanlarda gelir. Girdi ve çıktı (input/output, I/O) işlemlerinde çoğu kez beklemek gerekir. İstek nesnesi, gövde verisini parçalar hâlinde sunabilir. JSON belgesinin tamamlanması için birkaç parçanın ulaşması gerekebilir. Kısa işleyiciler sayesinde Node.js, bir girdi veya çıktı işlemini beklerken hazır olan başka işleri ele alabilir. `async` işaretleyicisi, uzun bir eşzamanlı döngüyü JavaScript iş parçacığından başka bir yere taşımaz. Eşzamanlı işlemleri kısa tutun ve istek gövdesini belleğe alırken boyutunu sınırlayın. Express örneğinde bu sınırın hangi aşamada uygulandığını göreceksiniz.

# 3. Aynı kararları Express ile düzenleyin

## 3.1 Uygulamayı kurun ve başlatın

Yerleşik dinleyiciyi kendi terminalinde durdurun. Deponun aynı ana klasöründe önce `npm ci`, ardından `npm run serve:week08` komutunu çalıştırın. Kilit dosyası, denenen Express sürümünü ve bağımlılıklarını belirler. `Listening at http://127.0.0.1:8091/` satırını görmelisiniz. Tarayıcıda bu adresi açın. Türkçe arayüz için eğik çizgiden sonra `?lang=tr` ekleyin. Panel açılışta etkinlik listesini yükler. Beklenen ilk sonucu Şekil 8.2'de görebilirsiniz. Tarayıcıyı kullanırken veya ikinci terminalde test çalıştırırken sunucu süreci çalışmayı sürdürür.

## 3.2 Uygulama ile dinleyiciyi ayrı kurun

`serve.mjs` bağlantı noktasını açar. `app.mjs` içindeki `createApp` ise istek işleyicisini hazırlar. Bu ayrım sayesinde testler birbirinden bağımsız uygulamalar oluşturabilir ve boş bağlantı noktası seçimini işletim sistemine bırakabilir. Her uygulama tek bir etkinlikle başlar ve kendi bellek içi dizisini kullanır. Tarayıcıyı yenilediğinizde aynı süreçten güncel içeriği istersiniz. Sunucu yeniden başlatıldığında yeni bir dizi oluşturulur. 9. Oturumda kalıcı veriyi veritabanında tutacağız.

Express, yöntem ve yolu eşleştirerek isteği ilgili işleve iletir. `app.get("/api/events", ...)` etkinlik listesini, `app.post("/api/events", ...)` oluşturma işlemini karşılar. `app.get("/api/events/:id", ...)` ifadesindeki `:id` yol parçası `req.params.id` ile okunur. Yol parametresi tek bir öğeyi belirleyebilir. `?room=Lab%20201` gibi isteğe bağlı bir sorgu ise koleksiyonu süzebilir. İlgili `GET` rotasından önce açıkça tanımlanmış bir `HEAD` rotası yoksa Express, `HEAD` isteğini ilgili `GET` rotası üzerinden karşılar.

`app.mjs` dosyasındaki koleksiyon işleyicisini okuyup çıktısını Şekil 8.2 ile karşılaştırın.

```js
app.get("/api/events", (_req, res) => res.json(events));
```

İlk argüman eşleştirilecek yoldur. İkinci argümandaki `_req` adının başındaki alt çizgi, kullanılmayan bir parametreyi belirtmek için kullanılan bir yazım geleneğidir. `res.json(events)` diziyi JSON metnine çevirir, yanıtın ortam türünü belirler ve varsayılan `200` durumuyla yanıtı tamamlar. Koleksiyon boş olsaydı başarılı yanıtta `[]` dönerdi. Koleksiyonun adresi yine geçerlidir. İstenen kayıt numarası dizide bulunmuyorsa öğe işleyicisi `404` döndürebilir.

## 3.3 Ara katman işlevlerini sırasıyla okuyun

Bir ara katman işlevi isteği inceleyebilir, bir sonraki işleyici için bilgi hazırlayabilir ya da yanıt gönderebilir. Olağan bir ara katman işlevi, zincirdeki sonraki uygun işlevleri çalıştırmak için `next()` çağırır. Yanıtı gönderen bir işleyicinin bu aşamada dönmesi veya zincirin devamını başka bir yolla önlemesi gerekir. Şekil 8.1, geçerli bir etkinlik isteğinin yolunu ve isteğin reddedilebileceği üç aşamayı gösterir. Tarayıcı JSON baytlarını gönderir. Ayrıştırıcı baytları bir değere dönüştürür. Uygulama, dizisini değiştirmeden önce bu değeri doğrular.

<!-- figure:server-request-flow -->

Laboratuvar uygulaması önce isteğe bir kimlik verir ve yanıt tamamlandığında günlük kaydı oluşturacak işlevi bağlar. Oluşturma rotası ortam türünü denetler, boyutu sınırlı gövdeyi ayrıştırır ve `validateEvent` işlevini çağırır. Bu işlev başlık ve derslik alanları olan bir nesne bekler. Dizgilerin başındaki ve sonundaki boşlukları temizler, uzunlukları denetler ve yalnızca kabul edilen alanları yeni nesneye kopyalar. Sunucunun kendi `id` değerini üretmesi, istemcinin gönderdiği bir `id` alanının kayıt numarasını belirlemesini önler. Günlükte rota kalıbı, yöntem, durum kodu, geçen süre ve istek kimliği yer alır. İstek gövdeleri ve sorgu değerleri günlüğe yazılmaz.

Doğrulama başarılı olursa oluşturma işleyicisi şu üç satırı çalıştırır. Yeni kayıt numarasını ve adresi Şekil 8.3 ile karşılaştırın.

```js
const event = { id: nextId++, ...result.event };
events.push(event);
return res.location(`/api/events/${event.id}`).status(201).json(event);
```

`nextId++` mevcut kayıt numarasını kullanır, ardından sayacı artırır. Yayma işleci, doğrulanmış `title` ve `room` alanlarını kopyalar. `events.push` yeni nesneyi diziye ekler. Böylece aynı süreçte sonraki okuma istekleri nesneyi görebilir. `location` başlığı, `status` ise durum kodunu belirler. `json` temsili yazıp yanıtı tamamlar. `return` işleyiciden çıkar. Şekil 8.4'teki doğrulama hatasında işleyici bu satırların hiçbirine ulaşmadan döner.

Geçerli bir JSON gövdesi, uygulamanın kabul edemeyeceği bir etkinliği tarif edebilir. Örneğin `{"title":"  ","room":"Lab 110"}` geçerli JSON'dur. Boşluklar çıkarılınca başlık boş kalır. `{"title":` ise tamamlanmış bir JSON belgesi olarak ayrıştırılamaz. Bu durumda ayrıştırıcı, doğrulayıcıya verebileceği bir değer üretemez. `2048` sınırı gövdenin bayt sayısına uygulanır. Alan uzunlukları ise kenar boşlukları temizlendikten sonra Unicode kod noktaları üzerinden ölçülür. Aksanlı bir harf birden çok bayt kaplayabilir. Ekranda tek karakter gibi görünen bazı işaretler de birden çok kod noktasından oluşur.

## 3.4 Her hata için anlamlı bir HTTP yanıtı verin

Bir işleyici eşzamanlı olarak hata fırlatır veya reddedilen bir Promise döndürürse Express 5, hata işleyen ara katmanı çağırabilir. Bu işlev dört parametreyle `(error, req, res, next)` tanımlanır ve rotalardan sonra yerleştirilir. Yanıt başlıkları gönderilmişse hata işleyici, `next(error)` ile sorunu zincirin devamına aktarır. Daha önce gönderilen başlıkları ve durum kodunu değiştiremez. Rota bulunamadığında istek, zincirin sonundaki olağan varsayılan işleyiciye ulaşır. Bir alan bilerek reddedildiğinde oluşturma işleyicisi yanıtı gönderip döner. Bu yollar, hata işleyen ara katmanın yakaladığı hatalarla aynı yanıt yapısını kullanabilir.

Tablo 8.1, her durum kodunu o koda yol açan kararla ilişkilendirir. Laboratuvarın hata yanıtı `application/problem+json` ortam türünü kullanır. İstemci için kısa bir `code`, tanılama için `requestId` ve gerektiğinde alan hataları içerir. Beklenmedik hatalarda sunucu, iç ayrıntıları göstermeyen genel bir `500` yanıtı verir.

**Tablo 8.1 - Campus Hub sunucusunun HTTP sonuçları**

| Durum | Campus Hub'da ne zaman kullanılır? | İncelenecek kanıt |
| --- | --- | --- |
| 200 OK | Okuma başarılıdır. | Gövde etkinliği, listeyi veya sağlık yanıtını içerir. |
| 201 Created | Bir etkinlik kabul edilip kaydedilmiştir. | `Location` yeni etkinliğin adresini verir. |
| 400 Bad Request | JSON ayrıştırılamaz. | `invalid_json` ayrıştırma hatasını gösterir. |
| 404 Not Found | Rota veya seçilen etkinlik bulunamamıştır. | `route_not_found` ve `event_not_found` kodlarını karşılaştırın. |
| 405 Method Not Allowed | Yol bilinir, yöntem desteklenmez. | `Allow` desteklenen yöntemleri listeler. |
| 413 Content Too Large | Gövde bayt sınırını aşmıştır. | `body_too_large` boyut sınırına işaret eder. |
| 415 Unsupported Media Type | Gönderilen biçim veya kodlama desteklenmez. | İsteğin ortam türünü ve kodlamasını inceleyin. |
| 422 Unprocessable Content | Ayrıştırılan değer etkinlik kurallarına uymaz. | `errors` nesnesi reddedilen alanları gösterir. |
| 500 Internal Server Error | Beklenmedik hata işlemin tamamlanmasını engellemiştir. | Yanıttaki kimliği sunucu günlüğüyle eşleştirin. |

# 4. Arayüzü kaynaklar ve mesajlar üzerinden açıklayın

## 4.1 Rota seçmeden önce yöntemin anlamını düşünün

`/api/events` gibi bir koleksiyon adresi etkinlik kümesini gösterir. `/api/events/2` gibi bir öğe adresi ise tek bir etkinliği gösterir. Kaynaklar üzerinden kurulan bu düzen, Temsili Durum Aktarımı (Representational State Transfer, REST) yaklaşımının bir parçasıdır. Aynı kaynağın farklı temsilleri olabilir. Burada temsil biçimi JSON'dur. `GET` yönteminin amaçlanan işlevi okumak olduğu için yöntem güvenli (safe) sayılır. Ayrıca eşgüçlüdür (idempotent). Yani aynı isteğin birçok kez yapılmasının amaçlanan sunucu etkisi, tek isteğin etkisiyle aynıdır. Yine de günlük satırları eklenebilir ve okumalar arasında veri değişebilir. Bu örnekte `POST` işleyicisi, her geçerli isteği işlediğinde yeni bir etkinlik oluşturur. İki gönderim iki etkinlik oluşturabilir. Yanıt kaybolduğunda istemci, yazma işleminin başarısız olduğu sonucuna varamaz. İleride bazı yazma işlemlerinin güvenle nasıl yinelenebileceğini inceleyeceğiz.

## 4.2 OpenAPI bir arayüz tanımıdır

`labs/week-08/openapi.yaml` dosyasını açın. `paths` altında `/api/events` yoluna ait `post` işlemini bulun. `requestBody` alanı girdiyi tanımlar. `201` yanıtı, gövdenin şemasını ve `Location` başlığını belirtir. `components` altındaki yeniden kullanılabilir `Event` ve `Problem` şemaları, istemcinin ne alacağını açıklar. `$ref` alanını bu tanımlardan birine giden başvuru olarak okuyun. OpenAPI tanımları başvuru sayfaları, istemci kitaplıkları ve sözleşme testleri hazırlamakta kullanılabilir. Laboratuvarın dosyası uygulamanın davranışını tarif eder. Fiilî denetimleri Express ve `validateEvent` yürütür. Bir kural değiştiğinde uygulamayı, testleri ve sözleşmeyi birlikte güncelleyin.

# 5. Yönlendirmeli laboratuvar - kanıt zincirini kurun

## 5.1 Bir etkinliği okuyun ve bir etkinlik oluşturun

8091'de yeni başlatılmış bir Express süreciyle çalışmaya başlayın. **Network (Ağ)** sekmesi açıkken **Etkinlikleri listele** düğmesine basın. Satır sayısı fazlaysa Fetch veya XMLHttpRequest ile gönderilen istekleri gösteren **Fetch/XHR** filtresini seçin. Yeni `events` satırını açın. **Headers (Başlıklar)** bölümünde istek yöntemine ve durum koduna bakın. **Response (Yanıt)** bölümünde dizinin ilk öğesini bulun. Şekil 8.2'de panel `200` yanıtını almış ve `Web Studio` etkinliğini göstermektedir. Ağ sekmesinde aynı yanıtı panel yeniden biçimlendirmeden önce inceleyebilirsiniz.

<!-- media:server-list -->

Şimdi **Etkinlik oluştur** düğmesine basıp yöntemi `POST` olan yeni `events` satırını seçin. **Payload (Yük)** bölümünde tarayıcının gönderdiği başlığı ve dersliği bulun. **Response (Yanıt)** bölümünde sunucunun verdiği kayıt numarasına bakın. Yanıt başlıklarında `Location` değerini bulun. Şekil 8.3, yeni bir süreçteki ilk oluşturmada `201` durumunu ve `/api/events/2` yolunu gösterir. Bu adresin okunabildiğini doğrulamak için `http://127.0.0.1:8091/api/events/2` adresini açın. Birden fazla gönderim yaptıysanız kendi yanıtınızdaki yolu kullanın.

<!-- media:server-create -->

## 5.2 Reddedilen girdinin diziyi değiştirmediğini gösterin

Panele dönün. Etkinlikleri listeleyip numaralarını not edin. **Boş başlık gönder** düğmesine basın. İsteğin ve yanıtın gövdelerini karşılaştırın. Tarayıcı boşluklardan oluşan bir dizgi gönderir. Sunucu kenar boşluklarını çıkardıktan sonra etkinliği oluşturmayı reddeder. Şekil 8.4, `422` yanıtındaki alan hatasını gösterir. Etkinlikleri yeniden listeleyin. Aynı kayıt numaralarını görmelisiniz. Yalnızca hata koduna bakarak sunucunun değişiklik yapmadığını çıkaramayız. Bunu ikinci okuma isteği gösterir.

Durum satırında `Unprocessable Entity`, hata gövdesinde ve güncel HTTP standardında ise `Unprocessable Content` yazabilir. İki ifade de `422` durum koduna karşılık gelir. İstemci kodu karar verirken sayısal durum kodunu ve varsa hata gövdesindeki `code` alanını kullanmalıdır.

<!-- media:server-invalid -->

Yanıt başlıklarındaki `X-Request-Id` değerini kopyalayıp Express terminalinde aynı değeri bulun. İlgili günlük satırı rota kalıbını ve tamamlanan yanıtın durum kodunu içerir. Sunucuda ölçülen süre, yanıtın `finish` olayına kadar geçen süredir. Tarayıcının görüntüleme süresini ölçmez ve istemcinin bütün baytları aldığını doğrulamaz.

## 5.3 Gözlemleri otomatik testlerle tekrarlayın

İkinci terminalde `npm run test:week08` komutunu çalıştırın. Üç testin de geçmesi gerekir. Testler otomatik seçilen bağlantı noktalarında gerçek dinleyiciler açar, Node.js'in `fetch` işleviyle istek gönderir, durum kodlarını, başlıkları ve ayrıştırılan değerleri kontrol eder. Sonunda dinleyicileri kapatır. Beklenen sonuç üç başarılı, sıfır başarısız testtir. `api.test.mjs` dosyasında, tamamlanmamış JSON belgesini gönderen test ile doğrulayıcının kabul etmediği bir JSON dizgisi gönderen testi karşılaştırın. Beklenen her yanıtı onu üreten kodla eşleştirin. Geçerli oluşturma senaryosunda test, `Location` yolunu izler, dönen nesneyi karşılaştırır ve bağımsız kurulan bir uygulamanın yalnızca başlangıç kaydıyla açıldığını doğrular.

## 5.4 Okuma rotasını genişletin

Kendi Git dalınızda `GET /api/events` rotasına isteğe bağlı bir derslik süzgeci ekleyin. `room` parametresi yoksa mevcut yanıtı koruyun. İstemci `?room=Lab%20201` gönderirse `Lab 201` dersliğindeki etkinlikleri döndürün. Geçerli bir derslik adıyla eşleşen kayıt yoksa boş dizi döndürün. `room` tekrarlanmışsa, boşsa ya da değer dizgi değilse `400` hata yanıtı verin. Bu durumları test edin ve sorgu parametresini OpenAPI dosyasında belgeleyin. Gerekçeli laboratuvar yanıtında algoritmayı ve beklenen sonuçları bulabilirsiniz.

# 6. Eldeki kanıta en yakın aşamayı inceleyin

Tarayıcı bağlantı hatası gösteriyorsa başlangıç satırını bulun ve hem adresi hem bağlantı noktasını karşılaştırın. Bir HTTP `404` yanıtı görürseniz hangi sürecin cevap verdiğini ve hangi yolu istediğinizi kontrol edin. İstek doğru rotaya ulaşıp `415` alırsa giden isteğin ortam türünü inceleyin. `422` aldığınızda ayrıştırılmış alanları ve bunlara uygulanan düzenlemeleri kontrol edin. Tarayıcı yanıtı alıyor ancak arayüzde gösteremiyorsa Ağ sekmesindeki yanıtı panelle karşılaştırın ve istemci hatası için **Console (Konsol)** sekmesine bakın. Bunların her biri alışverişin ayrı bir aşamasıdır. Bir sonraki gözlemi seçerken Tablo 8.1'den yararlanın.

# 7. Alıştırmalar

1. Yerleşik sunucunun `/` yolunu açıp `404` alıyorsunuz. Dinleyici hakkında ne çıkarabilirsiniz? Çalışan rotayı nasıl bulursunuz?
2. `GET /health?source=lab`, `HEAD /health` ve `POST /health` isteklerinin durum kodlarını tahmin edin. Yanıt gövdelerindeki farkı açıklayın.
3. Express uygulamasında zincirin sonuna ait `404` işleyicisinin rotalardan önce kaydedildiğini varsayın. Geçerli bir rotaya gelen isteğin sonucunu tahmin edin ve sıralamayı düzeltin.
4. Ortam türü `text/plain` olan bir istek, `application/json` olarak bildirilen bozuk JSON ve yalnızca boşluk içeren başlığa sahip geçerli JSON için sonuçları karşılaştırın. Her durumda işleyicinin hangi aşamaları çalışır?
5. Birbirinin aynısı iki `GET` isteğiyle birbirinin aynısı iki geçerli `POST` isteğini karşılaştırın. Ağ sekmesinde iki gönderim de başarılı görünürken Campus Hub'da neden istenmeyen bir tekrar oluşabilir?
6. Bir arkadaşınız tarayıcıyı yenilediğinde yeni etkinliği gördüğü için etkinliğin sunucu yeniden başlatıldıktan sonra da kalacağını ileri sürüyor. Bu iki ömrü birbirinden ayıran bir gözlem tasarlayın.
7. OpenAPI dosyası `POST /api/events` için `201` bildirdiği hâlde bir yanıt testi `200` görüyor. Tutarsızlığın kaynağını nasıl bulur ve düzeltirsiniz?

# 8. Gerekçeli yanıtlar

1. Bir HTTP sunucusu bağlantıyı kabul edip yanıt üretmiştir. Kök yol, yerleşik örnekteki rotaların dışında kaldığı için `404` beklenir. Bağlantı noktasını kontrol edip `/health` yolunu açın. O noktada başka bir hizmet çalışıyorsa yanıt gövdesi ve başlangıç satırı uyuşmazlığı fark etmenize yardımcı olur.
2. Sorgu, yolu değiştirmediği için `GET` isteği sağlık bilgisini JSON gövdesinde ve `200` durumuyla döndürür. `HEAD` isteği de `200` ve başlık bilgisi alır, gövdesi boştur. `POST` tanınan bir yola desteklenmeyen bir yöntemle ulaşır. `405` yanıtı `Allow: GET, HEAD` başlığını ve bir hata gövdesini içerir.
3. Varsayılan işleyici, Express geçerli rotaya ulaşmadan yanıtı tamamlar. Eşleşen rotaları varsayılan işleyicinin üzerine taşıyın. Hata işleyicisini olağan ara katman işlevlerinden ve rotalardan sonra yerleştirin. Yalnızca veri hazırlayan bir ara katman işlevi, yanıtı tamamlamadan `next()` çağırır.
4. `text/plain` isteği ortam türü denetiminde `415` alır. Ortam türü kabul edilmişse bozuk JSON, ayrıştırma aşamasında `400` alır. Boşluklardan oluşan başlık ayrıştırmayı geçer, alan doğrulamasında `422` alır. Üç durumda da yeni kayıt eklenmez.
5. `GET`, kaynağın bir temsilini ister. `POST` işleyicisi kabul ettiği her istekte yeni etkinlik oluşturur ve yeni bir kimlik verir. Farklı `Location` değerleri taşıyan iki `201` yanıtı, iki isteğin de uygulandığını kanıtlar. Kullanıcının iki kez işlem yapması veya olağan bir yeniden deneme bu durumu doğurabilir. Düğmeyi geçici olarak kapatmak sorunun yalnızca bir bölümünü çözer.
6. İlk `201` yanıtındaki kayıt kimliğini yazın ve tarayıcıyı yeniledikten sonra o kaydı okuyun. Express sürecini durdurup yeniden başlatın ve aynı kaydı tekrar okuyun. Etkinlik yeniden oluşturulmadıysa bu kez `404` döner. Tarayıcı, sürecin belleğinde tutulan durumu istiyordu. Sayfayı yenilemek sunucu sürecini değiştirmedi.
7. Gerçek `POST` isteğini ve seçilen rotayı inceleyin. Ardından işleyicinin yanıtı nerede tamamladığına bakın. Amaç oluşturma ise ve etkinlik gerçekten kaydedilmişse `201` durumunu ve öğenin adresini gönderin. Testte ikisini de doğrulayın. İşlemin sözleşmesi değiştiyse yeni davranışı açıkça belirtin ve uygulamayı, sözleşmeyi ve testleri birbiriyle uyumlu hâle getirin.

## Gerekçeli laboratuvar yanıtı - derslik süzgeci

Koleksiyon işleyicisinin başında `req.query.room` değerini okuyun. Parametre yoksa ilk diziyi gönderin. Değer dizgi değilse veya `room.trim()` boşsa `problem(res, 400, "Bad Request", "invalid_room")` çağrısıyla yanıt verip dönün. Diğer durumlarda `events.filter((event) => event.room === room.trim())` sonucunu gönderin. Express, karşılaştırmadan önce `Lab%20201` değerini `Lab 201` olarak çözümler. Büyük ve küçük harfleri farklı kabul edin. Başlangıç etkinliği `?room=Lab%20201` ile eşleşir. `?room=Lab%20999` için `[]` döner. `?room=A&room=B` dizge yerine dizi olarak ayrıştırıldığı için `400` döner. OpenAPI'de koleksiyonun GET işlemi için `room` adlı isteğe bağlı sorgu parametresini ekleyin. Kenar boşluklarının temizlendiğini ve tam eşleşme yapıldığını açıklayın. `400` yanıtını da tanımlayın. Her otomatik test kendi başlangıç verisini kurmalı, sonuç önceki çalıştırmalara bağlı kalmamalıdır.

# 9. Kısa sınav

1. `POST /api/events` isteğini oluşturma işleviyle hangi bileşen eşleştirir? A. Tarayıcının adres çubuğu. B. Express yönlendiricisi. C. npm kilit dosyası.
2. Yeni oluşturulan etkinliğin adresini hangi yanıt bildirir? A. `Allow` başlığıyla `200`. B. Bir listeyle `405`. C. `Location` başlığıyla `201`.
3. Sunucu boş başlık içeren geçerli JSON alıyor. Hangisi doğrudur? A. Ayrıştırma başarılı olabilir, alan doğrulaması girdiyi reddedebilir. B. Ayrıştırıcı hata fırlatmak zorundadır. C. Başlık, bağlantı noktasını değiştirir.
4. İstek kimliği hangi amaca hizmet eder? A. Erişim izni verir. B. Yanıtı ilgili günlük kaydıyla eşleştirir. C. İkinci bir etkinliğin oluşturulmasını önler.

## Kısa sınavın gerekçeli yanıtları

1. **B.** Express, yönteme ve yola göre işleyiciyi seçer. Tarayıcı isteği gönderir. Kilit dosyası bağımlılık sürümlerini sabitler.
2. **C.** `201`, oluşturma işlemini bildirir. `Location`, öğenin adresini verir. `Allow`, izin verilen yöntemleri bildirir. `405`, kullanılan yöntemi reddeder.
3. **A.** JSON sözdiziminde boş dizgi geçerlidir. Campus Hub boş olmayan bir başlık ister. Bağlantı noktası, bağlantı adresinin bir parçasıdır.
4. **B.** İstemci ve sunucu, aynı alışverişi aynı kimlikle izleyebilir. Erişim denetimi ve yinelenen yazma işlemlerini önleme, ayrı uygulama kuralları gerektirir.

# 10. Oturum özeti, terimler ve öğretim notları

Sunucu süreci bir ağ adresine bağlandığında istekleri karşılamaya başlar. HTTP mesajları yöntem, hedef, başlıklar ve varsa gövdeyi taşır. Kod isteği yorumlar, uygulama durumunu okuyup okumayacağına veya değiştirip değiştirmeyeceğine karar verir ve yanıtı döndürür. Tablo 8.2 temel sorumlulukları adlandırır. Bu laboratuvarda etkinlikler süreç belleğindeki bir dizide tutulur. Sonraki oturumda etkinlik verilerini kalıcı bir ilişkisel depoya taşıyacağız.

**Tablo 8.2 - Bir sunucu isteğini izlemek için temel terimler**

| Terim | Bu oturumdaki anlamı |
| --- | --- |
| Dinleyici | Yapılandırılan adres ve bağlantı noktasında bağlantı kabul eden çalışan program. |
| Rota | Yöntem ve yola göre istek işleyicisi seçen kural. |
| Ara katman | İstek işleme zincirinde sırası belirli bir işlev. |
| Ayrıştırıcı | Baytları bir değere dönüştürmeye çalışan kod. |
| Doğrulayıcı | Ayrıştırılan değeri veri alanına ait kurallara göre denetleyen kod. |
| Temsil | Kaynağın mevcut veya önerilen durumunu ifade eden mesaj içeriği. |
| İstek kimliği | Yanıtı günlük kaydıyla eşleştirmek için kullanılan değer. |

## Öğretim elemanı rehberi

Express kurulumundan önce yerleşik dinleyiciye zaman ayırın. Öğrencilerden adresi ve bağlantı noktasını sabit tutup yalnızca yolu değiştirdiklerinde ne olacağını tahmin etmelerini isteyin. Panelde ilk `201` yanıtı geldikten sonra sınıfın bir yarısı kayıt adresine okuma isteği göndersin, diğer yarısı istek kimliğini günlük satırıyla eşleştirsin. Ardından `422` örneğini gösterip yeni kayıt eklenmediğini hangi kanıtla gösterebileceklerini sorun. Ağ sekmesini kullanmakta zorlanan öğrenciler yanıt panelinden ve terminaldeki testlerden yararlanabilir. Değerlendirmede istek yöntemi ve yoluyla birlikte yanıtın durum kodunu, başlıklarını ve uygulama durumuna etkisini doğrulayan bir gözlem isteyin.

## Temel kaynaklar ve ileri okuma

Teknik inceleme 17 Aralık 2026'da yapıldı. Denenen Express ve Node.js sürümleri, dersin paket kilit dosyasında ve `.nvmrc` dosyasında belirtilir.

- [Node.js HTTP belgeleri](https://nodejs.org/api/http.html) yerleşik istek ve yanıt nesnelerini ve sunucu yaşam döngüsünü açıklar.
- [Node.js olay döngüsü rehberi](https://nodejs.org/en/learn/asynchronous-work/dont-block-the-event-loop), istek başına yapılan işin neden sınırlı tutulması gerektiğini açıklar.
- [Express yönlendirme](https://expressjs.com/en/guide/routing/) ve [Express hata işleme](https://expressjs.com/en/guide/error-handling/) belgeleri rota eşleştirmesini ve hata işleyici zincirini açıklar.
- [Request for Comments 9110](https://www.rfc-editor.org/rfc/rfc9110.html) yöntemlerin anlamlarını, durum kodlarını, `Location` ve `Allow` başlıklarını tanımlar. [Request for Comments 9457](https://www.rfc-editor.org/rfc/rfc9457.html) hata yanıtı biçimini tanımlar.
- [OpenAPI 3.1.2](https://spec.openapis.org/oas/v3.1.2.html) işlem tanımlarını, parametreleri, şemaları ve yeniden kullanılabilir bileşenleri açıklar.
- [Helsinki Üniversitesi Full Stack Open, Bölüm 3](https://fullstackopen.com/en/part3/node_js_and_express/) kaynak temelli bir Express hizmetini ön yüze bağlamaya yönelik alıştırmalar sunar. [Harvard CS50 Web, 3. Hafta](https://cs50.harvard.edu/web/weeks/3/), Django'nun sunucu rotaları ve görünümleri üzerinden farklı bir çerçeveyi inceleme olanağı verir.
