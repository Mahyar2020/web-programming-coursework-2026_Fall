# Oturum 6 - Eşzamansız JavaScript ve Web API'leri

5. Bölüm, verileri önceden `model.js` içinde bulunan bir arayüzle sona erdi. Bu
düzen Belge Nesne Modelini (Document Object Model - DOM) öğrenirken yararlıydı;
ancak gerçek bir etkinlik listesi sayfadan bağımsız olarak değişir. Yeni
etkinlikler yayımlanır, kontenjanlar dolar ve bir hizmet yavaşlayabilir ya da
geçici olarak kullanılamayabilir. Tarayıcı, arayüzü dondurmadan güncel veriyi
istemeli; yanıtı yorumlamalı ve belirsizliği kullanıcıya açıkça göstermelidir.

Bu bölüm bütün yolu kurar. Önce gözlenebilir çalışma sırasını ve olay döngüsünü
açıklar; ardından promise yapıları, `async`/`await`, Fetch API, JavaScript Object
Notation (JSON), iptal, Kaynaklar Arası Kaynak Paylaşımı (Cross-Origin Resource
Sharing - CORS) ve tarayıcı depolamasını öğretir. Campus Hub örneği; yükleniyor,
boş, hata ve hazır durumları açıkça modellenen veri güdümlü bir uygulamaya dönüşür.

## Oturum haritası

Tablo 6.1, öğretim sırasını ve her aşamada incelenebilecek kanıtı gösterir.

**Tablo 6.1 - Oturum 6 öğrenme sırası ve incelenebilir kanıtlar**

| Aşama | Temel soru | Kanıt |
|---|---|---|
| çalışma sırası | Daha önce başlayan işlem neden daha sonra bitebilir? | sıra izi ve çağrı yığını |
| promise | Gelecekteki sonuç nasıl temsil edilir ve dönüştürülür? | durum şeması ve zincir sonucu |
| `async`/`await` | Ne askıya alınır, ne çalışmaya devam eder? | askıya alma izi ve dönen promise |
| Fetch ve JSON | Yanıt ağ ve veri sınırını nasıl geçer? | Network kaydı, durum, başlıklar ve veri |
| dayanıklılık | Arayüz belirsizliği ve hatayı nasıl gösterir? | yükleniyor, boş, hata ve hazır durumları |
| iptal | Artık gerekli olmayan işler nasıl durdurulur? | iptal edilen istek ve güncellik denetimi |
| CORS | Adres çubuğunda açılan URL neden betikten okunamayabilir? | origin karşılaştırması ve preflight |
| depolama | Bu tarayıcıda ve origin'de ne kalıcı olabilir? | Application paneli ve `storage` olayı |
| laboratuvar | Campus Hub özelliği açıklanıp sınanabilir mi? | tarayıcı çıktısı, testler ve Git commit'i |

## Ön koşullar

Bu oturumdan önce şunları yapabilmelisiniz:

- 4. Bölümdeki JavaScript çağrı ve çağrı yığını modelini izlemek;
- diziler, nesneler, işlevler, istisnalar, modüller, `Map` ve `Set` ile çalışmak;
- 1. Bölümdeki URL, origin, HTTP isteği ve HTTP yanıtını ayırt etmek;
- 5. Bölümde DOM seçmek, olay işlemek, durum tutmak ve çizim yapmak; ve
- depo kökünden npm komutu çalıştırıp Console ile Network panellerini incelemek.

## Öğrenme çıktıları

Bu oturum sonunda öğrenci:

1. eşzamanlı çalışmayı, task'ları, microtask'ları, çizim fırsatlarını ve çağrı
   yığını dışında yürüyen host işini ayırt edebilecek;
2. yaygın zamanlayıcı ve promise sıralarını tek bir FIFO kuyruğu varsaymadan
   öngörebilecek;
3. promise durumlarını, zincirlemeyi, reddin yayılmasını ve `finally` davranışını
   açıklayabilecek;
4. `async` işlevler yazıp bağımsız işlerin ardışık mı eşzamanlı mı başlaması
   gerektiğine karar verebilecek;
5. `fetch` ile kaynak isteyip `Response` durumunu ve başlıklarını denetleyecek,
   JSON'u çözecek ve ortaya çıkan değeri doğrulayabilecek;
6. aktarım, HTTP, temsil, veri sözleşmesi, uygulama ve iptal sonuçlarını
   sınıflandırabilecek;
7. `AbortController` ile eski işi iptal edip eski yanıtların yeni durumu ezmesini
   önleyebilecek;
8. same-origin politikası, CORS, preflight ve kimlik bilgisi sınırını açıklayacak;
9. bellek, `sessionStorage`, `localStorage` ve IndexedDB arasında güvenlik ve
   mahremiyet temelli seçim yapabilecek; ve
10. eşzamansız Campus Hub etkinlik yükleyicisini uygulayıp doğrulayabilecek.

---

# 1. Sayfayı dondurmadan beklemek

Kullanıcı **Etkinlikleri yeniden yükle** düğmesini seçtiğinde ağ 20 milisaniyede,
iki saniyede veya hiç yanıt vermeyebilir. JavaScript yanıt gelene kadar ana
çalışma yolunu bir döngüyle işgal ederse klavye girdisi, düğmeler ve çizim donar.
Beklemek yararlı hesaplama yapmak değildir.

Tarayıcı bu nedenle birçok host işlemini başlatır ve JavaScript'in devam etmesine
izin verir. İşlem anlamlı bir noktaya ulaştığında host, sonucu işleyecek
JavaScript'i planlar. Dil; işlev, promise ve job kavramlarını; tarayıcı ise
zamanlayıcı, ağ, kullanıcı olayı ve çizim API'lerini sağlar. Şekil 6.1 bu
sorumlulukların birlikte nasıl çalıştığını gösterir.

<!-- figure:async-event-loop -->

Şekil 6.1'deki kutular birlikte çalışır. Çağrı yığını aynı anda bir JavaScript
işini yürütür. Tarayıcı tesisleri JavaScript çerçevesini yığında tutmadan zamanı,
ağı veya kullanıcıyı bekleyebilir. Kuyruktaki iş, çalışan işlevin ortasında
JavaScript'i kesmez.

## 1.1 İlk sıralama izi

Bu modülü çalıştırmadan önce çıktıyı öngörün:

```js
console.log("A: script starts");
setTimeout(() => console.log("D: timer task"), 0);
Promise.resolve().then(() => console.log("C: promise microtask"));
console.log("B: script ends");
```

Belirli sıra şöyledir:

```text
A: script starts
B: script ends
C: promise microtask
D: timer task
```

`setTimeout(..., 0)` “şimdi çalıştır” anlamına gelmez. Host'tan, en az belirtilen
gecikmeden sonra bir task'ı uygun hâle getirmesini ister. Geçerli script biter,
promise reaction microtask denetim noktasında çalışır, ardından zamanlayıcı task'ı
seçilebilir.

## 1.2 Task, microtask ve çizim fırsatı

Tablo 6.2 pratik modeli verir. HTML Standardı daha ayrıntılıdır: tarayıcı farklı
task kaynaklarına bağlı birden çok task kuyruğuna sahip olabilir. Bu nedenle
“tek kuyruk” anlatımı tam algoritma değildir.

**Tablo 6.2 - Tarayıcı planlama kategorileri ve örnek kaynaklar**

| Kategori | Örnek kaynak | JavaScript ne zaman çalışır? |
|---|---|---|
| geçerli task | ilk script, tıklama işleyicisi | yığın boşalana kadar |
| microtask | promise reaction, `queueMicrotask` | sonraki normal task'tan önceki denetim noktasında |
| sonraki task | zamanlayıcı, kullanıcı ve ağ işi | geçerli task ve microtask'lar bittikten sonra seçildiğinde |
| çizim fırsatı | style, layout ve paint | uygun olay döngüsü dönüşleri arasında |
| paralel host işi | ağ ve dış sistem işi | geçerli yığın dışında; sonuç daha sonra iş planlar |

Microtask zinciri sürekli yeni microtask üretirse tarayıcı giriş ve çizime
geçemez. “Eşzamansız” sözcüğü otomatik olarak hızlı, paralel veya duyarlı
anlamına gelmez. Uzun eşzamanlı hesaplama ana iş parçacığını yine engeller.

## 1.3 Zamanlayıcı en erken süreyi belirtir

`setTimeout(callback, 1000)`, callback'in yaklaşık bir saniyeden önce uygun
olmamasını sağlar; daha geç çalışabilir. Geçen süre önemliyse hedef zamandan veya
`performance.now()` değerinden hesaplayın. Her tick'te sayıyı bir azaltmak gecikme
birikimine neden olur.

Ağ yanıtının gövdesini beklemek farklıdır. `await`, tarayıcının olay
döngüsünü değil, içinde bulunduğu işlevi askıya alır. Sürekli “yanıt
geldi mi?” diye soran bir döngü ise geri çağırma işlevinin de ihtiyaç
duyduğu çalışma yolunu işgal eder. 8.11'de gövde henüz tamamlanmamışken
**Gövdeyi tamamlat** veya **İsteği iptal et** düğmesine basabilirsiniz.
Bekleme sayfayı kilitlememiştir.

---

# 2. Promise gelecekteki sonucu temsil eder

Callback “bu işlevi sonra çağır” der. Promise ise gelecekteki sonucu temsil eden,
döndürülebilen, saklanabilen ve birleştirilebilen bir nesne sağlar.

Promise **pending** başlar; bir değerle **fulfilled** veya bir nedenle
**rejected** olur. Son iki durum settled durumlarıdır ve bir kez yerleşen promise
değişmez. Şekil 6.2, başka bir promise'i izlemeye karar vermiş resolved promise'in
hemen fulfilled olmak zorunda olmadığını da gösterir.

<!-- figure:promise-states -->

## 2.1 Tüketici çoğunlukla promise oluşturmaz

`fetch("./data/events.json")` zaten promise döndürür. Bunu yeniden `new Promise`
ile sarmalamak gereksiz hata yolları oluşturur. Promise constructor, gerçek bir
callback API'sini uyarlarken veya yeni bir eşzamansız temel tanımlarken gerekir.

## 2.2 Zincir sonuçları dönüştürür

`then` yeni bir promise döndürür. Callback normal değer döndürürse sonraki
promise o değerle fulfilled olur; promise döndürürse onun sonucunu izler; hata
fırlatırsa rejected olur. Blok gövdeli callback'te `response.json()` önünde
`return` unutulursa sonraki halka `undefined` alır.

```js
fetch("./data/events.json")
  .then(checkHttpStatus)
  .then((response) => response.json())
  .then(validateEvents)
  .then(renderEvents)
  .catch(renderFailure);
```

## 2.3 catch ve finally

`catch(handler)`, `then(undefined, handler)` ile eşdeğerdir. Catch yalnızca log
yazıp normal dönerse sonraki promise fulfilled olur. Hata hâlâ çağıranı
ilgilendiriyorsa yeniden fırlatın. `finally` temizlik içindir; sonuç parametresi
almaz ve normal biterse önceki değer ya da neden yoluna devam eder.

## 2.4 Bağımsız promise'leri birleştirmek

**Tablo 6.3 - Promise birleştiricileri ve karar kuralları**

| Yöntem | Ne zaman fulfilled olur? | Ne zaman rejected olur? | Kullanım sorusu |
|---|---|---|---|
| `Promise.all` | bütün girdiler başarılı olduğunda | ilk ret geldiğinde | Bütün sonuçlar zorunlu mu? |
| `Promise.allSettled` | bütün girdiler settled olduğunda | girdi reddi nedeniyle reddetmez | Her işlemin sonucu gerekli mi? |
| `Promise.any` | ilk başarıda | hepsi reddedildiğinde | Herhangi bir kaynak yeterli mi? |
| `Promise.race` | ilk settled sonuç başarıysa | ilk settled sonuç retse | İlk tamamlanan sonuç mu belirleyici? |

Bağımsız işleri önce başlatıp sonra `Promise.all` ile beklemek eşzamanlı ilerleme
sağlar. İkinci işlem birincinin kimliğine ihtiyaç duyuyorsa ardışık `await`
doğrudur.

Birleştiren yöntem işlemleri gözlemler, onları iptal etmez.
Etkinlik isteği önce başarısız olursa `Promise.all` reddedilir,
ancak duyuru isteği sürebilir. Artık gerekmiyorsa ona bir iptal
sinyali verin. Benzer biçimde bir isteği zamanlayıcıyla yarıştırmak
kaybeden isteği durdurmaz. Hangi sonucu kullanacağınızı ve hangi
işlemlerin sürmesi gerektiğini ayrı ayrı belirleyin.

## 2.5 İşlenmemiş rejection bir tanı kanıtıdır, kurtarma yöntemi değildir

Host denetim yaptığı sırada bir promise'e rejection işleyicisi bağlanmamışsa bu
sonuç *işlenmemiş rejection* sayılır. Tarayıcı durumu Console'da ve
`unhandledrejection` olayıyla bildirir. Bu olay merkezi telemetriye ve eksik hata
sahipliğini bulmaya yardımcı olur; ancak bir özelliğin olağan kurtarma yolu olmak
için çok geçtir:

```js
window.addEventListener("unhandledrejection", (event) => {
  console.error("İşlenmemiş eşzamansız hata", event.reason);
});
```

Console'u susturmak için gelişigüzel `preventDefault()` çağırmayın. Eksik
`await`, `return` veya `catch` ifadesini özelliğin sorumluluk sınırında düzeltin.
Sonucu beklenmeyecek bir işlemde bile politika açık olmalıdır; örneğin
`void sendTelemetry().catch(logTelemetryFailure)` hem sonucun kullanılmadığını
belgeler hem de hatayı gözlemler.

`Promise.withResolvers()`, dışarıdaki bir olayın promise'i sonuçlandırması
gereken daha seyrek durumlar için güncel bir yöntemdir ve `{ promise, resolve,
reject }` döndürür. Uygulama kodunun çoğu promise üretmek yerine API'lerin
döndürdüğü promise'leri tüketmelidir. Eski ortamlarla uyumluluk gerekiyorsa bu
yeni yöntemi kullanmadan önce projenin tarayıcı tabanını denetleyin.

---

# 3. async ve await promise modelini korur

`async` işlev her zaman promise döndürür. `return 42`, promise'i 42 ile fulfilled
eder; hata fırlatmak onu reddeder. `await`, çevreleyen async işlevi askıya alır;
bütün tarayıcıyı engellemez. Şekil 6.3 bu sınırı gösterir.

<!-- figure:async-await-suspension -->

```js
async function loadTitles() {
  const events = await fetchEvents();
  return events.map((event) => event.title);
}
```

## 3.1 Yapılandırılmış hata işleme

Bu işlev hatayı anlamlı biçimde giderecek veya çevirecekse `try`/`catch` kullanın;
her iki yolda gereken temizlik için `finally` kullanın. Geniş bir catch bütün
programlama hatalarını “ağ hatası” diye göstermemelidir.

Reddedilmeyi hangi blok ele alacaksa `await` o blokta yer almalıdır.
`try` içinde bir promise döndürmek, onu orada beklemekle aynı değildir.
Promise daha sonra reddedilirse, o blokta beklenmedikçe `catch` bunu
işlemez. Bu işlev hatayı başka bir anlama çevirecekse bilinçli olarak
`return await` kullanın. Hata sorumluluğu çağırana aitse promise'i
doğrudan döndürebilirsiniz.

## 3.2 Ardışık ve eşzamanlı başlangıç

700 ms ve 900 ms süren bağımsız iki isteği ardışık beklemek yaklaşık 1600 ms,
ikisini önce başlatmak yaklaşık 900 ms sürer. Bu yalnızca bağımsızlık varsa
doğrudur; performans gerçek veri bağımlılığını ortadan kaldırmaz.

## 3.3 Modül düzeyinde await

Top-level `await` modüllerde kullanılabilir, ancak içe aktaran modüller o
değerlendirmeyi bekler. Yaygın kullanılan bir modülde yavaş ağ isteği bütün
modül grafiğini geciktirebilir. Açık bir başlangıç işlevi yükleniyor ve hata
arayüzü için çoğu zaman daha anlaşılırdır.

---

# 4. Fetch HTTP sınırını geçer

Fetch API bir URL veya `Request` alır ve `Response` için promise döndürür. Durum
ve başlıklar geldiğinde Response oluşabilir; gövdeyi okumak ayrı bir eşzamansız
iştir. Şekil 6.4 sınırları ayırır.

<!-- figure:fetch-pipeline -->

```js
async function fetchEvents({ signal } = {}) {
  const response = await fetch("./data/events.json", {
    headers: { Accept: "application/json" },
    signal,
  });
  if (!response.ok) throw new Error(`HTTP ${response.status}`);
  const value = await response.json();
  return validateEvents(value);
}
```

## 4.1 Fulfilled fetch başarısız HTTP taşıyabilir

Fetch; çevrimdışı ağ, iptal veya CORS gibi kullanılabilir yanıt üretmeyen
durumlarda reddedilir. `404` ve `503` gibi HTTP yanıtlarında çoğunlukla fulfilled
olur. `response.ok`, 200-299 aralığını bildirir; her başarı tam olarak 200 değildir.

Başarılı her yanıtın gövdesine `json()` uygulamayın. Uç noktanın
sözleşmesi 204 ise işlemi gövde çözümlemeden tamamlayın. Boş gövdeyle
`[]` JSON değeri aynı şey değildir. İlkinde temsil yoktur,
ikincisinde boş bir koleksiyonun temsili vardır. Atölyede gövdeyi
tamamlatan denetim isteği 204, ayrı veri isteği boş listeyle 200 dönebilir.

## 4.2 Başlıklar temsili açıklar

`Content-Type`, gövdenin medya türünü açıklar. JSON beklerken HTML hata sayfası
gelirse medya türü denetimi sorunu ayrıştırmadan önce tanımlar.
`application/json; charset=utf-8` örneğinde noktalı virgülden öncesi
medya türüdür, sonrası parametredir. Karşılaştırmadan önce ilk parçayı
ayırın ve küçük harfe dönüştürün.

```js
const contentType = response.headers.get("content-type") ?? "";
const mediaType = contentType.split(";")[0].trim().toLowerCase();
if (mediaType !== "application/json") {
  throw new TypeError(`Expected JSON; received ${contentType || "unknown"}.`);
}
```

`application/problem+json` gibi bir türü de destekleyecekseniz bunu
sözleşmede açıkça belirtin. Başlık içinde rastgele bir alt dize aramak
aynı denetimi sağlamaz. Yanıt gövdesi bir akıştır ve normalde bir kez
tüketilir. İki tüketici gerçekten gerekiyorsa gövde okunmadan önce
`clone()` çağrılır. Büyük gövdede yavaş tüketici için veri birikebilir.

## 4.3 JSON metindir, sonra güvenilmeyen değerdir

JSON; string, number, boolean, `null`, array ve object taşır. `undefined`, işlev,
`BigInt`, `Map`, `Set`, sınıf davranışı ve döngüsel nesne grafiğini doğrudan
korumaz. `JSON.parse` sözdizimini kanıtlar; alanların iş kurallarına uygunluğunu
kanıtlamaz. Runtime veri sözleşmesini ayrıca doğrulayın ve JSON'u `eval` ile
çalıştırmayın.

Atölyedeki `{"events":"not an array"}` geçerli JSON metnidir, fakat
etkinlik listesi değildir. Sözdizimi bozuk bir gövde bu denetime
ulaşamaz. Sözleşme bir etkinlik dizisi istiyorsa hem diziyi hem de
öğelerini doğrulayın. Boş dizi iki denetimden de geçip anlamlı bir
sonuç verebilir.

## 4.4 İstek yöntemi, query, başlık ve gövde

Kullanıcı girdisini elle birleştirmek yerine `URL` ve `URLSearchParams` kullanın.
JSON gövdesini `JSON.stringify` ile üretip `Content-Type: application/json`
bildirin. İstemcinin düğmeyi gizlemesi veya yöntem seçmesi yetkilendirme değildir;
sunucu bu sınırları yeniden doğrular.

**Tablo 6.4 - Fetch nesneleri ve ayrı sorumlulukları**

| Nesne/değer | Sorumluluk | Kanıt |
|---|---|---|
| `URL` | yapılandırılmış adres ve query | Network'teki son adres |
| `Request` | method, URL, header, body, mode, credentials, signal | istek başlıkları |
| `Response` | status, header, body stream ve response type | yanıt kanıtı |
| ayrıştırılmış JSON | yanıt metninin JavaScript değeri | debugger değeri |
| doğrulanmış alan verisi | uygulama kurallarını sağlayan değer | test ve çizim |

## 4.5 Response gövdesi tek kullanımlık bir stream'dir

Durum ve başlıklar gövde tüketilmeden incelenebilir. `response.json()`,
`response.text()` veya başka bir gövde okuma yöntemi çağrıldığında response
stream'i tüketilir. Bundan sonra `response.bodyUsed` değeri `true` olur ve ikinci
okuma reddedilir. Gövdeyi loglayıp sonra yeniden parse etmeye çalışan geliştirici
bu sınırla sık karşılaşır.

```js
const response = await fetch("./data/events.json");
console.log(response.status, response.headers.get("content-type"));

const events = await response.json();
console.log(response.bodyUsed); // true
```

İki gerçek tüketici aynı küçük yanıta ihtiyaç duyuyorsa, iki tüketimden de önce
clone oluşturun:

```js
const response = await fetch("./data/events.json");
const auditCopy = response.clone();

const events = await response.json();
const auditText = await auditCopy.text();
```

Şekil 6.9, `clone()` ile oluşan iki dalı gösterir. Clone sınırsız ve ücretsiz
depolama sağlamaz; okunmayan veri yavaş tüketici için bellekte tutulabilir. Büyük
gövdelerde gelişigüzel clone yerine tek bir streaming hattı tasarlayın.

<!-- figure:fetch-body-lifecycle -->

Yanıt tek seferde gelse dahi iki ayrı promise vardır. İlki başlıkları
ve durumu okunabilen yanıtı verir. İkincisi gövdeyi tüketir.
Bağlantı gövde tamamlanmadan kesilirse ilki çoktan başarıya ulaşmışken
ikincisi reddedilebilir. Gövde tamamlandığı hâlde geçerli JSON değilse
çözümleme başka bir nedenle başarısız olur. Bu ayrımı 8.11'de gözlemleyin.

---

# 5. Hata tek bir sonuç değildir

“API çalışmadı” onarım için yeterli değildir. Şekil 6.5 ve Tablo 6.5, hata
sınırlarını sırayla ayırır.

<!-- figure:async-failure-boundaries -->

**Tablo 6.5 - Eşzamansız veri özelliği için hata sınıflandırması**

| Sınır | Örnek | Kanıt | Yaklaşım |
|---|---|---|---|
| istek oluşturma | geçersiz URL | Network kaydından önce exception | istemci kodunu düzelt |
| aktarım/politika | offline, DNS, TLS, CORS | rejected fetch, Console ve Network | kontrollü tekrar veya sunucu/politika onarımı |
| HTTP sonucu | 404, 429, 503 | non-ok `Response` | duruma özgü mesaj/politika |
| temsil | JSON yerine HTML | `Content-Type`, parse hatası | route/proxy sözleşmesini düzelt |
| veri sözleşmesi | zorunlu alan eksik | validator hatası | veriyi reddet, üreticiyi düzelt |
| uygulama kuralı | etkinlik dolu | geçerli veri ve alan sonucu | sonucu açıkla |
| iptal | istek bilerek durduruldu | `AbortError` veya signal reason | çoğunlukla hata duyurma |

## 5.1 Yükleniyor, boş, hata, hazır ve eski veri

Arayüz; idle, loading, empty, error, ready ve gerekiyorsa stale durumlarını açıkça
modellemelidir. Empty başarılı biçimde sıfır sonuç öğrenmektir; error sonucu
bilememektir. Eski veri gösteriliyorsa son güncellenme zamanı ve tazelik durumu
açıklanmalıdır.

## 5.2 İptal artık gerekmeyen işi durdurur

`AbortController` bir signal yönetir. Signal'i destekleyen işleme verin ve sonuç
eskidiğinde `abort()` çağırın. İptal işbirlikçidir; sunucuda gerçekleşmiş bir
değişikliği geri almaz.

Aynı sinyal, `fetch()` başarıyla sonuçlandıktan sonra da gövde
tüketimini durdurabilir. İptal, HTTP 200'ün alınmış olduğu gerçeğini
değiştirmez. Bekleyen gövde okuması reddedilir. Bu yolu “bozuk JSON”
diye sınıflandırmayın. Çözümleme tamamlanmamıştır.

## 5.3 Eski yanıt yarışını önlemek

A isteği başlar, B daha sonra başlayıp önce biter, ardından A gelirse eski A yeni
B'yi ezebilir. Şekil 6.6 iki savunmayı gösterir: eski isteği iptal etmek ve
monoton istek numarasını durum yazmadan önce karşılaştırmak.

<!-- figure:async-cancellation-race -->

Sonucun yanı sıra hata ve temizlik yollarında da isteğin hâlâ
güncel olup olmadığını denetleyin. B başlatıldıktan sonra A'nın
geciken `catch` bloğu B'nin üstüne hata yazmamalı ve `finally`
bloğu B'ye ait denetimleri yeniden etkinleştirmemelidir. Her
isteğin denetleyicisini ve kimliğini ayrı saklayın. Ekranda bir
değişiklik yapmadan önce, ilgili `await` sonrasında kimliği karşılaştırın.

## 5.4 Yalnızca politikayla tekrar deneyin

Tekrar; güvenli/idempotent işlem, geçici hata, `Retry-After`, deneme sınırı, toplam
zaman bütçesi ve iptal kuralı gerektirir. Üstel geri çekilme örneği şöyledir:

```text
hamGecikme = min(tavan, taban * 2^deneme)
gercekGecikme = hamGecikme * 0.5 ile 1.0 arasında rastgele değer
```

Jitter, çok sayıda istemcinin aynı anda tekrar denemesini azaltır.

## 5.5 İptal nedenlerini bilinçli biçimde birleştirin

Bir işlem birkaç nedenle gereksiz hâle gelebilir: kullanıcı daha yeni bir istek
başlatabilir, görünümden ayrılabilir, İptal düğmesine basabilir veya ürünün zaman
sınırı aşılabilir. Güncel tarayıcılar bu politikaları birleştirmek için
`AbortSignal.timeout(milliseconds)` ve `AbortSignal.any(signals)` sağlar:

```js
const viewController = new AbortController();
const signal = AbortSignal.any([
  viewController.signal,
  AbortSignal.timeout(5000),
]);

await fetch("./data/events.json", { signal });
```

Signal; `aborted` ve `reason` bilgilerini taşır. `throwIfAborted()` bilinçli bir
kontrol noktasında aynı nedeni fırlatır. “Kullanıcı isteği yenisiyle değiştirdi”
ile “hizmet beş saniyeyi aştı” farklı log ve mesaj gerektirebilir; bu nedenle
nedeni koruyun. Timeout bir ürün politikasıdır, sunucunun kapalı olduğunun kanıtı
değildir. Genel iptal davranışı promise'e değil, promise'in temsil ettiği API'ye
aittir.

## 5.6 Yüklenme durumu yalnız görünür değil, algılanabilir olmalıdır

Metinsiz spinner ekran okuyucu kullanan kişi için anlamsız olabilir; az gören
veya dikkati bölünen kullanıcı tarafından da fark edilmeyebilir. Campus Hub kısa
duyurular için status öğesini kullanır ve güncellenen sonuç bölgesini geçerli
istek beklerken busy olarak işaretler. İlgili değişiklikler başlamadan önce
`aria-busy="true"`, bölge tek ve tutarlı bir durumu temsil ettiğinde
`aria-busy="false"` ayarlayın.

```js
eventList.setAttribute("aria-busy", String(state.phase === "loading"));
status.textContent = state.phase === "loading"
  ? "Güncel etkinlikler yükleniyor..."
  : `${state.events.length} etkinlik yüklendi.`;
```

Şekil 6.10, bir isteği kullanıcı tarafından algılanabilir durumlar boyunca
izler. Aynı istek sürerken Yenile düğmesini devre dışı bırakmak yinelenen işi
önler; ilgisiz gezinme kullanılabilir kalmalıdır. Her yenilemede klavye odağını
taşımayın; işlem gerçekten bağlamı değiştirmiyorsa sonucu duyurun ve kullanıcının
yerini koruyun.

<!-- figure:accessible-async-state -->

---

# 6. Same-origin politikası ve CORS

Origin; scheme, host ve port birleşimidir. Tarayıcı betikleri normalde başka
origin yanıtlarını okuyamaz. CORS, sunucunun seçili origin'lere yanıtı okuma izni
verdiği HTTP başlık protokolüdür; kimlik doğrulama sistemi değildir.

Şekil 6.7, same-origin yolunu ve `OPTIONS` preflight gerektiren cross-origin
yolunu karşılaştırır.

<!-- figure:cors-preflight -->

## 6.1 İzni yanıtlayan sunucu verir

İstemci JavaScript'i eksik `Access-Control-Allow-Origin` başlığını onaramaz.
Tarayıcı güvenliğini kapatan eklentiler normal çözüm değildir. `mode: "no-cors"`
okunabilir JSON üretmez; status'u 0 olan opaque yanıtın gövdesi betiğe kapalıdır.

## 6.2 Kimlik bilgileri dar bir sözleşme ister

Cross-origin istek varsayılan olarak kimlik bilgisi göndermez.
`credentials: "include"` kullanıldığında sunucu wildcard yerine tam origin ve
`Access-Control-Allow-Credentials: true` döndürmelidir. Cookie ve `SameSite`
kuralları yine geçerlidir.

Ağ panelinin gördüğü ile sayfadaki kodun okuyabildiği aynı değildir.
Geliştirici Araçları, betiğe açılmayan bir yanıtı gösterebilir.
Betikteki genel bir Fetch hatası da sunucunun isteği hiç almadığını
kanıtlamaz. Yönettiğiniz bir hizmette Ağ satırını, Konsol tanısını
ve sunucu kayıtlarını karşılaştırın. Konsolda ağ hatası yazıyor
diye kaynak politikasını genişletmeyin.

## 6.3 Preflight iş isteği değildir

Preflight, yönteme ve istek başlıklarına izin olup olmadığını sorar. Etkinlik
oluşturmamalı veya ödeme yapmamalıdır. Network'te hem `OPTIONS` hem gerçek isteği
inceleyin.

## 6.4 “Basit istek” kesin bir protokol sınıfıdır

Cross-origin istek ancak CORS safelist koşullarını karşılarsa preflight olmadan
ilerler: safelisted yöntemlerden (`GET`, `HEAD` veya `POST`) birini kullanmalı,
yalnız safelisted istek başlıklarını taşımalı ve `Content-Type` uygulama
tarafından yazılıyorsa safelisted medya türlerinden biri seçilmelidir.
`Authorization` eklemek, `PUT` kullanmak veya `application/json` göndermek
genellikle preflight yolunu açar. “Basit” sözcüğü güvenli, kimliği doğrulanmış
veya zararsız anlamına gelmez.

JavaScript'in safelisted olmayan bir response başlığını okuyabilmesi için
sunucunun `Access-Control-Expose-Headers` döndürmesi gerekebilir. Network
panelinde görünen her başlık `response.headers` üzerinden otomatik olarak
okunamaz. Rastgele seçenek değiştirmek yerine sayfa origin'ini, hedef origin'i,
yöntemi, uygulamanın eklediği istek başlıklarını, credentials modunu, preflight
yanıtını ve gerçek yanıtı birlikte kaydedin.

---

# 7. Tarayıcı depolaması yerel, kapsamlı ve güvenilmeyendir

Şekil 6.8, bu bölümdeki yaşam sürelerini ve kapsamları karşılaştırır.

<!-- figure:browser-storage-scopes -->

**Tablo 6.6 - Tarayıcı tarafı depolama seçimi**

| Mekanizma | Süre ve kapsam | Arayüz | Uygun örnek |
|---|---|---|---|
| bellek | geçerli sayfa çalışması | JavaScript değerleri | geçerli istek ve filtre |
| `sessionStorage` | origin ve tek sekme oturumu | eşzamanlı string anahtar/değer | sekmeye özgü form ilerlemesi |
| `localStorage` | origin; politikaya bağlı kalıcı | eşzamanlı string anahtar/değer | küçük, hassas olmayan tercih |
| IndexedDB | origin; yapılandırılmış kalıcı kayıtlar | eşzamansız transaction ve sorgu | büyük çevrimdışı veri |

## 7.1 Web Storage string saklar

Yapılandırılmış değeri `JSON.stringify`, okunan metni `JSON.parse` ile işleyin.
Depolama engellenebilir, dolabilir, bozulabilir veya kullanıcı tarafından
değiştirilebilir. Okunan şekli doğrulayın. API eşzamanlıdır; büyük ve sık işlemler
ana iş parçacığını engeller.

Hata sınırı `getItem()` veya `setItem()` çağrısından önce başlar.
Tarayıcı bu belgeye depolama izni vermiyorsa `window.localStorage`
öğesine erişmek bile hata oluşturabilir. Yalnızca `setItem()`
hatasını yakalayan bir yardımcı, kendisine verilen bağımsız
değişken hesaplanırken oluşan hatayı yakalayamaz. Depolama nesnesine
korumalı işlemin içinde erişin. Bellekte çalışan geçici seçeneği
kullanıcıya açıkça belirtin.

## 7.2 storage olayı diğer belgeleri eşgüdümler

Bir same-origin belge Web Storage'ı değiştirince diğer ilgili belgeler `storage`
olayı alabilir. Yazmayı yapan belge kendi yazısı için bu olayı almaz; kendi
durumunu doğrudan günceller.

## 7.3 Depolama sır kasası veya yetki kaynağı değildir

Web Storage'a parola, özel anahtar, uzun ömürlü bearer token veya yetki koymayın.
Kaydedilen etkinlik kimliği yalnızca bu tarayıcının tercihidir; rezervasyon
değildir. Veri minimizasyonu, amaç, saklama süresi ve silme seçeneği mahremiyet
tasarımının parçasıdır.

## 7.4 IndexedDB zihinsel modelde yer alır

IndexedDB yapılandırılmış kayıtları, index ve transaction'larla eşzamansız
saklar. Bu bölüm seçimi tanıtır; service worker ve offline-first tasarım 23.
Bölümdedir. Tarayıcı verisi tek profile ait olduğu için PostgreSQL'in yerini
almaz.

## 7.5 Kota, silinme ve partitioning “kalıcı” sözünü zayıflatır

Tarayıcı tarafından yönetilen depolama varsayılan olarak best effort'tur.
Kullanıcı veriyi silebilir; private browsing veriyi genellikle özel oturumun
sonunda kaldırır; depolama baskısı eviction'a yol açabilir; mahremiyet savunmaları
iframe içindeki üçüncü taraf origin'i ayrı partition'a ayırabilir. Kesin kotalar
tarayıcıya ve aygıta göre değiştiği için uygulama tek ezberlenmiş sayıya
dayanmamalıdır.

`navigator.storage.estimate()` yaklaşık kullanım ve kota döndürür. Sıkıştırma,
deduplication ve fingerprinting'i azaltma önlemleri nedeniyle bu sayılar bilerek
kesin değildir.

```js
if (navigator.storage?.estimate) {
  const { usage = 0, quota = 0 } = await navigator.storage.estimate();
  console.log(`Yaklaşık ${usage} / ${quota} bayt kullanılıyor.`);
}
```

Yazma işlemleri `QuotaExceededError` fırlatabilir; storage adapter bu nedenle
`try`/`catch` ve özelliğe uygun bir geri dönüş davranışı içermelidir. Şekil 6.11
dört bağımsız gerçeği ayırır: kapsam veriyi kimin görebileceğini, kota ne kadar
saklanabileceğini, retention tarayıcının veriyi silip silemeyeceğini, authority
ise veriye güvenilip güvenilemeyeceğini belirler. Kalıcılık diğer üçünü garanti
etmez.

<!-- figure:storage-reliability-boundaries -->

---

# 8. Yönlendirmeli laboratuvar: canlı Campus Hub etkinlikleri

Laboratuvar 5. Bölümdeki gezgini geliştirir. HTML kabuğu önce gelir; `app.js`
`data/events.json` ister; `api.js` ağ ve veri sözleşmesini uygular; `storage.js`
kaydedilen kimlikleri korur. Şekil 6.12 test edilmiş hazır durumu gösterir.

<!-- media:week-06-browser-output -->

## 8.1 Depo kökünden başlayın

```powershell
Get-Item package.json
npm run serve:week06:starter
```

Sunucu terminalini açık bırakıp `http://localhost:8000/` adresini açın.

## 8.2 Uygulamadan önce isteği inceleyin

Network panelinde `events.json` satırının URL, status, `Content-Type`, response ve
initiator alanlarını kaydedin. Bu statik öğretim sunucusunun JSON sunduğunu
kanıtlar; onu üretim API'sine dönüştürmez.

## 8.3 API sınırını tamamlayın

`api.js` içinde dizi ve kayıt şeklini doğrulayın; `fetchImpl` çağrısına `Accept`
ve signal verin; non-ok HTTP için `HttpError` fırlatın; JSON medya türünü denetleyin;
gövdeyi bir kez çözün ve veriyi doğrulayın; üstel jitter gecikmesini hesaplayın.

## 8.4 Depolama davranışını tamamlayın

JSON'u `try`/`catch` içinde okuyun, string dizisi şartını uygulayın ve `Set`
döndürün. Set'i JSON dizisi olarak yazın. `toggleSaved` girdiyi değiştirmeden yeni
Set döndürmelidir.

## 8.5 Dört gözlenebilir sonucu çizin

`app.js` içinde yükleniyor, hata, boş ve hazır durumlarını ayrı çizin. Yüklenmeyi
açıklamasız eski içerikle, boş sonucu hatayla karıştırmayın.

## 8.6 İptal ve eski sonuç koruması ekleyin

Her yüklemeden önce önceki controller'ı iptal edin ve `requestNumber` değerini
artırın. Sonucu yazmadan önce yakalanan numaranın hâlâ güncel olduğunu doğrulayın.
`AbortError` beklenen iptaldir.

## 8.7 Kaydedilen durum ve diğer sekmeler

Kaydetme tıklamasını listeden devredin, yeni Set'i depolayın, tekrar çizin ve
odağı yenilenen düğmeye döndürün. İkinci sekmede güncelleme için `storage` olayını
işleyin. Bölüm 8.12, iki sekme de aynı anahtara liste yazdığında bildirimin
hangi bilgileri verdiğini gösterir.

## 8.8 Test ve kanıt

```text
npm run test:week06
```

Son satır şu olmalıdır:

```text
Week 6 asynchronous JavaScript, Fetch, storage, and resilience checks passed.
```

Network'te 200 JSON yanıtını, dört kartı, tekrarsız reload'u, kalıcı kaydı, iki
sekme eşgüdümünü ve klavye odağını doğrulayın. URL'yi geçici olarak eksik JSON ve
`index.html` yaparak HTTP ile medya türü hatalarını gözleyin; sonra doğru URL'yi
geri yükleyin.

## 8.9 Referans çözümle karşılaştırın

```text
npm run serve:week06:solution
```

Her farkı planlama, HTTP, veri şekli, iptal, arayüz durumu, depolama veya
erişilebilirlik sözleşmesiyle açıklayın. Ardından çalışmanızı commit edip push edin.

## 8.10 Dayanıklılık ve kanıt laboratuvarını tamamlayın

İlk laboratuvar özelliği kurar. İkinci laboratuvar, yalnız happy path'e
dayanmadan sınırları açıklayıp test edip edemediğinizi araştırır.
`labs/week-06/advanced-lab-tr.md` dosyasını açın ve sekiz istasyonu tamamlayın:

1. çalıştırmadan önce task/microtask sırasını tahmin edin;
2. dört promise birleştiricisini karşılaştırın;
3. işlenmemiş rejection'ı gözleyip onarın;
4. response gövdesinin tek kullanımlık olduğunu ve clone'un önce alınması
   gerektiğini kanıtlayın;
5. timeout, yerine yenisini koyma ve açık iptal nedenlerini ayırın;
6. Network kanıtından CORS preflight belgesi çıkarın;
7. `aria-busy`, status duyurusu ve korunmuş klavye odağını doğrulayın; ve
8. sayfayı kaybetmeden bozuk veri ve kota hatası yollarını zorlayın.

Her istasyon için tahmin, gözlenen kanıt, açıklama ve onarım kaydedin. Referans
tartışması `labs/solutions/week-06/advanced-lab-answers-tr.md` dosyasındadır; kendi
kanıtınızı koruduktan sonra okuyun.

---

## 8.11 Yanıt atölyesi - Başlıkları, gövdeyi ve kullanılabilir sonucu ayırın

Campus Hub isteğinin Ağ panelinde HTTP 200 görünüyor, ancak etkinlik
kartı ekrana gelmedi. Sunucunun kullanılabilir bir etkinlik gönderdiğini
söylemek için henüz erken. Gövde hâlâ geliyor olabilir. Gelen metin
JSON olmayabilir veya uç noktanın vaat ettiği veriyi içermeyebilir.
Şekil 6.13 bu kararları gösterir. Atölyede dış hizmet kullanmadan
ve ağın hızını tahmin etmeden her aşamayı ayrı ayrı göreceksiniz.

<!-- figure:response-workshop-gate -->

### Adım 1 - Yerel sunucuyu başlatıp iki isteği inceleyin

Visual Studio Code'da **File > Open Folder** ile `package.json`
ve `labs` içeren ders klasörünü açın. **Terminal > New Terminal**
ile bir terminal açın ve şu komutları yazın.

```text
dir package.json
npm run serve:response-workshop
```

İlk komut klasörü doğrular. İkincisi
`labs/week-06-response/server.mjs` dosyasındaki yerel sunucuyu başlatır.
`Open http://127.0.0.1:8086/` satırını gördüğünüzde terminali açık bırakın.
Tarayıcının adres çubuğuna `http://127.0.0.1:8086/tr.html` yazın.
**English** ile İngilizce sayfaya geçebilirsiniz. 8086 başka bir hizmet
tarafından kullanılıyorsa `node labs/week-06-response/server.mjs 8186`
komutunu çalıştırıp `http://127.0.0.1:8186/tr.html` adresini açın.

**F12** veya **Ctrl+Shift+I** ile Geliştirici Araçları'nı açın.
**Network** (Ağ) panelinde kaydı açıp eski girdileri temizleyin ve
**Fetch/XHR** süzgecini seçin. Bu süzgeç yoksa **All** görünümünde
`events?run=` satırını arayın. Tarayıcı veriyi almak için
`GET /api/events` gönderir. **Gövdeyi tamamlat**, aynı çalışma
kimliğiyle ayrı bir `POST /api/release` isteği gönderir.
İkinci istek öğretim amaçlıdır. Üretim ortamındaki etkinlik uç
noktasının bir parçası değildir.

### Adım 2 - Bekleyen gövdeyi gözlemleyip tamamlatın

**Geçerli etkinlik** seçiliyken **İsteği başlat** düğmesine basın.
Sunucu 200 durumunu, başlıkları ve bitmemiş JSON nesnesinin başlangıç
baytlarını gönderir. İstemci izinde önce durum görünür, sonra gövde
okuması başlar. Etkinlik henüz gösterilemez. İsteğin **Headers**
ve **Timing** panellerine bakın. Aktarım sürerken durum kodunu
görebilirsiniz. Sunucu, kaynakları boş yere açık tutmamak için
90 saniye boyunca tamamlatılmayan isteği kapatır.

`lifecycle.js` dosyasında iki ayrı `await` bulun. Bu örnek
sorumluluklarını ayırır. Çalışan dosyada JSON çözümlemesinden önce
durum kodu ve medya türü de denetlenir.

```js
const response = await fetch(url, { signal });
// Durum kodu ve başlıklarıyla yanıt artık okunabilir.
const data = await response.json();
// Ancak bu noktada gövdenin tamamı çözümlenmiştir.
```

**Gövdeyi tamamlat** düğmesine basın. Denetim isteği gövdesiz
204 döner. Veri isteği aynı 200 yanıtıdır, ancak şimdi gövdesi
tamamlanır. İz, çözümlemeden doğrulamaya ilerler. Otomatik
testte gözlenen aşamaları karşılaştırın.

```text
Tamamlatmadan önce  headers → waiting
Tamamlatınca        headers → waiting → decoded
Doğrulanan kayıt    { id: "wc-01", title: "Web Studio" }
```

### Adım 3 - Başlıklardan sonra iptal edin, ardından isteği değiştirin

Yeni bir geçerli istek başlatın. Gövde beklerken bu kez
**Gövdeyi tamamlat** yerine **İsteği iptal et** düğmesine basın.
İzde alınmış olan HTTP 200 kalır ve ardından iptal görünür.
Çözümlenmiş etkinlik görünmemelidir. Tarayıcı sürümleri Ağ satırını
farklı biçimlerde etiketleyebilir. Değişmeyen kanıt, programın yanıtı
almış olmasına rağmen kullanılabilir bir sonuç göstermemesidir.

Geçerli örneği yeniden başlatın. Gövdeyi beklerken **HTTP 503**
seçin ve yeni istek başlatın. `app.js` dosyasındaki iki ayrı
istek kimliğini izleyin. Eski isteğin iptali yeni isteğin izini
bozmamalı ve ona ait denetimleri etkinleştirmemelidir. Başarı,
hata ve temizlik yollarındaki kimlik karşılaştırmalarına bakın.

### Adım 4 - İlk başarısız aşamayı bulun

**HTTP 503**, **HTTP 200, HTML gövdesi**, **Geçersiz JSON
sözdizimi**, **Geçerli JSON, yanlış veri yapısı** ve **Geçerli
boş liste** örneklerini deneyin. Gövdeyi bekleyen her örnekte
**Gövdeyi tamamlat** düğmesine basın. Durumu, gövde okumasının
başlayıp başlamadığını, çözümlemenin bitip bitmediğini ve sayfanın
sonucunu kaydedin.

- **503**, durum kodu denetiminde durur. Yeniden denemeden
   önce `Retry-After` başlığını inceleyin.
- **HTML içeren 200**, durum denetiminden geçer ancak medya
   türü denetiminde durur. JSON okumayı denemek sorunu gereksiz
   yere sonraki aşamaya taşır.
- **Geçersiz sözdizimi** gövdenin okunmasına ulaşır ama
   çözümleme bitmez. Çizim kodunu değil, yanıt biçimini düzeltin.
- **Yanlış veri yapısı** çözümlenir, fakat doğrulamadan geçmez.
   `events` içindeki geçerli bir JSON dizesi dizi sözleşmesini sağlamaz.
- **Geçerli boş liste** tüm denetimlerden geçer. Yeniden deneme
   hatası yerine boş sonuç durumunu gösterin.

Ders klasöründe ikinci bir terminal açıp şu komutu çalıştırın.

```text
npm run test:response-workshop
```

Dört testin de geçtiğini görmelisiniz. İlk test gövde okumasına
kadar bekler, sonucun henüz oluşmadığını doğrular, gövdeyi
tamamlatır ve gelen değeri sınar. Rastgele bir süre beklemez.
Diğer testler başlıklardan sonra iptali, durum kodunu, temsili,
sözdizimini, veri yapısını ve boş sonucu sınar.
[Yanıt atölyesi dosyaları](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall/tree/main/labs/week-06-response)
deneyi yeniden yapmanızı sağlar.

**Öğretim önerisi.** Önce sözdizimi bozuk bir gövdede, ardından
yapısı yanlış ama geçerli bir JSON gövdesinde son tamamlanan
aşamayı sorun. Öğrenciler hata iletisinden tahmin yürütmek yerine
bu iki durumu ayıran kanıtı göstersinler.

## 8.12 İki sekmeli depolama atölyesi - Üzerine yazılan kaydı izleyin

Campus Hub'ı iki sekmede açın. Her sekmenin kendi JavaScript belleği
vardır, ancak ikisi de aynı `localStorage` kaydını okuyabilir. B
sekmesinin boş kayıt listesini bir değişkene kopyaladığını düşünün.
Önce A sekmesinde Robotics etkinliğini kaydedin. Ardından B sekmesinde
önceki kopyayı kullanarak Web Workshop'u kaydedin. B, elde ettiği
dizinin tamamını depolamaya yazarsa A'nın kaydı kaybolur. İki tıklama
da başarıyla işlendi. İkinci yazma, ortak anahtarın bütün değerini
eski verilerden oluşturulan bir listeyle değiştirdi.

### Bir anahtarın iki sekmedeki değişimini izleyin

Şekil 6.14 iki yazmayı sırasıyla gösterir. Başlangıçta atölye anahtarı
depolamada yoktur. B sekmesi, anahtarın yokluğunu bellekte boş bir
diziyle temsil eder. A, `["robotics"]` dizesini yazar. Tarayıcı,
B'ye iletmek üzere bir `storage` olayını kuyruğa alır. B güncel listeyi
yeniden okuyabilir ve eski kopyayı ayrı tutabilir. Atölyedeki düğme
`"web"` değerini bu kopyaya ekler ve listenin tamamını `["web"]`
olarak yazar. A'nın aldığı olayda eski değer Robotics, yeni değer
ise Web Workshop kimliğini içerir. Eski kopya, önceki durumu doğru
biçimde gösterir. Sorun, kodun yeni yazmayı bu eski durumdan yola
çıkarak yapmasıyla oluşur.

<!-- figure:two-tab-storage-flow -->

Tarayıcı profilinde depolamaya izin verildiğinde aynı kökendeki
sekmeler bu `localStorage` alanını paylaşabilir. Adreslerin şeması,
ana makine adı ve bağlantı noktası aynı olmalıdır. `tab=A` veya
`tab=B` sorgu parametresi sekmeye bir etiket verirken kökeni
korur. Yazmayı yapan sekme, `setItem()` başarılı olduğunda kendi
görünümünü günceller. Alanı paylaşan diğer belgeler olayı eşzamansız
olarak alır. Dinleyici önce `event.storageArea` ve `event.key`
değerlerini denetler. Atölye, gözlem için `oldValue` ve `newValue`
değerlerini gösterir, ardından anahtarı yeniden okur. Dinleyici
çalışana kadar arada başka bir yazma gerçekleşmiş olabilir.

Anahtar yeni oluşturulduysa `oldValue` değeri `null` olur.
`removeItem()` ile silindiğinde `newValue` değeri `null` olurken
`key` alanı silinen anahtarı göstermeyi sürdürür. `clear()` ile
depolama alanı temizlendiğinde `key === null` olur. Atölye yalnızca
kendi anahtarını siler. Böylece aynı kökendeki diğer örneklerin
verileri korunur. Aynı dize tekrar yazılırsa değer değişmediği için
yeni bildirim oluşmaz. [MDN storage olayı başvurusu](https://developer.mozilla.org/en-US/docs/Web/API/Window/storage_event)

### Değişikliği yeniden okunan listeye uygulayın

`labs/week-06-storage-tabs/views.js` dosyasındaki güncel liste
düğmesi, tıklama anında depolamadaki ortak listeyi kullanır.
Kopyadan kaydeden düğme, `readSaved()` çağrısı yerine daha önce
tuttuğu diziyi verir.

```javascript
save("web", readSaved(),
  tr ? "Web, güncel listeden kaydedildi." : "Saved Web from a fresh read.");
```

`readSaved()` dizeyi okur ve çözümlemeden elde edilen diziyi
doğrular. `save()` kimliği diziye ekler, yinelenen kimlikleri
`Set` ile ayıklar, sonra listeyi dizeye dönüştürüp yazar. Yazma
başarılı olursa sekme kendi görünümünü günceller. Olayı alan
sekme depolamayı yeniden okur ve sonucu gösterir. Dinleyici
okuduğu değeri depolamaya tekrar yazmaz. Böylece iki güncelleme
yolu ayrı ayrı izlenebilir.

**Bu deneyin denetlenen sırasıyla** güncel okuma iki etkinliği
de korur. A'nın yazması, B'nin okumasından önce bitmiştir.
Ancak iki sekme de yazmadan önce aynı değeri okuyabilir. Okuma,
değiştirme ve yazma ayrı adımlardır. Bu adımları kapsayan ortak
bir işlem yoktur. Bağımsız tercihler ayrı ayrı güncelleniyorsa
bunlar ayrı anahtarlarda tutulabilir. Değişikliklerin birlikte
yürütülmesi gerekiyorsa işlem desteği olan bir depolama sistemi
veya sunucu tarafında bir işlem kullanın. Anahtarlar ayrıldığında
bile aynı tercih üzerindeki yarışan değişiklikler için bir karar
kuralı gerekir. [HTML Standardı'nın Web Storage bölümü](https://html.spec.whatwg.org/multipage/webstorage.html#introduction)

### Laboratuvar - İki yazmayı ve olay alanlarını karşılaştırın

Depo kökünde `node scripts/serve-static.mjs labs/week-06-storage-tabs 8189`
komutunu çalıştırın. Terminal açık kalsın. Aynı tarayıcı profilinde
[A sekmesini](http://localhost:8189/tr.html?tab=A) ve
[B sekmesini](http://localhost:8189/tr.html?tab=B) açın. Her sekmede
kaydedilen listeyi, sekmenin kendi işlemlerini ve diğer sekmeden
gelen olayların gösterildiği alanı görmelisiniz.

1. A'da **Atölye verisini sil** düğmesine basın. B'deki kayıt listesinde `[]` görünmesini bekleyin ve **Güncel listeyi kopyala** düğmesine basın. B'deki kopya artık `[]` değerini gösterir. Her adımdan sonra beklenen değişikliği görüp bir sonrakine geçin.
2. A'da **Robotics etkinliğini kaydet** düğmesine basın. B'nin güncel görünümünde `["robotics"]`, ayrı tutulan kopyasında ise `[]` görünür. A, yazma tamamlandığında kendi görünümünü günceller. Kendi işlemi nedeniyle A'nın aldığı olay sayısı artmaz.
3. B'de **Web etkinliğini kopyadan kaydet** düğmesine basın. Şekil 6.15, olay A'ya ulaştıktan sonraki durumu gösterir. A'nın güncel listesi `["web"]` olur. Hangi kaydın kaybolduğunu belirlemek için `oldValue` ve `newValue` alanlarını karşılaştırın.
4. A'da atölye verisini silin. B'de boş listeyi tekrar kopyalayın ve A'da Robotics'i kaydedin. Bu kez B'de **Web etkinliğini güncel listeden kaydet** düğmesine basın. Şekil 6.16'da A'da iki kimlik de görünür. A'daki olayın yeni değerini, B'de hâlâ boş duran kopyayla karşılaştırın.
5. A'da atölye verisini silin. B'de `key` alanının hâlâ atölye anahtarını, `newValue` alanının ise `null` değerini gösterdiğini doğrulayın. Uygulama eksik anahtarı boş kayıt listesi olarak yorumladığı için görünümde `[]` yer alır.

<!-- media:storage-tabs-overwritten -->

<!-- media:storage-tabs-fresh -->

**Öğretim elemanı için kontrol noktası.** Öğrencilerden yazmalara
temel alınan iki listeyi ve ortaya çıkan iki dizeyi yan yana
yazmalarını isteyin. Ardından, iki sekme de yazmadan önce güncel
değeri okusaydı ne olacağını sorun. Kalan yarış durumunu
belirleyebilen öğrenci, sekmeler arası bildirimin işlem tutarlılığından
farklı bir güvence verdiğini açıklayabilir.
[İki sekmeli atölye dosyalarında](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall/tree/main/labs/week-06-storage-tabs)
çalıştırılabilir örneğin iki dildeki sürümü bulunur.

## 8.13 Yeniden deneme atölyesi - Sunucunun istediği süreyi ve kullanıcıyı gözetin

Bir öğrenci Campus Hub'ı açıyor. Etkinlik hizmeti, Hiper Metin
Aktarım Protokolü (HTTP) durum kodu 503 ve `Retry-After: 3`
başlığıyla yanıt veriyor. Yanıt tarayıcıya başarıyla ulaştı.
Hizmetin geçici olarak kullanılamadığını ve yeni bir istekten önce
üç saniye beklenmesini bildiriyor. Hemen yeniden denemek, süre
isteyen hizmete ek iş yükü getirir. Sınırı olmayan bir bekleme
ise öğrencinin sayfanın çalışıp çalışmadığını anlamasını
zorlaştırır. İstemci, bir denemenin daha bu işleme ve ayırabileceği
süreye uygun olup olmadığına karar verir.
[RFC 9110, Retry-After](https://www.rfc-editor.org/rfc/rfc9110.html#section-10.2.3)

### Yeniden deneme kararını adım adım verin

Şekil 6.17, başarısız bir yanıtın hangi denetimlerden geçtiğini
gösterir. Atölye etkinlik listesini `GET` ile okur ve geçici
olabilecek 429 ile 503 yanıtlarını yeniden deneme açısından
değerlendirir. 429, istemcinin belli bir sürede çok fazla istek
gönderdiğini bildirir ve `Retry-After` başlığını içerebilir.
404 durumunda atölye durur ve kodu gösterir. Aynı isteği
yinelemek, kaynağın bulunamadığını veya yönlendirmedeki sorunu
gizleyebilir. Sunucudaki durumu değiştiren bir rezervasyon
isteği ayrı bir tasarım gerektirir. Otomatik tekrar ancak
işlemin güvenle yinelenebildiği biliniyorsa veya istemci ilk
işlemin uygulanmadığını belirleyebiliyorsa uygundur.
[RFC 6585, 429](https://www.rfc-editor.org/rfc/rfc6585.html#section-4)
ve [RFC 9110, eşgüçlü yöntemler](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2)

<!-- figure:retry-workshop-gate -->

Atölyedeki iki deneme sınırına ilk istek ve en fazla bir yeniden
deneme dahildir. Beş saniyelik toplam süre bütçesi iki isteği ve
aradaki beklemeyi kapsar. `Retry-After: 3`, yanıt geldikten sonra
`3 × 1000 = 3000` milisaniye beklemek anlamına gelir. Bir HTTP
tarihi aynı hedefi belirtebilir. Başlıkta
`Wed, 16 Dec 2026 10:00:05 GMT` yazıyor ve istemci saati Greenwich
Ortalama Zamanı (GMT) ile 10:00:02'yi gösteriyorsa aradaki fark
yine 3000 milisaniyedir. Geçmişteki bir tarih, bu hesaba sıfır
bekleme ekler. Atölye burada gösterilen standart GMT biçimini
kabul eder. Eksik ya da geçersiz bir başlıktan sunucu gecikmesi
hesaplamaz.

`retry-policy.js` dosyasından alınan bu parça, sürelerin nasıl
karşılaştırıldığını gösterir. İstemcinin bu örnekteki asgari
bekleme süresi 250 milisaniyedir.

```javascript
const serverDelay = retryAfterMs(retryAfter, now) ?? 0;
const delay = Math.max(localDelayMs, serverDelay);
if (delay >= remainingMs) return { action: "budget", delay };
return { action: "wait", delay };
```

İstemcinin bekleme süresiyle sunucunun bildirdiği geçerli süre
arasından büyük olanı seçilir. Sunucu 15 saniye bekleme istemişse
bu değeri beş saniyeye indirmek, yeni isteği erken gönderir.
İstemci bunun yerine yeniden denemenin bütçeye sığmadığını
bildirir. Kalan bütçe `performance.now()` ile ölçülür. HTTP tarihi
takvim ve saat üzerinde bir anı gösterdiği için tarih dönüşümünde
`Date.now()` kullanılır. Bekleme sona erince istemci yeni isteği
göndermeden önce süre sınırını yeniden denetler. Yoğun çalışan bir
tarayıcı, zamanlayıcının geri çağırımını daha geç çalıştırabilir.

### Bekleme sırasında iptal edin

Hem `fetch` hem de bekleme işlevi aynı `AbortController` nesnesinin
sinyalini alır. Öğrenci **Denemeyi durdur** düğmesine bastığında
sinyal, sürmekte olan ağ isteğini keser veya yeniden denemeden
önceki beklemeyi reddeder. Bekleme işlevi zamanlayıcıyı da temizler.
İşlem yeni bir istek göndermeden biter. İptal, istemcinin hâlâ
denetleyebildiği işi durdurur. İlk yanıt Network kaydında kalır.
Şekil 6.18 ile Şekil 6.19 hangi denemede hangi isteklerin
gönderildiğini karşılaştırır. [MDN AbortSignal başvurusu](https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal)

### Laboratuvar - İstekleri sayın ve işlemin neden durduğunu açıklayın

Depo kökünde `npm run serve:response-workshop` komutunu
çalıştırın. Terminal açık kalsın. Tarayıcıda
[yerel yeniden deneme atölyesini](http://127.0.0.1:8086/retry-tr.html)
açın. F12 tuşuyla ya da tarayıcı menüsüyle geliştirici araçlarını
açın. **Network** panelinin filtre kutusuna `retry-events` yazın.
Her denemeden önce istek listesini temizleyin. Böylece yalnızca
o denemeye ait istekleri sayabilirsiniz. Yerel sunucu, seçilen
durumun yanıtlarını üretir. `attempt` sorgu parametresi, örnek
sunucuya hangi denemenin yanıtını göndereceğini bildirir.

1. **503, ardından başarı** seçeneğini seçip **Başlat** düğmesine basın. 503 yanıtının başlıklarına bakın. `Retry-After: 3`, planlanan 3000 milisaniyelik bekleme ve ardından 200 döndüren ikinci GET isteğini görmelisiniz. Şekil 6.18 ikinci yanıttan sonra doğrulanan etkinliği gösterir.
2. Aynı deneyi yeniden başlatın ve sayfa beklerken **Denemeyi durdur** düğmesine basın. Şekil 6.19'da ilk GET ve iptal görülür. En az üç saniye bekleyin ve bu deneme için ikinci bir GET isteği görünmediğini doğrulayın.
3. **429 ve 15 saniye bekleme** seçeneğini deneyin. Bir GET isteği ve süre bütçesi iletisi bekleyin. İstemci, daha erken bir istek göndermek yerine yeniden denemeden vazgeçer. Ardından **404, etkinlikler bulunamadı** seçeneğini işaretleyin ve durma nedeninin farklı olduğunu doğrulayın.
4. **Her iki denemede de 503** seçeneğini deneyin. İlk yanıtta yeniden deneme başlığı bulunmadığı için istemci 250 milisaniye bekler. İkinci 503 ile deneme sınırına ulaşılır. Toplam iki GET isteği saymalısınız.

<!-- media:retry-workshop-recovered -->

<!-- media:retry-workshop-canceled -->

**Öğretim elemanı için kontrol noktası.** İlk 700 milisaniye
geçtikten sonra sunucu 4500 milisaniye bekleme isterse işlemin
bütçeye sığıp sığmayacağını sorun. Kalan süre 4300 milisaniyedir.
Öğrenciler beklemeyi planlamadan durmanın gerekli olduğunu
açıklayabilmelidir. Başlangıçtaki beş saniyeyi kullanarak yapılan
hesabın neden yanlış sonuç verdiğini tartışın.
[Atölye dosyalarında](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall/tree/main/labs/week-06-response)
iki dildeki sayfalar ile süre hesabı, iptal, deneme sınırı ve süre
bütçesini sınayan testler yer alır.

## 8.14 İstek sahipliği atölyesi - Sonuçları, hataları ve temizliği koruyun

Campus Hub'da Robotics Night etkinliğini açtığınızı, hemen ardından
Web Studio'yu seçtiğinizi düşünün. İki istek farklı sıralarda
tamamlanabilir. İlk isteğe A, sonraki isteğe B diyelim. Önce B biterse
Web Studio'nun gösterilmesi doğrudur. A'nın yanıtı kendi isteği
için geçerli veri taşıyabilir, ancak öğrencinin o anki seçimi için
artık eskidir. Görünüm, kendisi için en son başlatılan isteği izler.
İsteklerin bitiş sırası tek başına öğrencinin hangi etkinliği görmek
istediğini belirlemez.

### Başlama sırasıyla bitiş sırasını ayırın

Şekil 6.20, B başladığında görünümün sahipliğini nasıl aldığını
gösterir. A, `await` noktasında beklerken kendi kimliğini saklar.
Çalışması devam ettiğinde sakladığı kimliği en güncel kimlikle
karşılaştırır. Görünüm B'ye ait olduğu için A'nın sonucu artık bu
seçimde kullanılmaz. Arka plandaki işlem izi yine de sonucu kaydedip
sayfanın neden bu sonucu göstermediğini açıklayabilir.

<!-- figure:response-ownership-order -->

Aynı karar hatalar için de geçerlidir. B beklerken A, geçersiz
JavaScript Nesne Gösterimi (JSON) alırsa hata A'ya aittir. Hatayı
göstermek, B hâlâ sürerken öğrenciye yeni seçimin başarısız olduğunu
bildirir. Temizlik işlemleri de görünümü etkileyebilir. Eski bir
`finally` bloğu, B'nin gövdesi okunurken meşgul göstergesini
kapatabilir. Atölye, bekleyen gövdeleri ve sonuç bölgesindeki
`aria-busy` özniteliğinin gerçek değerini yan yana gösterir.
Böylece bu uyumsuzluğu gözlemleyebilirsiniz.
[MDN try…catch ve finally](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/try...catch)
ve [MDN aria-busy](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-busy)

### Ortak durumu değiştirmeden önce sahipliği denetleyin

Atölyenin `ownership.js` dosyasında her yükleme başlamadan önce
`const request = ++latest` satırıyla bir kimlik verilir. Başarı
ve hata işlenirken, ayrıca temizliğin ortak durumu etkileyen
bölümünde bu kimlik karşılaştırılır. Tam koruma seçildiğinde
kaynak koddaki temizlik koşulu aşağıdaki denetime indirgenir.

```javascript
if (request === latest) {
  update({ busy: false });
}
```

Karşılaştırma, durumun değiştirileceği andaki en güncel kimliği
okur. Sonucu `await` öncesinde bir mantıksal değere kaydederseniz
önceki anın cevabını saklamış olursunuz. Eşzamansız bir adım sırasında
başka bir eylem görünümün sahipliğini değiştirebiliyorsa yazmadan
önce karşılaştırmayı tekrarlayın. Bu denetim ortak arayüz durumunu
korur. Her işlem kendi zamanlayıcısını temizleyebilir veya bekleyen
işler dizinindeki kendi kaydını silebilir. Atölye, geç gelen başarıyı
ve hatayı inceleyebilmeniz için iki veri isteğini de sürdürür.
Gerçek bir uygulamada, işlemi yürüten sistem destekliyorsa artık
gerek kalmayan işi de iptal edin. [MDN AbortController.abort() başvurusu](https://developer.mozilla.org/en-US/docs/Web/API/AbortController/abort)

### Laboratuvar - İki gerçek yanıtın tamamlanma sırasını değiştirin

Depo kökünde `npm run serve:response-workshop` komutunu
çalıştırın. Terminal açık kalsın. Tarayıcıda
[yerel istek sahipliği atölyesini](http://127.0.0.1:8086/ownership-tr.html)
açın. Yerel sunucu her yanıtın başlıklarını gönderir, ardından
gövdeyi bekletir. Her tamamlatma düğmesi ayrı bir denetim isteği
gönderir ve seçtiğiniz veri yanıtının gövdesini tamamlar. A,
önceki Robotics Night seçimini, B ise sonraki Web Studio seçimini
temsil eder.

1. **Sahiplik denetimi yok** ve **Robotics Night** seçeneklerini seçin. **Önce A, sonra B'yi başlat** düğmesine basın ve iki tamamlatma düğmesinin etkinleşmesini bekleyin. Önce B'yi tamamlatıp **Web Studio** görünene kadar bekleyin. Ardından A'yı tamamlatın. Şekil 6.21'de **Robotics Night**, daha yeni seçimin yerini alır. Sonucun ekrana yazılmasını bitiş sırası belirlemiştir.
2. **Yalnızca sonuçları ve hataları koru** seçeneğiyle deneyi yeniden başlatın. B beklerken önce A'yı tamamlatın. Şekil 6.22'de A'nın sonucu ekrana yazılmamıştır. Ancak `aria-busy` değeri `false` iken **Gövdesi bekleyen istekler** alanında B görünür. Deneyi bitirmek için B'yi tamamlatın. Kalan hata ortak temizlik adımındadır.
3. **Sonuçları, hataları ve temizliği koru** seçeneğini seçin. A için **Geçersiz JSON gövdesi** seçin ve iki isteği yeniden başlatın. Önce A'yı tamamlatın. Şekil 6.23'te A'nın hatası ve temizliği görünümü değiştirmez. B görünümün sahibi olarak kalır ve `aria-busy` değeri `true` olur. B'yi tamamlatın. Web Studio ancak o zaman görünür ve meşgul değeri `false` olur.
4. Tam korumayı açık tutun ve A için yeniden **Robotics Night** seçin. Yeni bir deneyde önce B'yi, sonra A'yı tamamlatın. Son görünümü birinci deneyle karşılaştırın. A başarıyla bitse bile Web Studio görünür kalır.

<!-- media:ownership-overwritten -->

<!-- media:ownership-premature -->

<!-- media:ownership-protected -->

**Öğretim elemanı için kontrol noktası.** İkinci deneyde B'nin hâlâ
beklediğini hangi kanıtın gösterdiğini sorun. Sonuç alanında değişiklik
olmaması tek başına yeterli bilgi vermez. Bekleyen istekler alanında B
görünür. İşlem izi ise A'nın meşgul durumunu kapattığını ve B için bir
bitiş kaydı olmadığını gösterir. `ownership.test.mjs` dosyasındaki
testler iki promise'in sonuçlanma sırasını denetler ve her sonuçtan
sonra arayüz durumunu sınar. Bu sayede gerçek zamanlı beklemeye veya
ağdaki değişken gecikmeye gerek kalmadan hata yeniden üretilebilir.
[Atölye kaynak kodu ve çalıştırma yönergesi](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall/tree/main/labs/week-06-response)

# 9. İleri eşzamansız mühendislik

## 9.1 Timeout bir iptal politikasıdır

Son tarih kimin kararıdır, kullanıcı ne görür ve sonraki tekrar ne zaman başlar?
Timeout alttaki beklemeyi iptal etmeli, ayrı nedeni korumalı ve çakışan sessiz
tekrarlar üretmemelidir.

Zaman bütçesini gerçekten beklediğiniz sonuca göre belirleyin.
Beş saniye içinde kullanılabilir veri sunmayı taahhüt ediyorsanız
başlıkların gelmesini, gövdenin aktarılmasını ve sonucu göstermeden
önce yapılan doğrulamayı hesaba katın. İlk `await fetch()` biter
bitmez zamanlayıcıyı temizlemek politikayı erken sonlandırır. Sinyal,
JavaScript çalışma yolunu işgal eden eşzamanlı bir döngüyü kesemez.
Boyut sınırları ve işleme tasarımı önemini korur.

## 9.2 Stream bütün gövdeyi beklemeyi önler

`Response.body` bir `ReadableStream` nesnesidir. Stream parçaları işler ve
backpressure ile hızlı üreticiyi sınırlar. Küçük Week 6 JSON'u için `json()`
uygundur. Ağ chunk sınırları JSON öğesi sınırları değildir.

Bir karakterin baytları da parçalara dağılabilir. Metni
`TextDecoderStream` gibi bir akış çözücüsüyle çözün. Ardından
protokolün kayıt sınırlarını uygulayın. Satırla ayrılan kayıtlarda
bitmemiş satırı bir sonraki parça için saklayın. Her okumanın
tam satır döndüreceğini varsaymayın.

### 9.2.1 Akış atölyesi - Baytlardan tam etkinlik kayıtlarına

Campus Hub'ın her etkinliği, bilgileri geldiğinde gösterebildiğini
düşünün. İlk başlık olan **Web Studio** tamamlandı. İkinci başlığın,
**Göl Atölyesi** adının, baytları ise gelmeye yeni başladı. Sunucu
bu baytların bir bölümünü şimdi gönderip satırı daha sonra
tamamlayabilir. Tarayıcıda iki ayrı yerde bekleyen veri olur. Metin
çözücü yarım kalan UTF-8 karakterinin baytlarını tutar. Uygulama ise
henüz tamamlanmamış etkinlik satırının çözümlenmiş metnini tutar.
Bu iki tampon ayrı tutulduğunda sayfa, ikinci kaydı zamanından önce
oluşturmadan Web Studio'yu gösterebilir.

#### Önce karakteri, ardından kayıt sınırını bulun

Atölyede satır sonlarıyla ayrılmış JavaScript Nesne Gösterimi,
yani NDJSON, kullanılır. Her satırda tam bir JSON değeri ve ardından
satır besleme karakteri (LF, `\n`) bulunur. Ayrıştırıcı,
satır başına dönme karakteriyle başlayan satır sonunu da kabul
eder (CRLF, `\r\n`). Bu atölyede her satırın bir etkinlik nesnesi
taşıması gerekir. Boş satırlar reddedilir ve yanıtın ortam türü
`application/x-ndjson` olarak bildirilir. Kayıt sınırını satır
sonu belirler. Tek okuma, bir satırın yalnızca bazı baytlarını
veya birden çok satırın baytlarını döndürebilir. Sunucunun yazma
adımları, taşıma paketleri, tarayıcının okumaları ve uygulamanın
kayıtları ayrı sınırlara sahiptir. [NDJSON belirtimi](https://github.com/ndjson/ndjson-spec/blob/master/README.md)

Şekil 6.24'te `ö` karakteri iki parçaya ayrılır. Sekiz bitlik kod
birimleri kullanan Unicode Dönüşüm Biçimi'nde (UTF-8) bu karakter
onaltılık `C3 B6` baytlarıyla kodlanır. İlk parça `C3` ile biter.
`stream: true` seçeneğiyle çalışan çözücü, henüz tamamlanmamış
diziyi bellekte tutar. İkinci parçayla `B6` geldiğinde `ö`
karakterini üretir. Uygulama ise ikinci satırın çözümlenmiş
başlangıcını ayrı tutar. İlk duraklamada bu metin `G` ile
biter. Bir sonraki `\n` geldiğinde uygulama tam satırı
ayrıştırıp etkinliği doğrulayabilir.
[Encoding Standard, TextDecoder](https://encoding.spec.whatwg.org/#interface-textdecoder)

<!-- figure:ndjson-record-boundaries -->

#### Okuyun, çözümleyin, satırı ayırın ve doğrulayın

Atölye, yanıtın durumunu ve ortam türünü denetledikten sonra
`response.body` gövdesini tek bir akış okuyucusuyla okur.
Her `read()` çağrısı `{ done, value }` nesnesini döndürür.
`done` değeri `false` iken baytlar `value` alanındadır.
`ndjson.js` dosyasındaki döngü, bu baytları aynı çözücüye
verir ve elde edilen metni satır işleyen işleve aktarır.

```javascript
while (true) {
  const { done, value } = await reader.read();
  if (done) break;
  bytes += value.byteLength;
  consume(decode(value, true));
}
ended = true;
consume(decode(undefined, false));
```

`consume()` yeni metni tamamlanmamış satıra ekler. Ardından tam
satırları sırayla ayırır ve her satıra ayrı ayrı `JSON.parse()`
uygular. Ayrıştırıcı, etkinliği göstermeden önce `id` ve
`title` alanlarının boş olmayan dizeler olduğunu doğrular.
Satır besleme karakterinden önceki metin, tamamlanmış olsun ya
da olmasın, en fazla 4096 UTF-16 kod birimi içerebilir. Bu sınır
elde tutulan satırın uzunluğunu belirler. Daha büyük bir akış
için, ekranda aynı anda kaç satırın tutulacağını da belirlemek
gerekir.

Okuyucu `done` bildirdiğinde çözücü elde kalan durumu işler.
Atölyedeki `fatal: true` ayarı, tamamlanmamış UTF-8 dizisinin
yerine başka bir karakter koymak yerine hata üretir. Bu son
işlemden sonra tamponda satır besleme karakteri olmadan metin
kalırsa atölye bunu NDJSON kayıt sınırı hatası olarak bildirir.
Listenin tamamlandığı ancak iki denetim de geçildikten sonra
duyurulur. Akış bitmeden çözümleme veya ayrıştırma hatası oluşursa
uygulama okuyucuyu iptal eder ve kilidi bırakır. Aynı temizlik
yolu hem başarıda hem hatada kullanılır.
[MDN TextDecoder.decode()](https://developer.mozilla.org/en-US/docs/Web/API/TextDecoder/decode)
ve [WHATWG Streams Standardı](https://streams.spec.whatwg.org/#rs-get-reader)

#### Laboratuvar - Yarım satırı ve kısmi listeyi gözlemleyin

Depo kökünde `npm run serve:response-workshop` komutunu çalıştırın.
Terminal açık kalsın. Tarayıcıda
[yerel akış atölyesini](http://127.0.0.1:8086/stream-tr.html) açın.
Sunucu gövdeyi denetimli üç parça hâlinde gönderir. Sıradaki
parçanın düğmesi, mevcut parçanın baytları okunduktan sonra
etkinleşir. Bu bayt konumları deneyin sırasını yönetir.
Satır ayrıştırıcısı, parçalar farklı yerlerden bölünse de çalışır.

1. **Tüm kayıtlar satır sonuyla bitiyor** seçeneğini seçin ve **Akışı başlat** düğmesine basın. Şekil 6.25'te Web Studio görünür. **Satır sonu bekleyen çözümlenmiş metin** alanında ikinci nesnenin `G` harfine kadarki bölümü vardır. Liste henüz tamamlanmamıştır.
2. **Sonraki parçayı gönder** düğmesine basın. **Göl Atölyesi** başlığı doğru yazımıyla görünür. İkinci satır bittiği için metin tamponu boşalmıştır. Son parçayı da gönderin. Şekil 6.26'da **Music Lab** ve listenin tamamlandığını bildiren ileti görünür.
3. Deneyi **Son kaydın satır sonu eksik** seçeneğiyle yineleyin. Kalan iki parçayı da gönderin. Şekil 6.27'de tamponda tam görünen bir JSON nesnesi olmasına rağmen yalnız ilk iki etkinlik gösterilir. Akış, son satırın ayırıcısı gelmeden bittiği için sayfa listenin kısmi olduğunu bildirir.
4. Yeni bir akış başlatın. İlk etkinlik görünür görünmez iptal edin. İlk etkinlik ekranda kalır ve listeyi kısmi olarak tanımlayan bir iptal iletisi görünür. Bu kullanıcı işlemini üçüncü denemedeki eksik ayırıcıyla karşılaştırın.

<!-- media:ndjson-pending -->

<!-- media:ndjson-complete -->

<!-- media:ndjson-unterminated -->

**Öğretim elemanı için kontrol noktası.** Ağın zamanlamasına
bağlanmadan aynı bölünmenin nasıl üretilebileceğini sorun.
Testler aynı kayıtların kodlanmış baytlarını ayrıştırıcıya
önce tek parça, sonra parça başına bir bayt olarak verir.
İki düzen de aynı başlıkları ve boş bir tamponu üretmelidir.
Testler, satır sonu eksik son kaydın görünmediğini de denetler.
[Atölye kaynak kodu ve çalıştırma yönergesi](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall/tree/main/labs/week-06-response)

## 9.3 Eşzamanlılığı sınırlayın

`Promise.all(items.map(loadItem))` bütün işleri hemen başlatır. Bir limiter en
fazla `k` aktif işlem tutar ve biri settled olduğunda sıradakini başlatır. `k`
değerini kanıt ve hizmet politikası belirler.

### 9.3.1 Eşzamanlılık atölyesi - Yer açıldığında sıradaki isteği başlatın

Campus Hub'ın dört etkinlik yanıtına ihtiyaç duyduğunu düşünün.
`Promise.all(items.map(loadItem))` ifadesinde `map()`, ürettiği
diziyi `Promise.all()` işlevine vermeden önce her öğe için
`loadItem` çağırır. Her çağrı bir istek başlatabilir.
`Promise.all()` daha sonra sonuçları izler. Yalnızca ilk iki
isteği başlatmasını sağlayan bir ayarı yoktur. Atölyede uygulamanın
işleri kuyrukta tutup kapasite açıldığında başlatmasıyla neyin
değiştiğini görebilirsiniz.
[MDN Array.map()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/map)
ve [MDN Promise.all()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/all)

#### Kuyruğu izleyin ve etkin işleri sayın

Şekil 6.28, dört işin A'dan D'ye sıralandığı iki yerlik bir
havuzu gösterir. C ve D beklerken A ile B başlar. Önce B
sonuçlanırsa onun yeri boşalır ve A hâlâ beklese bile C hemen
başlar. İşleri ikili gruplarla yürüten bir düzen C'yi başlatmak
için A ve B'nin ikisinin de bitmesini beklerdi. Havuz, açılan
yeri hemen kullanır. Her yer, yanıt gövdesinin okunması ve
doğrulanması dâhil tüm yükleme boyunca dolu kalır. Başarı
durumunu bildiren başlığın gelmesi tek başına o yeri boşaltmaz.

<!-- figure:concurrency-admission -->

Sınırlayıcı, her biri bir yeri yöneten birkaç eşzamansız işlevle
yazılabilir. `concurrency.js` dosyasında her işlev, sıradaki
dizini alır ve `next` değerini artırarak o işi üstlenir. Yeni
bir iş almadan önce üstlendiği yüklemenin sonuçlanmasını bekler.
Dizini ayırma adımı ilk `await` çağrısından önce çalıştığı için
aynı JavaScript yürütme bağlamındaki bir sonraki işlev ilerlemiş
dizini görür. Her işlev aynı anda en fazla bir yükleme yürütür.
En fazla `limit` sayıda işlev başlatıldığında, etkin yükleme
sayısı da bu sınırı aşmaz. Bu işlevler normal `async`
işlevleridir. Yürüttükleri işlem beklerken JavaScript başka
işlere devam edebilir.

```javascript
const workers = Array.from({ length: Math.min(limit, items.length) }, () => worker());
await Promise.all(workers);
```

Bu örnekte `Promise.all()`, işleri yürüten işlevlerin bitmesini
bekler. Tek tek yüklemelerin ne zaman başlayacağını her işlevin
içindeki döngü belirler. Havuz her sonucu girdinin dizinine
yazar. Bu nedenle bildirimler sonuçlanma sırasıyla gelirken
sonuç dizisi girdi sırasını korur. Başarılı bir yükleme gibi
başarısız bir yükleme de bir yeri boşaltır. Hata, ayrı bir
sonuç olarak kaydedilir. Bu yaklaşım, bir kaynaktan veri
gelmediğinde bile diğer etkinlikleri gösterebilen bir sayfaya
uygundur.

#### İptalin kuyruktaki işler için ne anlama geldiğini belirleyin

Kullanıcı iptal ettiğinde aynı iptal sinyali sürmekte olan tüm
ağ isteklerine ulaşır. Döngü yeni bir dizini üstlenmeden önce
sinyali denetler. Başlatılmış iş **İptal edildi** olarak
işaretlenebilir. Kuyruktaki iş ise **Başlatılmadı** olarak
gösterilir, çünkü atölye o isteği göndermemiştir. Bu ayrım
Network kaydıyla arayüzün aynı durumu göstermesini sağlar.
Eşzamanlılık sınırı, aynı anda kaç işin etkin olduğunu belirler.
İstek hızı sınırı, belli bir zaman aralığında kaç işin
başlatılabileceğini belirler. İşler hızla sonuçlanıyorsa iki
yerlik bir havuz bir saniyede çok sayıda istek başlatabilir.
[MDN AbortController.abort() başvurusu](https://developer.mozilla.org/en-US/docs/Web/API/AbortController/abort)

#### Laboratuvar - Boşalan yeri doldurun ve sonuç sırasını koruyun

Depo kökünde `npm run serve:response-workshop` komutunu çalıştırın.
Terminal açıkken tarayıcıda
[yerel eşzamanlılık atölyesini](http://127.0.0.1:8086/concurrency-tr.html)
açın. Sunucu, siz tamamlatma düğmesine basana kadar her veri
yanıtının gövdesini bekletir. **Şu an etkin** sayısına gövdesi
bekleyen yüklemeler de dahildir. Veri isteklerini saymak için
**Network** panelinde `/api/events` ile filtreleyebilirsiniz. Her
tamamlatma düğmesi ayrıca `/api/release` adresine bir denetim
isteği gönderir.

1. **Aynı anda iki** ve **B geçersiz JSON döndürsün** seçeneklerini seçip toplu işlemi başlatın. Şekil 6.29'da A ile B etkindir. C ve D kuyruktadır ve tamamlatma düğmeleri kapalıdır. Devam etmeden önce A ve B'nin düğmelerinin etkinleşmesini bekleyin.
2. **Tamamlat B** düğmesine basın. C'nin tamamlatma düğmesi etkinleşince görünümü Şekil 6.30 ile karşılaştırın. B çözümleme sırasında hata verdi, C başladı ve A hâlâ etkin. Etkin iş sayısı yine ikidir. D kuyrukta kalır.
3. C'yi tamamlatın ve D'nin düğmesinin etkinleşmesini bekleyin. Ardından A'yı tamamlatıp sonucunu görün. Son olarak D'yi tamamlatın. Şekil 6.31'de sonuçlanma sırası **B → C → A → D**, tablonun sırası ise yukarıdan aşağıya A, B, C, D olarak görünür. En yüksek etkin iş sayısı ikidir.
4. Aynı sınırla yeni bir toplu işlem başlatın. A ile B'nin gövdeleri beklerken işlemi iptal edin. C ile D **Başlatılmadı** olarak işaretlenir. Ardından **Dördü aynı anda** seçeneğini deneyin. Gövdeler beklerken en yüksek etkin iş sayısı dörde çıkar. Bekleyen veri isteklerini durdurmak için bu işlemi de iptal edin.

<!-- media:concurrency-queued -->

<!-- media:concurrency-replaced -->

<!-- media:concurrency-settled -->

**Öğretim elemanı için kontrol noktası.** A hâlâ etkinken C
sonuçlanırsa hangi işin başlayacağını sorun. Öğrenciler sıradaki
işin D olduğunu ve havuzun A'yı beklemesi gerekmediğini
açıklayabilmelidir. `concurrency.test.mjs` dosyasındaki testler
promise'lerin hangi sırada sonuçlandığını doğrudan denetler.
En yüksek etkin iş sayısının sınırı aşmadığını, hatanın bir yer
boşalttığını, sonuçların giriş dizinlerinde kaldığını ve iptal
sonrasında kuyruktaki işlerin başlatılmadığını doğrular.
[Atölye kaynak kodu ve çalıştırma yönergesi](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall/tree/main/labs/week-06-response)

## 9.4 Async iteration zaman içindeki sırayı temsil eder

Async iterable her adım için promise üretir. `for await...of` sıradaki değeri
bekler; normal dizi döngüsünü otomatik olarak eşzamanlı yapmaz.

### 9.4.1 Sayfalama atölyesi - Sonraki sayfayı gerektiğinde isteyin

Campus Hub'ın önizlemesinde üç etkinlik gösterileceğini düşünün.
Sunucu her yanıtta en fazla iki etkinlik gönderir. Tarayıcı bu
yüzden ilk sayfayı, ardından ikinci sayfayı okur. **Web Studio**,
**Robotics Night** ve **Music Lab** görünür. İkinci sayfayla
**Design Lab** da gelmiştir, ancak önizleme üçüncü kayıtta durabilir.
Üçüncü sayfadaki **Data Clinic** için yeni bir istek gerekir.
Böylece bir sayfanın indirilmesiyle uygulamanın o sayfadaki
etkinlikleri tek tek kullanması arasındaki farkı görebilirsiniz.

#### Devam belirtecini izleyin

Atölyedeki her yanıt bir `events` dizisi ve bir `nextCursor`
değeri taşır. İlk istekte `cursor` sorgu parametresi bulunmaz.
İstemci bir sayfayı işledikten sonra öbür sayfayı istemek için
devam belirtecini sunucuya olduğu gibi gönderir. Belirtecin iç
yapısını yorumlaması gerekmez. Örnek sunucunun `m2/X+` belirtecinde
olduğu gibi, değer `/` ve `+` gibi karakterler içerebilir.
`URLSearchParams.set()` bu karakterleri sorgu için kodlar ve
sunucu özgün değeri okur. `nextCursor` değeri `null` ise o anki
sayfa son sayfadır. Geçerli devam belirteci taşıyan boş bir
`events` dizisinin ardından başka bir sayfa gelebilir.

Şekil 6.32 üç etkinliklik önizlemenin iki isteğini gösterir.
İkinci sayfa geldiğinde devam belirteci bilinir. Ancak döngü,
yineleyici bu değeri yeni bir istekte kullanmaya gerek duymadan
sona erebilir.

<!-- figure:pagination-demand -->

#### Döngü her seferinde bir etkinlik istesin

`pagination.js` dosyasında `async function*` ile tanımlanan
`iterateEvents()` işlevi, eşzamansız bir üreteç döndürür.
Üreteç oluşturulduğunda gövdesi, tüketici bir değer isteyene
kadar bekler. `for await...of` döngüsü yineleyicinin `next()`
yöntemini çağırır ve dönen promise'in sonuçlanmasını bekler.
Üreteç, sayfanın gelmesini bekler, yapısını doğrular ve kayıtları
tek tek verir. Çağrılar arasında o anki sayfayı ve sayfadaki
konumu yerel değişkenlerinde saklar. Tüketici, o sayfadaki son
etkinliği aldıktan sonra bir etkinlik daha isterse üreteç sonraki
sayfayı devam belirteciyle getirir.
[MDN for await...of](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/for-await...of)

Önizleme ve tam liste aynı okuma döngüsünü kullanır. Görüntülenecek
kayıt sınırı `take` değişkenindedir. Aşağıdaki parçada liste
öğesinin oluşturulup eklenmesi yorumla gösterilmiştir.

```javascript
const pages = iterateEvents((cursor, signal) =>
  loadPage(cursor, signal, fixture), { report });
for await (const event of pages) {
  // Display event.title.
  shown += 1;
  if (shown === take) break;
}
```

Döngü `break` ile sona erdiğinde yineleyicinin `return()`
yöntemi çağrılır ve kapanış işleminin tamamlanması beklenir.
Üretecin `finally` bloğu bu sırada **Yineleyici kapandı**
kaydını ekler. Bu döngü, iki etkinlik arasında durur. İsteğin
yanıtını beklerken işlemi sonlandırması gereken bir uygulama ise
o isteğe bir iptal sinyali verebilir.
[MDN AsyncGenerator.return()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncGenerator/return)

#### Hatalı bir devam zincirini sınırlayın

Üreteç her sayfada etkinlik kimliklerinin ve başlıklarının boş
olmadığını, devam değerinin ise beklenen türde olduğunu
doğrular. Daha önce isteklerde kullandığı belirteçleri saklar.
Bir sayfa aynı belirteci tekrar gönderirse tüketici bir kayıt
daha istediğinde üreteç hata bildirir. Sunucu sürekli yeni
belirteçler gönderse bile atölye en fazla 20 sayfa isteğine izin
verir. Hata oluştuğunda önceden gösterilen etkinlikler sayfada
kalır ve liste kısmi olarak işaretlenir. Gerçekte hangi isteklerin
çalıştığını işlem izinden okuyabilirsiniz.

#### Laboratuvar - Erken bitişi, son sayfayı ve tekrarlanan belirteci karşılaştırın

Depo kökünde `npm run serve:response-workshop` komutunu
çalıştırın. Terminal açıkken tarayıcıda
[yerel sayfalama atölyesini](http://127.0.0.1:8086/pagination-tr.html)
açın. **Network** panelinde `event-pages` ile filtreleyin ve her
denemeden önce istek listesini temizleyin.

1. **İlk üç etkinlik** ve **Normal belirteçler** seçeneklerini seçip **Etkinlikleri oku** düğmesine basın. Şekil 6.33'te üç etkinlik, iki sayfa isteği ve **Yineleyici kapandı** kaydı görünür. İkinci yanıt iki kayıt getirdi. Önizleme bunların ilkini kullandı.
2. **Tüm etkinlikler** ve **Normal belirteçler** seçeneklerini seçin. Şekil 6.34'te beş etkinlik için üç istek yapılmıştır. Üçüncü yanıt `nextCursor: null` bildirir ve okunacak başka etkinlik kalmayınca döngü tamamlanır.
3. **Tüm etkinlikler** seçili kalsın. **İkinci sayfada tekrarlanan belirteç** seçeneğini seçin. Şekil 6.35'te doğrulanan dört etkinlik ve kısmi liste iletisi görünür. İkinci yanıtın devam belirteci, o yanıtı isteyen belirteçle aynıdır. Üreteç yeniden istemeden önce bu tekrarı yakaladığı için istek sayısı ikide kalır.

<!-- media:pagination-stopped -->

<!-- media:pagination-complete -->

<!-- media:pagination-repeated -->

**Öğretim elemanı için kontrol noktası.** Üç etkinliklik önizlemenin
iki yanıtla neden dört kayıt indirdiğini sorun. Öğrenciler Network
panelindeki ikinci yanıtı inceleyip gövdedeki Design Lab kaydını
gösterebilir. Sonra denetimli bir sayfa yükleyicisiyle yeni bir
yineleyici oluşturmalarını, `next()` yöntemini üç kez çağırıp
`return()` ile kapatmalarını ve yükleyicinin iki kez çağrıldığını
doğrulamalarını isteyin. [Atölye dosyaları ve testler](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall/tree/main/labs/week-06-response)
bu sırayı istek zamanlamasına bağlı kalmadan gösterir.

## 9.5 HTTP önbelleği ve Fetch

Kampüs Portalı'nda iki görünümün birkaç saniye arayla aynı etkinlik
listesini istediğini düşünün. Tarayıcı ilk yanıtı yeniden kullanabiliyorsa
ikinci görünüm, sunucuya bir istek daha göndermeden etkinlikleri
gösterebilir. Tarayıcının Hiper Metin Aktarım Protokolü (HTTP,
*Hypertext Transfer Protocol*) önbelleği, saklanmaya uygun yanıtları
tutar ve bunları ne zaman kullanabileceğini belirler. Sunucunun
verdiği izinleri yanıtın `Cache-Control` alanında görebilirsiniz.
Uygulama da her `fetch()` çağrısı için bir önbellek kipi seçebilir.

Adrese her çağrıda `?timestamp=${Date.now()}` gibi farklı bir değer
eklerseniz tarayıcı her seferinde farklı bir önbellek anahtarıyla
çalışır. Aynı kaynağın yanıtını yeniden kullanmak veya doğrulamak
istediğinizde adresi sabit tutun. Servis çalışanının (service worker)
önbelleği ve bu bölümdeki Web Storage örnekleri kendi saklama
kurallarına göre çalışır.

### 9.5.1 HTTP önbelleği atölyesi - kullanma, doğrulama, güncelleme

Atölye başladığında **Web Studio** etkinliği A salonundadır.
Tarayıcı, ilk başarılı etkinlik isteğinde salon bilgisini, varlık
etiketini (`ETag`, *entity tag*) ve `Cache-Control` alanındaki
`private, max-age=300` yönergesini alır. Buradaki `private` değeri,
yanıtın tarayıcınınki gibi bir özel önbellekte tutulmasına izin verir
ve paylaşılan önbellekte tutulmasını engeller. Yaş sınırı saniye
cinsindendir. Saklanan yanıtın yaşı 300 saniyenin altındaysa normal
okuma bu yanıtı hemen kullanabilir. HTTP böyle bir yanıtı *taze*
olarak niteler. Tazelik, sunucuya sormadan önceki yanıtı kullanma
iznidir. Etkinliğin salonu bu süre içinde değişebilir. Süre dolduğunda
tarayıcı, doğrulama için yanıt baytlarını ve etiketi saklayabilir.
[HTTP Caching, tazelik ve doğrulama](https://www.rfc-editor.org/rfc/rfc9111.html#section-4.2).

Şekil 6.36, okuma işleminden sayfada görünen sonuca giden üç yolu
gösterir. Yeniden doğrulama istediğinizde tarayıcı, sakladığı etiketi
`If-None-Match` alanında gönderebilir. Sunucu bu alanı kullanarak
kaynağın güncel gösteriminin tarayıcının kopyasıyla eşleşip eşleşmediğini
belirler. Etiket eşleşirse sunucu mesaj gövdesi olmadan
`304 Not Modified` (Değiştirilmedi) durumunu gönderir. Fetch,
doğrulama yanıtıyla saklanan yanıtın üstverisini günceller ve
gövdesiyle birlikte saklanan başarılı yanıtı döndürür. Bu denemede
`response.status` değeri `200` olur ve `response.json()` salon
bilgisini okuyabilir. Etiket farklıysa sunucu yeni bir `200` yanıtıyla
yeni etiketi ve yeni salonu gönderir. Bu yanıt, önbellekteki
kopyanın yerini alabilir.
[HTTP Semantics, 304 Not Modified](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.4.5).
[Fetch Standardı, ağ veya önbellek üzerinden getirme](https://fetch.spec.whatwg.org/#http-network-or-cache-fetch).

<!-- figure:http-cache-workshop -->

`cache-app.js` dosyasındaki kod, her deneme için farklı bir `run`
değeri içeren etkinlik adresi oluşturur. İki okuma düğmesi de deneme
boyunca aynı adresi kullanır ve yalnızca önbellek kipini değiştirir.
`readEvent()` işlevinin şu satırlarını inceleyin.

```javascript
const previousGets = eventGets;
const reply = await fetch(eventsUrl, { cache });
if (!reply.ok) throw new Error(`Event request failed (${reply.status})`);
const event = await reply.json();
const observation = await observeServer();
```

`cache` değeri normal okumada `"default"`, açıkça doğrulama
istendiğinde `"no-cache"` olur. Koşullu istek için gereken alanları
tarayıcı ekler. Uygun ve taze bir yanıt varsa `default` bu yanıtı
kullanabilir. Daha eski yanıt için geçerli bir doğrulayıcı varsa
tarayıcı bu yanıtı doğrulayabilir. `no-cache` kipinde tarayıcı,
kopya taze olsa bile doğrulama ister. Doğrulanabilecek bir kopya
bulamazsa normal bir istek gönderir. HTTP önbelleğini kullanmadan
ve güncellemeden veri almak istediğinizde Fetch'in `"no-store"`
kipini kullanabilirsiniz. Sunucunun yanıtında yer alan
`no-cache` ve `no-store` yönergeleri sunucunun saklama politikasını
bildirir. Buradaki Fetch seçenekleri ise tek bir çağrının nasıl
yapılacağını belirler. [MDN, Request.cache](https://developer.mozilla.org/en-US/docs/Web/API/Request/cache).

Sayfa iki gözlemi karşılaştırır. Soldaki kutu JavaScript'e verilen
yanıttaki durum kodunu, etiketi ve salonu gösterir. Sağdaki kutu,
sunucuya ulaşan etkinlik isteklerinin sayısını ve son etkinlik
isteğinin bilgilerini ayrı bir gözlem adresinden alır. Sunucu,
gözlem yanıtında `Cache-Control` alanına `no-store` yazar.
Böylece sayfa güncel sayacı okur. Sayaç aynı kaldığında sağdaki son
durum kodu önceki aktarımı gösterir. Şekil 6.37–6.39, bu kodun
üç yoldaki çıktısını gösterir.

**Laboratuvar.** Ders deposunda `package.json` dosyasının bulunduğu
klasörde bir terminal açın. `npm run serve:response-workshop`
komutunu çalıştırın ve terminali açık bırakın. Tarayıcıda
[yerel önbellek atölyesini](http://127.0.0.1:8086/cache-tr.html)
açın. Yönerge ve kodlar [yanıt atölyesi klasöründedir](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall/tree/main/labs/week-06-response).
Chrome veya Edge'de Geliştirici Araçları'nı kullanıyorsanız
**Network** sekmesini açın. **Disable cache** kutusunu boş bırakın
ve `cache-events` yazarak istekleri süzün. Önceki yanıtın
kullanıldığı adımları, yanıtı aldıktan veya doğruladıktan sonra
beş dakika içinde tamamlayın.

1. **Etkinliği oku** düğmesine basın. Solda A salonunu ve
   `"campus-r1"` etiketini kaydedin. Sağda etkinlik için GET
   sayısı bir, son durum kodu `200` olmalıdır.
2. **Etkinliği oku** düğmesine yeniden basın. Kutuları Şekil 6.37
   ile karşılaştırın. Solda yine `200` görünür. Sağda GET sayısı
   birde kalır. Sayaç artmadığına göre tarayıcı önbelleği kullanmıştır.
3. **Şimdi doğrula** düğmesine basın. Şekil 6.38'de sayaç ikiye
   çıkar. Sunucu `If-None-Match` alanındaki ilk etiketi ve `304`
   durumunu kaydeder. Fetch ise koda A salonunu içeren başarılı
   yanıtı verir. Network sekmesi açıksa aktarım bilgilerini
   JavaScript'in ekrana yazdığı durum koduyla karşılaştırın.
4. **B salonunu yayımla**, ardından **Etkinliği oku** düğmesine
   basın. Sunucu B salonunu ayrı bir adres üzerinden yayımlar.
   Saklanan etkinlik yanıtı taze olduğu için solda A salonu
   kalabilir. Sağda ise yayımdaki salon B olur ve GET sayısı
   ikide kalır. Her kutunun hangi kopyayı gösterdiğine dikkat edin.
5. **Şimdi doğrula** düğmesine basın. Şekil 6.39'da üçüncü GET,
   eski etiketi taşır. Sunucu yeni etiket ve B salonuyla `200`
   döndürür. **Etkinliği oku** düğmesine tekrar basın. B görünmeye
   devam etmeli ve sayaç üçte kalmalıdır. **Yeni deneme** bağlantısı,
   farklı bir adresle atölyeyi baştan başlatır.

<!-- media:cache-fresh -->

<!-- media:cache-validated -->

<!-- media:cache-updated -->

Tesliminizde beş gözlemi sunucudaki GET sayısı ve ekranda görünen
salon çiftleri olarak yazın. Beklenen sıra
`(1, A), (1, A), (2, A), (2, A), (3, B)` biçimindedir. Üçüncü
satırda sunucunun durum kodu `304` olur. Dördüncü satırda,
önceki isteğin durum kodu ekranda kalır. Bir arkadaşınızdan
sunucunun etkinlik gövdesini son olarak hangi okumada gönderdiğini
bulmasını isteyin. Son satırda eski etiketle yeni etiket farklıdır
ve sunucu yeni gövdeyi gönderir. İki normal okumada da sayaç
artarsa **Disable cache** kutusunun boş olduğunu, sunucunun
çalışmaya devam ettiğini ve tazelik süresi içinde aynı denemeyi
kullandığınızı denetleyin.

## 9.6 Eşzamansız işi zaman çizelgesinde ölçün

Kampüs Portalı'nda bir etkinliğin ekranda görünmesi yaklaşık
0,7 saniye sürüyor. Sayfa bu sırada bir tıklamaya
yanıt verebilir mi? Sürenin nerede geçtiğine bakmak gerekir.
Uygulama sunucudan yanıt beklerken tarayıcının ana iş parçacığı
başka görevleri çalıştırabilir. Aynı iş parçacığını bir JavaScript
döngüsü meşgul ediyorsa kullanıcı girdilerini işleyen kod ve ekranı
çizen işlemler beklemek zorunda kalabilir. Geçen süre, sonucun ne
kadar zamanda hazırlandığını söyler. Beklerken neler olduğunu
anlamak için zaman çizelgesine bakarız.

### 9.6.1 Performans atölyesi - bekleme ve ana iş parçacığı

Atölye, **Web Studio, B salonu** etkinliğini üç yolla hazırlar.
İlkinde yerel sunucu yaklaşık 700 milisaniye (ms) bekler ve
etkinliği gönderir. İkincisinde sınırlı süre çalışan bir döngü,
ana iş parçacığında 630 ms'lik işi canlandırır. Üçüncüsünde kod
bu işi 30 ms'lik 21 dilime böler. Her iki dilim arasında kod,
daha sonraki bir görevde zamanlayıcının sonuçlandıracağı bir
promise'i bekler. Böylece başka işlere fırsat doğar. Sırada
hangi görevin çalışacağına ve ekranın ne zaman çizileceğine
tarayıcı karar verir. Döngü her adımda `await Promise.resolve()`
çalıştırırsa sonraki dilime bir mikro görevle geçer ve aynı
mikro görev denetim noktasını meşgul tutabilir. Girdilere ve
çizime fırsat vermek istediğinizde dilimleri ayrı görevlere bölün.
[HTML Standardı, olay döngüleri](https://html.spec.whatwg.org/multipage/webappapis.html#event-loops).

Şekil 6.40 üç zaman çizelgesini karşılaştırır. Uygulama her
denemenin başında ölçüm amacıyla 100 ms'lik bir zamanlayıcı
kurar. Bu süre dolduğunda geri çağrı çalıştırılmaya uygun hâle
gelir. Tarayıcı, uygun bir göreve sıra geldiğinde geri çağrıyı
çalıştırabilir. Tek uzun görevde zamanlayıcı sonuç hazırlanana
kadar bekler. Dilimlere ayrılan denemede toplam süre uzasa bile
zamanlayıcının geri çağrısı iki dilim arasında çalışabilir.
Bu ölçüm, zamanlayıcının geri çağrısına ne kadar çabuk sıra
geldiğini gösterir. Gerçek bir kullanıcı girdisini ve onu
izleyen çizimi ölçmek için o etkileşimi kaydetmek gerekir.
Chrome, ana iş parçacığında 50 ms'yi aşan görevleri uzun görev
olarak işaretler. Daha kısa dilimler tarayıcıya yanıt vermek
için daha çok fırsat tanır. Cihazın hızı ve eşzamanlı işler
sonucu etkileyebilir.
[web.dev, uzun görevleri iyileştirme](https://web.dev/articles/optimize-long-tasks).

<!-- figure:timing-workshop -->

Tarayıcı başlangıcı, zamanlayıcının geri çağrısını ve etkinlik
bilgisinin Belge Nesne Modeli'ne (DOM, *Document Object Model*)
yazıldığı anı kaydeder. `timing-app.js` dosyasında zamanlayıcının
geri çağrısındaki işaretin yanı sıra başlangıç ve sonuç için
birer `performance.mark()` çağrısı vardır. Ölçüm, başlangıç ve
sonuç işaretleri arasındaki süreyi verir. `run` denemenin adını,
`startName` ve `readyName` ise bu iki işaretin adını taşır.
Şekil 6.41, tek uzun görev denemesinin ürettiği sayıları gösterir.

```javascript
const start = performance.mark(startName);
const probeTime = new Promise(resolve => {
  timer = setTimeout(() => resolve(performance.mark(probeName).startTime), 100);
});

const event = await readEvent(mode);
eventTitle.textContent = event.title;
eventRoom.textContent = event.room;
performance.mark(readyName);
const interval = performance.measure(run, startName, readyName);
```

`interval.duration` milisaniye cinsindendir. Zamanlayıcı için
gösterilen değer, geri çağrı işaretinin `startTime` değerinden
`start.startTime` çıkarılarak bulunur. Böylece iki sayı da
aynı başlangıca göre hesaplanır. Sayfa değerleri ekranda
yuvarlayarak gösterir. Performans saati, sistem saatindeki
düzeltmelerden etkilenmeden geçen süreyi ölçtüğü için bu
karşılaştırmaya uygundur. Sonuç işareti, tarayıcı DOM'u
güncelledikten sonra kaydedilir. Ekran bu güncellemeyi henüz
çizmemiştir. İlk tıklamanın girdi kuyruğunda beklemiş
olabileceği süre de ölçüme girmez. İşaret adlarını gerçekten
kaydettiğiniz aşamalara göre seçin.
[W3C User Timing](https://www.w3.org/TR/user-timing/).
[W3C High Resolution Time, monoton saat](https://www.w3.org/TR/hr-time-3/#sec-monotonic-clock).

**Laboratuvar.** Ders deposunda `package.json` dosyasını içeren
klasörde bir terminal açın. `npm run serve:response-workshop`
komutunu çalıştırın ve terminali açık bırakın. Chrome'da
[yerel zamanlama atölyesini](http://127.0.0.1:8086/timing-tr.html)
açın. Dosyalar ve yönerge
[yanıt atölyesi klasöründedir](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall/tree/main/labs/week-06-response).
Sekmeyi görünür tutun ve denemeler sırasında yavaşlatma
ayarlarını aynı bırakın.

1. **Tek uzun görev çalıştır** düğmesine basın. Düğme yeniden
   etkinleştiğinde **Sonucu hazırlama süresi** ile
   **100 ms'lik zamanlayıcının çalıştığı an** değerlerini
   karşılaştırın. Şekil 6.41'de zamanlayıcı, çalışmaya uygun
   hâle geldikten yüzlerce milisaniye sonra, sonuç hazırlanırken
   geçen sürenin sonunda çalışır. Bu kipte etkinlik bellekte
   hazır bulunduğu için sunucuya etkinlik isteği gönderilmez.
2. Önce **Sunucuyu bekle**, sonra **Kısa dilimler çalıştır**
   düğmesine basın. Her iki denemede de zamanlayıcının
   sonuçtan çok önce çalışması beklenir. Şekil 6.42'de sunucuyu
   bekleme ve dilimli çalışma, tek döngüye yakın sürelerde
   tamamlanır. Zamanlayıcı ise çok daha erken çalışır. Kendi
   ölçümlerinizi kaydedin. Tarayıcı, cihaz ve çalışan diğer
   işlemler süreleri değiştirebilir.
3. Windows'ta `F12`, macOS'ta `Command+Option+I` ile Chrome
   Geliştirici Araçları'nı açın. **Performance** sekmesine
   geçin. **Record** düğmesine basıp üç denemeyi yeniden
   çalıştırın ve **Stop** ile kaydı bitirin. Kaydın genel
   görünümünde denemeleri sırayla seçin. **Timings** satırında
   `campus-network`, `campus-continuous` ve `campus-sliced`
   ölçümlerini bulun. Satır kapalıysa genişletin. Başlangıç,
   sonuç ve zamanlayıcı işaretleri, her denemeyi aşağıdaki
   tarayıcı etkinliğiyle aynı zaman ekseninde incelemenizi sağlar.
4. **Network** satırında `timing-event` isteğini seçip sürelerini
   inceleyin. Bekleme bölümünün geniş, aktarımın kısa olması ve
   bu sırada **Main** satırında az iş görünmesi, canlandırılan
   sunucu gecikmesine işaret eder. `campus-continuous` aralığını
   yakınlaştırıp **Main** satırındaki uzun görevi bulun. Sonra
   `campus-sliced` aralığındaki kısa görevleri ve aralarındaki
   boşlukları inceleyin. İsteği tek başına incelemek için ayrı
   **Network** panelinden `timing-event` isteğini seçip **Timing**
   sekmesini de açabilirsiniz.
   [Chrome Geliştirici Araçları, Performance başvurusu](https://developer.chrome.com/docs/devtools/performance/reference).
5. Denemeleri tekrarlayıp farkları açıklayın. Bir ölçüm kümesini
   ve gecikmenin kaynağını gösteren bir kaydı saklayın. Ağ
   denemesinde zamanlayıcı geç çalışırsa sekmenin ön planda
   olduğunu doğrulayın. Beklenen zamanlayıcı anının çevresinde
   başka işlerin çalışıp çalışmadığına **Main** satırından bakın.

<!-- media:timing-blocked -->

<!-- media:timing-comparison -->

**Beklenen kanıt.** Ağ denemesinde istek, ölçülen aralığın
büyük bölümünü kaplar ve zamanlayıcı sonuç işaretinden önce
çalışır. Tek uzun görevde ana iş parçacığı, zamanlayıcının
çalışmaya uygun hâle geldiği anda meşguldür. Zamanlayıcı
sonuç işaretinin hemen ardından çalışır. Dilimli denemede
birkaç kısa görev vardır ve zamanlayıcı bu görevlerin arasında
çalışır. Denemeler arasında bu ilişkileri karşılaştırın.
Bir değişiklik zamanlayıcının gecikmesini azaltırken toplam
süreyi biraz artırıyorsa yanıt verebilirliği ve tamamlanma
süresini ayrı ayrı değerlendirebilirsiniz. Temsilî denemeleri
karşılaştırın ve yavaş denemelere ayrıca bakın. Ortalama değer,
ara sıra ortaya çıkan uzun görevleri gizleyebilir.

## 9.7 Zaman, hata ve sıralamayı kontrollü girdi olarak test edin

Eşzamansız bir test, diğer sonuç hâlâ beklenirken uygulamaya
ilk sonucu verebilir. Böylece kullanıcının iki sonuç arasında
ne gördüğünü inceleyebiliriz. Her şey tamamlandıktan sonra
yalnızca son sayfaya bakarsanız, veriler hazır olduğu hâlde
sayfanın bir süre yükleme göstergesi gösterdiğini gözden
kaçırabilirsiniz. Sonuçların geliş sırasını, her kaynağın
hatasını ve ziyaretçiyi etkileyen görünüm durumlarını sınayın.
Bir test bir kusuru ortaya çıkardığında o adım dizisini
saklayın. *Regresyon testi* adı verilen bu denetim, sonraki
değişikliklerde aynı kusurun geri dönüp dönmediğini gösterir.
[MIT OpenCourseWare, yazılım testleri](https://ocw.mit.edu/ans7870/6/6.005/s16/classes/03-testing/).

### 9.7.1 Kontrollü sonuçlanma atölyesi - ara durumları sınayın

Kampüs Portalı etkinliğin adını gösterir ve varsa salonla ilgili
bir duyuru ekler. Önce etkinliğin kendisi gerekir. Salon
duyurusu ancak onunla birlikte anlam kazanır. İki kaynak birlikte
çalışmaya başlar ve herhangi biri önce tamamlanabilir.
Etkinlik hazır olur olmaz adını gösterin. Salon duyurusu
bekleniyorsa yüklendiğini belirtin. Duyuru alınamazsa etkinlik
ekranda kalmalı ve duyuru alanı kendi hata mesajını
göstermelidir. Etkinliğin kendisi alınamazsa etkinlik hatasını
gösterin ve salon duyurusunu gizli tutun.

Şekil 6.43 iki geliş sırasını soldan sağa izler. İlk sonuçtan
sonraki kutu bir kontrol noktasıdır. Etkinlik önce gelirse
ziyaretçi, duyuru henüz sonuçlanmadan **Web Studio** adını
görür. Duyuru önce gelirse girdi başarıyla sonuçlanmıştır,
ama görünüm hâlâ etkinliği bekler. Yalnızca son durumda
etkinlik adını denetleyen bir test, adın ne zaman göründüğünü
ayırt edemez. Uygulamada kaynakların görevleri farklıysa bu
görevleri hem ilk sonuçta hem son durumda sınayın.

<!-- figure:panel-order -->

Panel, `loadEvent` ve `loadNotice` işlevlerini girdi olarak
alır. Bu işlevlerin panele dışarıdan verilmesine *bağımlılık
enjeksiyonu* denir. Bir uygulamada bu işlevler Fetch ile
istek gönderebilir, Hiper Metin Aktarım Protokolü'nün (HTTP,
*Hypertext Transfer Protocol*) durum kodunu inceleyebilir ve
yanıt gövdesini çözümleyebilir. Atölyede işlevler, testin
denetlediği promise'leri döndürür. `Promise.withResolvers()`
her test için yeni bir promise ile ona ait `resolve` ve
`reject` işlevlerini verir. `resolve` işlevine doğrudan bir
değer verdiğinizde promise başarıyla sonuçlanır. `reject`
işlevine bir hata verdiğinizde promise reddedilir. Sonucu
bekleyen kod eşzamansız olarak devam eder. Her denemede yeni
promise'ler oluşturun ve bir hata tetiklemeden önce panelin
sonuçları beklemeye başladığından emin olun.
[ECMAScript, Promise.withResolvers](https://tc39.es/ecma262/#sec-promise.withresolvers).

`panel.test.mjs` dosyasındaki şu kontrol noktasını okuyun.
`arrange()` iki promise'i oluşturur, paneli başlatır ve
yayımlanan görünüm durumlarını sırayla saklar. Test,
etkinliğin promise'ini başarıyla sonuçlandırır. `eventDone`
ise panele ait bir promise'tir. Panel etkinliği okuyup yeni
görünümü yayımladıktan sonra tamamlanır.

```javascript
trial.event.resolve(title);
await trial.eventDone;
assert.deepEqual(trial.snapshots.at(-1), {
  event: { status: "ready", text: title },
  notice: { status: "pending" },
});
```

Bu denetim çalıştığında test henüz duyuru promise'ine
dokunmamıştır. Cihaz ne kadar hızlı olursa olsun duyuru
beklemededir. `assert.deepEqual()` iki iç içe durum nesnesini
ve etkinlik metnini denetler. Tarayıcı atölyesi de aynı
`panel.js` kodunu kullanır. Şekil 6.44–6.46, atölyede
görebileceğiniz kontrol noktalarını gösterir. Otomatik testte
güncellemeyi denetlemeden önce ilgili `eventDone` veya
`noticeDone` promise'ini bekleyin. Testin eşzamansız işlemini
döndürürseniz veya `await` ile beklerseniz Node.js test
çalıştırıcısı, işlemden sonra başarısız olan denetimleri de
görebilir. [Node.js test çalıştırıcısı](https://nodejs.org/api/test.html).

Bir geliştirici iki kaynağı `Promise.all()` ile birleştirip
yalnızca sonuç dizisini yayımlarsa etkinliğin erken göründüğü
kontrol noktası başarısız olur. Dizi ancak iki girdi de
başarıyla sonuçlandığında oluşur. İsteğe bağlı promise
reddedildiğinde birleşik promise de reddedilir.
`Promise.allSettled()` iki sonucu da verir ama birleşik sonuç
için yine iki girdinin tamamlanması gerekir. Bu arayüz,
ayrı ayrı güncelleme gerektirir. Atölye sayfası
`Promise.all()` çağrısını yalnızca iki sonuç işleyicisi de
görünümü yayımlamayı bitirdiğinde yeni denemeyi açmak için kullanır.

**Laboratuvar.** Ders deposunda `package.json` dosyasını
içeren klasörden `npm run serve:response-workshop` komutunu
çalıştırın. Terminal açık kalsın. Tarayıcıda
[yerel test atölyesini](http://127.0.0.1:8086/panel-tr.html) açın.
Kodlar ve yönergeler
[yanıt atölyesi klasöründedir](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall/tree/main/labs/week-06-response).
Yerel sunucu sayfanın dosyalarını iletir. Canlandırılan iki
kaynak tamamen sayfanın içinde çalışır ve bir uygulama
programlama arayüzüne (API, *Application Programming Interface*)
istek göndermez.

1. **Denemeyi başlat** düğmesine basın. **Kontrollü girdiler**
   bölümünde iki kaynak da bekliyor olmalıdır. Ziyaretçi
   görünümü etkinliği bekler ve duyuruyu gizler.
   **Etkinliği getir** düğmesine basıp burada durun. Şekil 6.44
   bu kontrol noktasını gösterir. Duyuru hâlâ yüklenirken
   etkinlik adı görünür.
2. **Duyuruyu hatayla bitir** düğmesine basın. Sonucu Şekil
   6.45 ile karşılaştırın. İki girdi de sonuçlanmıştır.
   Yalnızca duyuru hatası görünür ve **Web Studio** ekranda
   kalır. Görünüm listesinin son iki satırı, her sonuçtan
   sonra ziyaretçinin ne gördüğünü gösterir.
3. Yeni bir deneme başlatın. Etkinlik düğmelerine dokunmadan
   **Duyuruyu getir** düğmesine basın. Şekil 6.46'da duyuru
   girdi tarafında başarıyla sonuçlanmış, ziyaretçi tarafında
   gizli kalmıştır. **Etkinliği getir** düğmesine basın.
   Şimdi etkinlik ve duyuru birlikte görünür.
4. Duyurunun önce geldiği denemeyi tekrarlayın. Ardından
   **Etkinliği hatayla bitir** düğmesine basın. Etkinlik
   hatası görünmeli, duyuru gizli kalmalıdır. Bir deneme
   daha başlatıp önce duyuruyu hatayla bitirin, sonra
   etkinliği getirin. Etkinlik geldiğinde yanında duyuru
   hatası da görünür.
5. Aynı ders klasöründe ikinci bir terminal açın.
   `node --test labs/week-06-response/panel.test.mjs` komutunu
   çalıştırın. Çıktıda dört testin de geçtiğini ve hata
   olmadığını görmelisiniz. İlk adımdaki ara durumu denetleyen
   testi bulun. Ara durum denetimini ve ondan sonra duyuru
   promise'ini sonuçlandıran satırı gösterin.

<!-- media:panel-event-first -->

<!-- media:panel-notice-failed -->

<!-- media:panel-notice-first -->

**Beklenen kanıt.** Etkinliğin önce geldiği ve duyurunun
başarısız olduğu senaryoyla, önce duyurunun geldiği ve
etkinliğin de başarıyla sonuçlandığı senaryonun görünüm
kayıtlarını teslim edin. İlkinde görünüm önce etkinliği
bekler, sonra etkinliği yüklenen duyuruyla gösterir, en
son da etkinliği duyuru hatasıyla birlikte gösterir.
İkincisinde duyuru hazır olunca görünüm beklemede kalır.
Etkinlik gelince ikisi birlikte görünür. İki ara durum,
testin neden belirli bir güncellemeyi beklemesi ve ikinci
promise'i sonuçlandırmadan önce görünümü incelemesi
gerektiğini gösterir.

**Testin sınırını seçin.** Kontrollü promise, uygulamanın
bir sonucu nasıl yorumladığını ayrı olarak incelemeyi
sağlar. Yeniden deneme politikasını sınarken de bir gecikme
işlevi verip gerçekten beklemek yerine istenen süreyi
kaydedebilirsiniz. Yanıt alanlarını, gövde okumayı ve iptali
sınamak için önceki atölyedeki gibi yerel bir HTTP sunucusu
kullanın. Kullanıcı işlemleri, klavye odağı ve görünen
durumlar için gerçek bir tarayıcı testi ekleyin.
Bu testte gözlenebilir bir durumu veya olayı bekleyin.
Takılı kalan bir testi yakalamak için de bir üst süre
sınırı koyun. Sabit bir bekleme, tarayıcının ne zaman
hazır olacağını tahmin eder. Kontrollü girdi veya gözlenebilir
bir tamamlanma ise denetimin ne zaman yapılacağını gösterir.
[Playwright, tarayıcı durumuna göre denetim](https://playwright.dev/docs/best-practices#use-web-first-assertions).

---

# 10. Hata ayıklama kliniği

**Tablo 6.7 - Belirti, olası anlam ve ilk kanıt**

| Belirti | Olası anlam | İlk kanıt |
|---|---|---|
| `await is only valid...` | async işlev veya modül bağlamı yok | script etiketi ve işlev |
| `Unexpected token < in JSON` | JSON yerine HTML çözüldü | status, Content-Type, preview |
| 404 fetch fulfilled | status denetlenmedi | `response.status`, `response.ok` |
| spinner bitmiyor | cleanup atlandı veya promise pending | debugger ve Network |
| eski arama yeniyi eziyor | stale-response yarışı | istek zaman çizelgesi ve kimlik |
| iptal outage gibi gösteriliyor | `AbortError` yanlış sınıflandı | signal ve error name |
| CORS Console hatası | sunucu okuma izni vermedi | origin, preflight ve başlıklar |
| `no-cors` status 0 | opaque yanıt | `response.type` |
| `[object Object]` depolandı | JSON serialization yapılmadı | Application paneli |
| sayfa tepkisiz | uzun eşzamanlı iş/microtask açlığı | Performance long task |

---

Tablo 6.7'yi bir başlangıç noktası olarak kullanın. Konsolda
gördüğünüz mesajı Network, Sources, Application veya Performance
panelindeki kanıtla karşılaştırın. Aynı belirti farklı
sorunlardan kaynaklanabilir.

## 10.1 Yanıt tanılama atölyesi - son adresi izleyin

Bir öğrencinin Kampüs Portalı'ndaki etkinlik listesinin kaybolduğunu
bildirdiğini düşünün. Size durum kodu `200` olan bir istek
gösteriyor. Bu kod, sunucunun bir isteği HTTP düzeyinde başarıyla
yanıtladığını bildirir. Etkinlik okuyucusuna hangi yanıtın ulaştığını
ayrıca saptamanız gerekir. Konsolda bir JSON hatası görürseniz
Tablo 6.7'deki kanıtlarla başlayın. Önce istenen adresi, durum kodunu
ve yanıt başlıklarını okuyun. Ardından son adresteki yanıtı inceleyin
ve içeriğini etkinlik okuyucusunun beklentileriyle karşılaştırın.

Şekil 6.47 bu atölyede HTML yanıtı almanın iki yolunu gösterir.
İlkinde uygulama etkinlik listesini ister. Sunucu `302 Found`
durum kodunu ve `Location` başlığında `/clinic-sign-in` yolunu
gönderir. Fetch, varsayılan yönlendirme kipinde bu adresi izler.
Yerel gösterim sayfası `200` durumuyla bir HTML belgesi gönderir.
Fetch, uygulamaya son yanıtı verir. Bu yanıtta `redirected` değeri
`true` olur ve `response.url` son adresi verir. Yönlendirme Fetch
isteğinin içinde gerçekleştiği için tarayıcının açık sekmesi
atölye sayfasında kalır.
[RFC 9110, 302 Found](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.4.3).
[MDN, Response.redirected](https://developer.mozilla.org/en-US/docs/Web/API/Response/redirected).

İkinci yolda etkinlik adresinin kendisi, genel gezinme sayfasını
`200` durumuyla döndürür. İstenen adresle son adres aynıdır.
Bu senaryo, uygulama programlama arayüzüne (API, *Application
Programming Interface*) ayrılmış bir adresi genel sayfa
işleyicisinin yanıtladığı bir siteyi canlandırır. İki yol da
aynı medya türü denetiminde durur. Hangi rotayı inceleyeceğinizi
yönlendirme zinciri belirler. Yönlendirme varsa API isteğinin
neden bir sayfa adresine gönderildiğini araştırın. Doğrudan HTML
yanıtında ilk API yolunu hangi işleyicinin karşıladığına bakın.
Atölyede iki HTML yanıtını da yerel ders sunucusu verir.

<!-- figure:clinic-response-paths -->

İstek başlığı `Accept: application/json`, istemcinin hangi
gösterimi istediğini söyler. Sunucunun gönderdiği türü görmek
için yanıtın `Content-Type` başlığına bakın. Okuyucuda
`response.ok` başarılı bir HTTP durumunu denetler. Medya türü
denetimi ise bu uç nokta için `application/json` türünü arar.
Sunucu, türün yanına `charset=utf-8` gibi bir parametre ekleyebilir.
Denetim, noktalı virgülden önceki türü karşılaştırır. Başka
API'ler farklı medya türleri tanımlayabilir. Denetimi uç noktanın
sözleşmesine göre yazın.
[Fetch Standardı, Response](https://fetch.spec.whatwg.org/#response-class).

Bölümün önceki atölyelerinde kullanılan `lifecycle.js` okuyucusunun
şu satırlarını inceleyin. Atölye iki denetimden önce yanıt bilgilerini
kaydeder. Şekil 6.48–6.51, yerel sunucuya yapılan deneme isteklerinde
programın gözlediği değerleri gösterir.

```javascript
const contentType = response.headers.get("Content-Type");
// The workshop records the status, final address, and redirect flag here.
if (!response.ok) throw new ResponseProblem("http", String(response.status));
const mediaType = (contentType ?? "").split(";")[0].trim().toLowerCase();
if (mediaType !== "application/json") {
  throw new ResponseProblem("media", mediaType || "(none)");
}
```

İki denetim de geçilirse `response.json()` gövdeyi okur ve
JavaScript Nesne Gösterimi (JSON, *JavaScript Object Notation*)
metnini çözümler. Bu sırada bir sözdizimi hatası oluşursa
gövde baytları geçerli bir JSON değeri oluşturamamıştır.
*Sözleşme hatası* ise çözümlemeden sonra ortaya çıkar. Çözümlenen
değer geçerli JSON olabilir, ancak alan adları veya değer
türleri yanlış olabilir. Bu okuyucu bir `events` dizisi ve
her etkinlikte boş olmayan `id` ve `title` metinleri bekler.
`title` yerine `name` alanı içeren bir nesne denetimi geçemez.
Boş bir `events` dizisi sözleşmeyi karşılar ve boş sonuç
verir. Bu durumların her birine uygun mesajı ve düzeltmeyi
seçin. [MDN, Response.json()](https://developer.mozilla.org/en-US/docs/Web/API/Response/json).

**Laboratuvar.** Ders deposunda `package.json` dosyasını içeren
klasörde bir terminal açın ve `npm run serve:response-workshop`
komutunu çalıştırın. Terminali açık bırakın. Chrome veya Edge'de
[yerel yanıt tanılama atölyesini](http://127.0.0.1:8086/clinic-tr.html)
açın. Malzemeler
[yanıt atölyesi klasöründedir](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall/tree/main/labs/week-06-response).
Geliştirici Araçları'nı açıp **Network** sekmesine geçin. Süzme
kutusuna `clinic-` yazın. Her denemenin isteklerini tek başına
görmek için arada **Clear** düğmesini kullanın. Bir isteği
seçtiğinizde **Headers** sekmesinde durum kodunu ve başlıkları,
**Response** sekmesinde gövdeyi inceleyin. Sayfadaki **Gözlenen
yanıt** kutusu, aynı isteğin JavaScript tarafından görülen
bilgilerini gösterir.
[Chrome Geliştirici Araçları, Network başvurusu](https://developer.chrome.com/docs/devtools/network/reference).

1. Önce **Etkinlik listesi** ile başarılı bir örnek oluşturun.
   Network sekmesinde isteği bulun. Okuyucu **Web Studio**
   adını gösterir. İsteğin `Accept` başlığıyla yanıtın
   `Content-Type` başlığını karşılaştırın. İstenen yolla son yol
   aynıdır ve JSON çözümleme tamamlanır.
2. **HTML sayfasına yönlendirme** örneğini çalıştırın. Network
   sekmesinde iki satır da görünür kalsın. İlk satırı seçip
   **Headers** içinde `302` durumunu ve `Location` başlığını
   bulun. Ardından oturum açma sayfasına ait satırı seçip
   `200` durumunu ve HTML gövdesini inceleyin. Son yolu ve
   **Yönlendirme izlendi** değerini Şekil 6.48 ile karşılaştırın.
   Okuyucu JSON çözümlemeye başlamadan durur.
3. **İlk adreste HTML** örneğini çalıştırın. Şekil 6.49'da medya
   türü ve son `200` kodu önceki örnekle aynıdır. HTML'nin
   doğrudan ilk adresten geldiğini ve Network sekmesinde tek
   istek göründüğünü doğrulayın. Bu kez hangi sunucu
   işleyicisini inceleyeceğinizi kanıta dayanarak açıklayın.
4. Önce **Eksik etkinlik rotası**, sonra **Yanlış alan adları
   içeren JSON** örneğini çalıştırın. İlkinde hata gövdesi
   JSON olsa da okuyucu `404` durumunda durur. İkincisinde
   durum kodu ve medya türü denetimleri geçilir. JSON
   çözümleme tamamlanır. Ham yanıt gövdesinden `name`
   alanını bulun. Şekil 6.50, başarılı çözümlemeden
   sonra ortaya çıkan sözleşme hatasını gösterir.
5. **Geçerli boş liste** örneğini çalıştırın. Sayfa önceki
   hatadan çıkar ve geçerli, boş bir liste bildirir. Şekil
   6.51'de çözümlemenin tamamlandığını doğrulayın.
   **Etkinlik listesi** örneğini tekrar çalıştırıp başlığı
   görün. Ders deposunun ana klasöründe başka bir terminal
   açıp `node --test labs/week-06-response/clinic.test.mjs`
   komutunu çalıştırın. Dört test de geçmelidir.

<!-- media:clinic-redirect -->

<!-- media:clinic-fallback -->

<!-- media:clinic-shape -->

<!-- media:clinic-empty -->

**Beklenen kanıt.** Her örnek için istenen ve son yolları, son
durum kodunu, medya türünü ve başarısız olan ilk denetimi yazın.
İki HTML örneği de medya türü denetiminde durur. Yönlendirilen
örnekte fazladan bir `302` yanıtı ve son adımda oturum açma
sayfasının yolu vardır. Doğrudan HTML örneğinde ilk adrese
giden tek istek görünür. Eksik rota durum kodu denetiminde,
yanlış alan ise çözümlemeden sonraki sözleşme denetiminde
durur. Dolu ve boş listeler bütün denetimlerden geçer.
Raporunuzda her neden için onu aynı son durum koduna sahip
başka bir örnekten ayıran bir gözlem belirtin.

## Temeller laboratuvarı 6 - Beklemeyi, eksik kaynağı ve toparlanmayı ayırın

**Eksik dosyayı dene** düğmesine basın. Network panelinde `404` yanıtını inceleyin. Belgeyi yeniden açmadan **Veriyi yeniden yükle** düğmesine basın. Fetch API, sunucu bir HTTP hata kodu gönderdiğinde genellikle bir yanıt nesnesi döndürür. Burada dosyanın bulunamadığını `response.ok` denetimi ayırt eder. Bağlantı veya ayrıştırma başarısız olursa kod `catch` bloğuna geçer. Filtrenin sıfır sonuç vermesi bunlardan farklıdır.

Kod her yeni yüklemede bir `AbortController` oluşturur. Önceki isteği iptal eder ve arayüzü güncellemeden önce yanıtın hâlâ güncel isteğe ait olup olmadığını denetler. İstekler peş peşe başladığında eski sonucun yeni durumu ezmesi böylece önlenir. Bekleme mesajını derste daha rahat göstermek için Network panelinden bağlantıyı yavaşlatın. Hızlı bir yanıtta mesajın tek bir ekran görüntüsüne yansımaması, bekleme durumunun bulunmadığını göstermez.

[Temeller laboratuvarındaki](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall/tree/main/labs/foundations-clinic) bu adımın tarayıcı çıktısı için ekteki Şekil C.1 ve Şekil C.3 görsellerine bakın.

# 11. Alıştırmalar

1. İlk sıralama örneğinin çıktısını gerekçelendirin.
2. Sıfır gecikmeli timer'ın neden geçerli işlevi kesemediğini açıklayın.
3. Microtask starvation örneği ve görünür etkisini verin.
4. Host paralelliği ile ana thread JavaScript'ini ayırın.
5. Promise durumlarını ve izinli geçişleri çizin.
6. Fulfilled ve resolved farkını açıklayın.
7. `response.json()` sonucunu return etmeyen zinciri onarın.
8. Catch'in reddi nasıl başarıya çevirebildiğini açıklayın.
9. `finally` parametresini ve sonuç akışını açıklayın.
10. `all`, `allSettled`, `any`, `race` için uygun kullanım seçin.
11. Promise zincirini `async`/`await` ile yeniden yazın.
12. `await` sırasında neyin durduğunu açıklayın.
13. Bağımsız 700 ve 900 ms isteklerin ardışık/eşzamanlı süresini hesaplayın.
14. Top-level await için doğru ve riskli örnek verin.
15. Fetch'in neden 404'te normalde reddedilmediğini açıklayın.
16. Status'u koruyan `checkStatus` yazın.
17. `Content-Type` denetiminin yararını açıklayın.
18. JSON'un doğrudan korumadığı beş JavaScript yapısı sayın.
19. String `id` alanlı nesne dizisini doğrulayın.
20. `URL` ile `/api/events?category=arts&limit=10` oluşturun.
21. Offline, 503, bozuk JSON ve eksik `title` durumlarını sınıflandırın.
22. Empty ve error için karışmayan mesajlar tasarlayın.
23. POST'u iptal etmenin sunucu işlemini neden geri almadığını açıklayın.
24. A-B yarışında request-id denetimini yerleştirin.
25. Taban 300 ms, tavan 2000 ms için 0-4 gecikmeleri hesaplayın.
26. Jitter'ın neden yararlı olduğunu açıklayın.
27. GET veri ve POST ödeme için tekrar kararını karşılaştırın.
28. Same-origin erişim ile CORS izinli erişimi karşılaştırın.
29. Preflight'ın ne sorduğunu ve ne yapmaması gerektiğini açıklayın.
30. `no-cors` neden JSON okuyucuyu onarmaz?
31. Credentialed CORS koşullarını yazın.
32. Dört gereksinim için bellek, session, local veya IndexedDB seçin.
33. Local storage'dan string dizisini savunmacı okuyun.
34. Local storage neden rezervasyonu kanıtlayamaz?
35. `storage` olayının alıcılarını açıklayın.
36. Büyük Web Storage işlemlerinin etkisini açıklayın.
37. Loading, empty, error, ready, stale için state tasarlayın.
38. `Unexpected token <` için kanıt toplama planı yazın.
39. Bir stream chunk'ının neden bir JSON öğesi olmadığını açıklayın.
40. Campus Hub yenileme için tam hata ve iptal politikası tasarlayın.
41. `unhandledrejection` olayının neyi kanıtladığını ve neyi onarmadığını açıklayın.
42. `Promise.any` rejection ile `Promise.race` rejection davranışını karşılaştırın.
43. `bodyUsed` değerini gösterin ve `clone()` çağrısını tek güvenli noktaya yerleştirin.
44. View-lifetime ve timeout iptalini nedeni koruyarak birleştirin.
45. Odağı gereksiz taşımadan erişilebilir loading, success, empty ve error duyuruları tasarlayın.
46. `Authorization` taşıyan cross-origin JSON `POST` için preflight kararını ve incelenecek kanıtı yazın.
47. Network'te görünen response başlığının koddan neden okunamayabileceğini açıklayın.
48. Geçerli bellek seçimini kaybetmeden ve yanlış “kaydedildi” demeden `QuotaExceededError` işleyin.
49. `navigator.storage.estimate()` sonucunun neden yaklaşık olduğunu açıklayın.
50. B isteğini A'dan önce sonuçlandırıp A'nın yeni sonucu ezemediğini kanıtlayan deterministik test tasarlayın.
51. Atölyede veri isteğinin durumu 200, gövde ise duraklatılmış. Hangi promise başarıyla sonuçlandı? Çizimden önce daha ne gerekir?
52. Gövdeyi tamamlatma isteğinin 204 yanıtı, geçerli boş etkinlik listesi ve geçersiz JSON taşıyan 200 arasındaki farkı açıklayın.
53. Başlıklar geldikten sonra, `json()` beklerken kullanıcı iptal ediyor. Sayfa neyi bildirmeli? Neden sözdizimi hatası değildir?
54. A'yı başlatıp başlıklarını alan, sonra B'ye geçen ve A'nın geç kalan hatasının veya temizliğinin B'yi değiştirmediğini kanıtlayan bir test tasarlayın.
55. B sekmesi boş tercih listesini kopyalıyor. Ardından A sekmesi
    `["robotics"]` dizesini yazıyor. B, Web etkinliğini önceki kopyadan
    kaydediyor. A'nın `oldValue`, `newValue` ve etkinlik listesinde
    ne göreceğini tahmin edin.
56. İki sekme de boş listeyi okuyor. Ardından her biri kendi etkinliğini
    içeren bir dizi yazıyor. Yazmadan hemen önce okumanın hangi sırada
    iki kaydı koruduğunu ve neden her sırada bunu güvenceye alamadığını
    açıklayın.
57. Bir sekme atölye anahtarını siliyor. Olayı alan sekme neden
    `newValue === null` bildirirken arayüzde `[]` gösterir?
58. 503 yanıtı 900 milisaniye sonra geliyor ve `Retry-After: 5`
    başlığını taşıyor. Beş saniyelik bütçenin yeniden denemeye yetip
    yetmediğini ve sonucun kullanıcıya nasıl bildirileceğini açıklayın.
59. Atölyedeki 404 yanıtını, 15 saniye bekleme isteyen 429 yanıtını
    ve art arda gelen iki 503 yanıtını karşılaştırın. Her birinde
    işlemi ilk durduran kuralı yazın ve GET isteklerini sayın.
60. Bekleme sırasında iptal edildiğinde ikinci isteğin gönderilmediğini
    kanıtlayan bir tarayıcı testi tasarlayın. Durum iletisi dışındaki
    kanıtı belirtin.
61. Önce A, sonra B başlıyor. B, Web Studio'yu gösterdikten sonra A
    Robotics Night verisiyle tamamlanıyor. Tam koruma olduğunda ve
    olmadığında hangi etkinliğin ekranda kalacağını tahmin edin.
62. B beklerken A'nın başarılı sonucu ekrana yazılmıyor, ancak
    meşgul özniteliği `false` oluyor. Hangi yazmanın bu duruma yol
    açmış olabileceğini ve hatayı yeniden üreten bir testi açıklayın.
63. Eski bir istek hangi temizlik işlemlerini hâlâ yapabilir?
    Hangileri görünümün sahibi olmayı gerektirir? Her biri için
    bir örnek verin.
64. Bir parça `C3` ile bitiyor. Sonraki parça `B6` ile başlıyor.
    İkinci parça gelmeden önce çözücünün ve satır tamponunun ayrı
    ayrı neyi tuttuğunu açıklayın.
65. İki geçerli satır ekranda göründükten sonra akış,
    `{"id":"x","title":"Music Lab"}` metniyle sona eriyor. Sonunda
    satır sonu yok. Görünümü tahmin edin ve son nesnenin neden
    tamamlanmamış kayıt sayıldığını açıklayın.
66. Kayıtların taşıma katmanının parça boyutlarından bağımsız
    üretildiğini gösteren bir test tasarlayın. Çok baytlı bir
    karakter ve CRLF kullanın.
67. Sınır iki, girdi sırası A, B, C, D. A beklerken B hatayla
    sonuçlanıyor. Ardından hangi iş başlar ve o iş başlayınca
    kaç yükleme etkin olur?
68. C, A'dan önce sonuçlanıyor. Havuzun C'yi hemen bildirmesine
    rağmen sonuç dizisinde A'nın neden C'den önce gelebildiğini açıklayın.
69. Kullanıcı, iki yerlik ve dört işlik havuzda A ile B
    başladıktan sonra iptal ediyor. A ile B'nin sonuçlarını
    C ile D'ninkilerden arayüz ve Network kaydı üzerinden nasıl ayırt edersiniz?
70. Her sayfasında iki kayıt bulunan bir akışın önizlemesi ilk üç
    kaydı gösteriyor. İstekleri ve aktarılan kayıtları sayın.
    Üçüncü isteğin ne zaman başlayacağını açıklayın.
71. İkinci sayfa iki geçerli kayıt döndürüyor ve kendisini getirmek
    için kullanılan belirteci tekrarlıyor. Yineleyicinin tamamı
    okunduğunda görünümü ve istek sayısını açıklayın.
72. Bir sayfada boş etkinlik dizisi ve boş olmayan bir devam
    belirteci bulunuyor. Üretecin ne yapacağını ve sürekli farklı
    belirteçler gelirse hangi denetimin işlemi sınırlayacağını açıklayın.
73. Atölyede A salonu ve Fetch'in `200` durum kodu görünüyor.
    Sunucu `304` gösteriyor ve etkinlik için GET sayısı artmış.
    Salon bilgisinin nereden geldiğini ve bu bilgiyi hangi yanıtın
    taşıdığını açıklayın.
74. Eski denemede B salonunu yayımladıktan sonra etkinlik adresini
    yeni bir `run` değeriyle açarsanız hangi salonu ve kaç GET
    isteği görürsünüz? Eski adresi doğrulama sonucuyla karşılaştırın.
75. Bir dizin 60 saniye boyunca yeniden kullanılabilir. Salon
    değişikliği duyurusunun ise her okumadan önce doğrulanması
    gerekir. İkisi için birer önbellek politikası seçin. İkinci
    politikada varlık etiketinin nasıl işe yaradığını açıklayın.
76. İki deneme yaklaşık 700 ms'de bitiyor. A denemesinde
    zamanlayıcı 105. milisaniyede çalışıyor ve Network satırında
    yanıt bekleyen bir istek var. B denemesinde zamanlayıcı
    700. milisaniyede çalışıyor ve Main satırında tek bir uzun
    görev görülüyor. Her iki durumda neyi araştırırsınız?
77. Bir geliştirici dilimlerin arasında `await Promise.resolve()`
    kullanıyor. Zamanlayıcıya ne olabileceğini tahmin edin ve iki
    yaklaşım arasındaki zamanlama farkını açıklayın.
78. `ready` işareti, `textContent` değerine atama yapıldıktan
    sonra kaydediliyor. Bir geliştirici ölçülen aralığı, fiziksel
    tıklamadan ekrana çizime kadar geçen süre olarak sunuyor.
    Bu sonuca varmadan önce hangi kanıtı toplarsınız?
79. Etkinlik ve duyuru sonunda başarıyla sonuçlanıyor.
    Etkinliği göstermek için iki sonucun da gelmesini
    bekleyen bir sürümü ortaya çıkaracak adım ve denetim
    sırasını yazın.
80. Etkinlik reddedilmeden önce duyuru başarıyla sonuçlanıyor.
    Her tamamlanmadan sonra test neyi denetlemelidir? Yalnızca
    en sonda başlığı denetlemenin hangi kusuru kaçırabileceğini
    açıklayın.
81. Bir yeniden deneme testi üç saniye bekliyor, ardından
    `fetch()` çağrılarını sayıyor. Birim testinde bu
    beklemeyi nasıl kaldıracağınızı ve hangi davranış için
    ayrı bir bütünleştirme testi gerektiğini açıklayın.
82. İki etkinlik isteğinde son durum kodu `200`, medya türü
    `text/html` görünüyor. İlkinde `redirected === true`
    ve son yol `/clinic-sign-in`. İkincisi ise ilk API
    adresinde sonlanıyor. Network sekmesinde neler
    görürsünüz? Her durumda önce hangi rotayı incelersiniz?
83. İlk yanıtın gövdesi geçerli JSON içeriyor. Etkinlik
    nesnesinde `title` yerine `name` var. İkinci yanıtın
    JSON metni dizinin ortasında kesiliyor. İki durumda da
    ilk başarısız denetimi ve bunları ayıran kanıtı açıklayın.
84. Bir etkinlik uç noktası `404` durumuyla `error` alanı
    içeren geçerli bir JSON nesnesi döndürüyor. Bir diğeri
    `200` durumuyla `{"events":[]}` döndürüyor. İstemci
    her durumda ne göstermeli? İki sonucun neden ayrılması
    gerektiğini açıklayın.

---

# 12. Gerekçeli yanıtlar

## Yanıt 1

Sıra A, B, C, D'dir. A ve B geçerli script task'ındadır. Promise reaction
microtask, timer ise sonraki task'tır. Yığın boşalınca önce microtask denetim
noktası tamamlanır. Sıfır milisaniye yalnızca uygunluk zamanını etkiler.

## Yanıt 2

JavaScript çalışan işlevi timer için yarıda kesmez. Callback ancak geçerli task ve
microtask denetimi tamamlandıktan sonra seçilebilir.

## Yanıt 3

Kendi devamını sürekli `queueMicrotask` ile ekleyen kod kuyruğu boşaltmaz;
kullanıcı olayı ve çizim gecikir. İş sınırlandırılmalı veya uygun task sınırında
yield edilmelidir.

## Yanıt 4

Tarayıcı ağı geçerli JavaScript yığını dışında yürütebilir; sonucu işleyen
callback yine ilgili agent'ta tek iş olarak çalışır. Worker olmadan uygulama
JavaScript'i otomatik paralelleşmez.

## Yanıt 5

Promise pending başlar ve bir kez fulfilled ya da rejected olur. Son iki durum
settled'dır; geri dönüş yoktur.

## Yanıt 6

Fulfilled nihai değer durumudur. Resolved, promise'in kaderinin belirlenmiş olması
ve başka pending promise'i izleyebilmesi demektir.

## Yanıt 7

`.then((response) => response.json())` yazın veya blok içinde
`return response.json();` kullanın. Aksi hâlde sonraki adım `undefined` alır.

## Yanıt 8

Catch log yazıp normal dönerse dönen promise o değerle fulfilled olur. Giderme
tamamlanmadıysa hatayı yeniden fırlatın.

## Yanıt 9

`finally` değer veya hata nedeni almaz. Normal biterse önceki sonuç geçer; kendi
hatası varsa yeni ret olur.

## Yanıt 10

Tüm zorunlu sonuçlar için `all`, bütün rapor için `allSettled`, ilk başarı için
`any`, ilk settlement için `race` seçilir.

## Yanıt 11

```js
try {
  const response = await fetch(url);
  const data = await response.json();
  render(data);
} catch (error) {
  renderFailure(error);
}
```

Promise modeli korunur; üretim kodu ayrıca `response.ok` denetler.

## Yanıt 12

Çevreleyen async işlev askıya alınır. Tarayıcı, olay döngüsü ve diğer uygun işler
durmaz.

## Yanıt 13

Ardışık yaklaşık 1600 ms, bağımsız ve birlikte başlayan işler yaklaşık 900 ms
sürer. Ölçüm overhead'den etkilenebilir.

## Yanıt 14

Küçük zorunlu modül verisi geçerli örnektir. Çok modülün içe aktardığı yerde
yavaş uzak istek, bütün modül grafiğini geciktiren riskli örnektir.

## Yanıt 15

404 tamamlanmış HTTP alışverişidir ve Response üretir. Uygulama `ok` veya
`status` denetlemelidir.

## Yanıt 16

Non-ok durumda status'u alan Error üretip fırlatın; böylece 404, 429 ve 503
sonraki katmanda ayırt edilebilir.

## Yanıt 17

HTML hata sayfasını JSON olarak çözmeye çalışmadan önce temsil uyumsuzluğunu
tanımlar; incelemeyi URL, route, proxy ve sunucuya yöneltir.

## Yanıt 18

`undefined`, function, `BigInt`, `Map`, `Set`, Date kimliği ve cyclic graph
örneklerdir. Date string olabilir ama otomatik olarak Date nesnesine dönmez.

## Yanıt 19

`Array.isArray(value)` ve `value.every(item => item && typeof item === "object"
&& typeof item.id === "string")` koşullarını uygulayıp başarısızlıkta TypeError
fırlatın.

## Yanıt 20

`new URL("/api/events", location.origin)` oluşturup `searchParams.set` ile
`category` ve `limit` ekleyin. Bu yöntem escaping'i güvenli yönetir.

## Yanıt 21

Offline aktarım; 503 HTTP outcome; bozuk JSON representation; eksik `title` data
contract hatasıdır.

## Yanıt 22

Empty: “İstek başarılı, fakat etkinlik yok.” Error: “Etkinlikler yüklenemedi;
bağlantıyı denetleyip tekrar deneyin.” İlki bilinen sıfırı, ikincisi belirsizliği
anlatır.

## Yanıt 23

İptal istemcinin beklemesini durdurur. İstek sunucuya ulaşıp commit edilmiş
olabilir. Mutation için idempotency veya request kimliği gerekir.

## Yanıt 24

Beklemeden önce `const mine = ++requestNumber`; dönüşte yalnızca
`mine === requestNumber` ise durumu yazın. B başlayınca A'nın numarası eskir.

## Yanıt 25

Ham sıra 300, 600, 1200, 2000, 2000 ms'dir. 2400 ve sonrası tavanla kesilir;
jitter daha sonra uygulanır.

## Yanıt 26

Jitter aynı anda hata alan istemcilerin aynı anlarda yeniden yüklenmesini azaltır;
iyileşen hizmet üzerindeki dalgayı dağıtır.

## Yanıt 27

GET veri isteği sınırlı politikayla çoğunlukla güvenle tekrarlanabilir. Ödeme POST'u
idempotency key ve sunucu sözleşmesi olmadan çift ücret üretebilir.

## Yanıt 28

Same-origin okuma normal tarayıcı politikasıyla mümkündür. Cross-origin yanıtı
okumak için yanıtlayan sunucu CORS izni vermelidir.

## Yanıt 29

`OPTIONS` preflight origin, method ve header iznini sorar; asıl business işlemini
gerçekleştirmez.

## Yanıt 30

`no-cors` opaque yanıt üretir; JSON gövdesi, status ve başlıklar okunamaz. Sunucu
izin vermeli veya kontrol edilen aynı-origin sunucu aracılığı kullanılmalıdır.

## Yanıt 31

İstemci `credentials: "include"`; sunucu tam origin ve
`Access-Control-Allow-Credentials: true` kullanır. Wildcard geçersizdir; cookie
ve CSRF politikası ayrıca uygulanır.

## Yanıt 32

Geçerli controller bellek; tek sekme formu session; küçük tema veya kaydedilen
kimlik local; büyük sorgulanabilir offline katalog IndexedDB için uygundur.

## Yanıt 33

`getItem` sonucunu `?? "[]"` ile parse edin; array ve bütün elemanların string
olduğunu doğrulayın; hata veya bozuk biçimde boş Set döndürün.

## Yanıt 34

Local storage kullanıcı ve same-origin script tarafından değiştirilebilir, ortak
kontenjanı güncellemez ve yetki kanıtlamaz. Yalnızca yerel tercihtir.

## Yanıt 35

Değişiklikten etkilenen diğer same-origin belgeler olayı alır; yazan belge kendi
yazısı için almaz ve kendi state'ini doğrudan günceller.

## Yanıt 36

Web Storage eşzamanlıdır; büyük serialization ve I/O ana thread'i işgal ederek
giriş ve çizimi geciktirir. Büyük veri için IndexedDB seçilir.

## Yanıt 37

`{ phase, data, error, lastUpdatedAt, requestId }` yararlı modeldir. `phase` idle,
loading, empty, error, ready veya stale olabilir; tazelik veriden ayrı tutulur.

## Yanıt 38

Request URL, status, Content-Type, response preview, redirect ve initiator
incelenir. `<` çoğu zaman HTML login, 404 veya fallback sayfasını gösterir.

## Yanıt 39

Chunk sınırını buffering ve timing belirler; JSON token'ı bölünebilir veya bir
chunk birden çok öğe taşıyabilir. Akış için açık framing ve incremental decoder
gerekir.

## Yanıt 40

Campus Hub önceki GET'i iptal etmeli, request id artırmalı ve yalnızca güncel
sonucu yazmalıdır. Abort beklenen; aktarım/CORS unavailable; non-ok HTTP status;
yanlış medya representation; eksik alan contract; sıfır kayıt empty success olarak
sınıflanır. UI loading ve retry göstermeli, stale veri varsa etiketlemeli, güvenli
GET retry'larını jitter ve sınırla uygulamalı, `Retry-After` değerine uymalı ve
özel veriyi loglamamalıdır. POST için ayrı idempotency politikası gerekir.

## Yanıt 41

Olay, host denetim yaptığı sırada rejection'ın işleyicisiz kaldığını kanıtlar.
Eksik sahipliği buldurur; fakat hangi bileşenin retry göstereceğini, iptali
sessizce geçeceğini veya stale veriyi koruyacağını bilemez. Kaynak özellikte
`await`, `return` ya da açık `catch` ile onarın; global olayı tanı için saklayın.

## Yanıt 42

`Promise.any` ancak bütün girdiler reddedildiğinde, bütün nedenleri taşıyan
`AggregateError` ile reddedilir. `Promise.race` ilk settlement'ı benimser; hızlı
tek rejection birleşik sonucu reddedebilir. Seçim, ürünün ilk başarıyı mı yoksa
ilk sonucu mu istediğini ifade eder.

## Yanıt 43

`await response.json()` sonrasında `bodyUsed` true olur ve ikinci gövde okuması
reddedilir. İki tüketici gerçekten gerekiyorsa `const copy = response.clone()`
iki okumadan da önce çalışmalıdır. Original ve clone birer kez tüketilebilir;
büyük gövdelerde buffering ve backpressure maliyeti ayrıca tasarlanır.

## Yanıt 44

View controller ve timeout signal oluşturup
`AbortSignal.any([viewController.signal, timeoutSignal])` değerini işleme verin.
Hata yolunda birleşik signal'ın `reason` değerini inceleyin. Yerine yeni istek
gelmesi beklenen sessiz iptal olabilir; timeout ayrı mesaj gerektirebilir. Eski
ortamda bir controller ve `finally` içinde temizlenen timer aynı sahipliği kurar.

## Yanıt 45

Kısa `role="status"` mesajı kullanın, istek boyunca sonuç bölgesinde
`aria-busy="true"` ayarlayın ve tek tutarlı sonuçtan sonra false yapın. Yalnız
yinelenen eylemi devre dışı bırakın. İşlem yeni bağlam açmıyorsa odağı koruyun.
Animasyon tek başına algılanabilir durum kanıtı değildir.

## Yanıt 46

`Authorization` safelisted değildir; `application/json` da uygulamanın yazdığı
safelisted içerik türü değildir. Bu nedenle istek normalde preflight gerektirir.
Origin'leri, `OPTIONS` satırını, istenen method/header'ları, izin yanıtlarını,
credentials modunu ve gerçek `POST` sonucunu inceleyin. Başarılı preflight iş
işleminin başarılı olacağını garanti etmez.

## Yanıt 47

Developer Tools tarayıcının gördüğü ağ metadatasını gösterebilir; same-origin
politikası sayfa JavaScript'inin okuyabileceği veriyi yine sınırlar. Safelisted
olmayan başlık genellikle `Access-Control-Expose-Headers` içinde adlandırılmalıdır.
Network'te görünürlük, betiğe okuma izni değildir.

## Yanıt 48

Storage exception'ı adapter sınırında yakalayıp açık başarısızlık sonucu döndürün.
Geçerli sayfa çalışmaya devam etsin diye seçimi bellekte koruyun; fakat sonraki
oturum için saklanamadığını duyurun. Yazma başarısızken “kaydedildi” göstermeyin.

## Yanıt 49

Tarayıcı sıkıştırma, deduplication, partitioning veya padding kullanabilir ve
fingerprinting'i azaltmak için hassasiyeti bilerek düşürür. Aygıt alanı ile
tarayıcı politikası da değişebilir. Estimate izleme içindir; ayrılmış bayt veya
kalıcılık garantisi değildir.

## Yanıt 50

İki dışarıdan denetlenen promise döndüren sahte loader enjekte edin. A'yı, sonra
B'yi başlatın; önce B'yi fulfilled edip görünür olduğunu doğrulayın; sonra A'yı
fulfilled edip görünür durumun B kaldığını doğrulayın. Gerçek ağ gecikmesi
kullanmayın; settlement sırası test girdisidir. Abort ile monoton request-id
birlikte kullanılabilir; son stale-write savunması kimlik denetimidir.

---

## Yanıt 51

`fetch()` tarafından döndürülen promise başarıyla sonuçlandı.
`response.json()` promise'i hâlâ bekliyor. HTTP 200, gövdenin
tamamlandığını, JSON sözdiziminin geçerli olduğunu veya verinin
etkinlik sözleşmesine uyduğunu söylemez. Sonucu çizmeden önce
gövdenin okunmasını ve verinin doğrulanmasını bekleyin.

## Yanıt 52

Tamamlatma isteğinin 204 yanıtı, içerik taşımayan başarılı
bir denetim yanıtıdır. Bu yanıta `json()` çağırmayın. Boş
etkinlik listesi ise gerçek JSON verisidir ve doğrulamadan
geçip boş sonuç durumunu oluşturabilir. Geçersiz JSON ile 200
durum denetiminden geçer ama çözümleme başarısız olur. O durumda
“etkinlik yok” yazmak geçerli bir sonuç uydurur.

## Yanıt 53

İptali gösterin. Başlıklar alınmış, ancak gövde okuması
çözümleme tamamlanmadan durmuştu. Durum denetimi zaten
geçilmişti. Sözdizimi hatası ise geçersiz JSON'u çözümleme
girişiminden doğar. İptal için sinyali kontrol edin. Farklı
iptal nedenleri ürün açısından farklı anlam taşıyorsa nedeni koruyun.

## Yanıt 54

A'nın gövdesini bekletin ve başlıklar ile bekleme aşamasını
gözlemleyin. Ayrı bir denetleyiciyle B'yi başlatın ve sonucunu
kaydedin. B'den sonra A'yı sonuçlandırın veya iptal edin. A'nın
hata ya da temizlik kodunun B'nin izini, içeriğini, yüklenme
göstergesini veya düğmelerini değiştirmediğini doğrulayın.
Yalnızca ilk biten isteğe bakmak, geciken temizlik yazmasını kaçırabilir.

## Yanıt 55

B sekmesi boş kopyayı temel aldığı için `["web"]` dizesini yazar.
A'daki olay, önceki `["robotics"]` dizesini `oldValue` alanında,
yerine geçen `["web"]` dizesini `newValue` alanında taşır.
A depolamayı yeniden okuduğunda yalnızca Web Workshop kimliğini
gösterir. Olay eski değerin değiştiğini bildirir. B'nin Robotics
kaydını korumak isteyip istemediği bu olaydan çıkarılamaz.

## Yanıt 56

A'nın yazması B okumadan önce biterse B, Robotics'i içeren
listeden başlar ve iki kimliği de yazabilir. İki sekme de önce
boş değeri okursa her biri tek öğeli bir dizi hazırlar. Son
uygulanan yazma ortak anahtarın tamamını belirler. Bir kayıt
kaybolduğu hâlde iki sekmenin görünümü aynı olabilir. Bildirim,
değişiklikten sonra sekme görünümlerini eşitlemeye yardım eder.
Eşzamanlı güncellemeleri korumak için uygun bir veri modeli
veya işlem desteği gerekir.

## Yanıt 57

Olay bir silme işlemini bildirir. Saklanan değer artık yoktur ve
`newValue` alanında `null` görülür. `readSaved()` işlevi ise
bu yokluğu bellekte boş bir diziyle temsil eder. Depolamada
`[]` içeren bir dize olsaydı anahtar mevcut olacak ve bir değer
taşıyacaktı. Atölyenin olay alanı bu iki durumu ayırt etmeyi sağlar.

## Yanıt 58

Başlık, yanıt geldikten sonra 5000 milisaniye bekleme ister.
Başlangıçtaki 5000 milisaniyelik bütçeden ise 4100 milisaniye
kalmıştır. İstemci ilk istekten sonra durur ve sunucunun istediği
beklemenin kalan bütçeyi aştığını bildirir. Daha kısa bir bekleme
sunucunun istediği süreye uymaz. Beş saniye daha beklemek ise
kullanıcıya ayrılan toplam süreyi aşar.

## Yanıt 59

404, atölyenin yeniden deneyebileceği durum kodları arasında
bulunmadığı için işlem tek GET isteğiyle biter. İlk 429, durum
koduna göre yeniden denenebilir. Ancak 15000 milisaniyelik
bekleme bütçeyi aştığı için o işlem de tek GET isteğiyle biter.
İlk 503 bir yeniden denemeye izin verir. İkinci 503'te iki
denemelik sınıra ulaşılır. Benzer görünen hata iletilerinin
arkasındaki fark, işlemi ilk durduran kuraldır.

## Yanıt 60

Network listesini temizleyin ve **503, ardından başarı** deneyini
başlatın. İşlem izinde 503 başlıkları ve planlanan bekleme
göründüğünde, bekleme bitmeden iptal edin. Üç saniyelik sürenin
bitmesi gereken andan sonrasına kadar gözleme devam edin.
Network panelinde `attempt=2` isteği ve işlem izinde ikinci istek
satırı görülmemelidir. Karşılaştırmak için aynı deneyi iptal
etmeden tamamlayın ve ikinci GET isteğinin gönderildiğini doğrulayın.
Böylece iptal iletisinin yanında planlanan isteğin sonucunu da sınarsınız.

## Yanıt 61

Sahiplik denetlenmezse A, B'den sonra yazar ve görünümde Robotics
Night kalır. Tam koruma açıkken B'nin gösterdiği Web Studio
görünür kalır. Karşılaştırma, sonucun yazılacağı anda istek
kimliğiyle yapılır. A'nın geç gelen başarısı B'nin sonucunu
değiştirme yetkisi vermez.

## Yanıt 62

A'nın `finally` bloğu, görünümün sahibi olup olmadığını
denetlemeden ortak meşgul özniteliğini temizliyor olabilir. İki
denetimli promise başlatın ve B'yi beklemede bırakın. A'yı
başarıyla sonuçlandırın. A'nın verisinin görünmediğini, görünümün
sahibinin B olduğunu ve meşgul durumunun `true` kaldığını
doğrulayın. Ardından B'yi sonuçlandırın ve B'nin temizliğinin
meşgul durumunu kapattığını görün. Bu test, etkinlik listesi
doğru görünse de temizlikteki hatayı yakalar.

## Yanıt 63

A, kendisine ait zamanlayıcıyı temizleyebilir veya bekleyen işler
arasındaki kendi kaydını silebilir. Bu işlemler A'nın kaynaklarını
serbest bırakır. Ortak meşgul durumunu temizlemek, sonuçları
değiştirmek, hata bildirmek ya da güncel işlem için kullanılan
denetimleri etkinleştirmek ise güncel istek kimliğini gerektirir.
Ayrım, yazmanın neyi etkilediğine bağlıdır. Bir `finally` bloğu
iki tür işlemi de içerebilir. Ortak durumdaki değişikliklerden
önce sahipliği denetleyin.

## Yanıt 64

Çözücü `C3` baytını tutar, çünkü bu bayt iki baytlık bir UTF-8
dizisini başlatır. Uygulama yalnızca bu bayttan önce çözümlenen
karakterleri görür. Bu karakterler yarım bir satıra aitse
uygulama onları metin tamponunda tutar. `B6` geldiğinde çözücü
`ö` karakterini üretir. Etkinlik ancak satır ayırıcısı da
geldikten sonra ayrıştırılabilir.

## Yanıt 65

İki doğrulanmış satır görünür kalır ve sayfa listenin kısmi
olduğunu bildirir. Üçüncü nesne geçerli JSON metnine benzer,
ancak akış sözleşmesi kaydı tamamlamak için bir satır sonu
gerektirir. Çözücü son işlemini bitirdiğinde nesne hâlâ satır
tamponundadır. Ayrıştırıcı kayıt sınırı hatası bildirir ve
üçüncü satır ekrana yazılmaz.

## Yanıt 66

İki geçerli satırı baytlara dönüştürün. Satırlardan birinin
başlığında `ö` bulunsun ve satırlardan biri `\r\n` ile bitsin.
Baytları aynı okuyucuya önce tek parça, sonra her parçada bir bayt
olacak biçimde verin. İkinci sınama hem UTF-8 dizisini hem CRLF
ayırıcısını böler. İki denemenin aynı sırada aynı kayıtları
ürettiğini ve tamponun boşaldığını doğrulayın. Ayrıca satır sonu
eksik bir son kaydı deneyin. Akışın kapanması tek başına o kaydı
ekrana çıkarmamalıdır.

## Yanıt 67

B'yi yürüten işlev hatayı kaydeder ve kuyruktaki sıradaki dizini,
yani C'yi alır. Ardından A ve C etkin olur. Böylece sayı yeniden
ikiye çıkar. D, bu iki işten biri sonuçlanana kadar bekler. Hatayı
sonuç olarak kaydetmek, toplu işlemin o hatayı saklamasına ve
bağımsız kaynaklardan veri almaya devam etmesine olanak verir.

## Yanıt 68

C tamamlanır tamamlanmaz sonuçlanma bildirimi gönderilebilir.
İşlev, C'nin sonucunu dizide C'nin başlangıçtaki konumuna yazar.
Tüm işlevler tamamlanıp dizi baştan okunduğunda A, C'den önce
gelir. Sonuçlar geldikçe dizinin sonuna eklenseydi dizi
sonuçlanma sırasını yansıtırdı.

## Yanıt 69

İptal sinyali A ile B'nin ağ isteklerine ulaştığında bu işler
etkindir. Atölye ikisini de **İptal edildi** olarak kaydeder.
İstekler daha önce başladığı için Network panelinde izleri
vardır. İşlevler yeni bir işi üstlenmeden önce sinyali
denetler. C ile D için `skipped` sonucu üretilir ve arayüz
bu iki işi **Başlatılmadı** olarak gösterir. Onların veri
istekleri Network kaydında görünmez. Kayıttaki denetim
istekleri atölyenin tamamlatma düğmelerine aittir.

## Yanıt 70

İki sayfa isteğiyle dört kayıt gelir. Tüketici ilk sayfadaki
iki kaydı ve ikinci sayfadaki ilk kaydı gösterir. Üçüncü
etkinlikteki `break`, yineleyiciyi o `yield` noktasında
kapatır. Üçüncü sayfa isteği ancak tüketici ikinci sayfadaki
iki kaydı da aldıktan sonra bir etkinlik daha isterse başlar.

## Yanıt 71

Yineleyici iki doğrulanmış sayfanın da etkinliklerini verdiği
için dört satır görünebilir. Tüketici bir kayıt daha istediğinde
üreteç devam belirtecinin daha önce kullanıldığını fark eder
ve yeni istek göndermeden döngü hatası bildirir. Liste kısmi
kalır. İstek sayısı ikidir ve temizlik kaydı yineleyicinin
kapandığını gösterir.

## Yanıt 72

Sayfa hiç etkinlik vermez. Geçerli devam belirteci, etkinlik
içeren başka bir sayfayı gösterebilir. Bu yüzden üreteç o
belirteci izler. Bu sözleşmede sayfaların bittiğini `null`
belirteci bildirir. Her belirteç farklıysa tekrar denetimi
hata üretmez. Bağımsız istek bütçesi 20 sayfadan sonra
uygulanır. Hâlâ bir sayfa gerekiyorsa atölye sınır hatası verir.

## Yanıt 73

Sayacı artıran GET koşullu bir istektir. İsteğin `If-None-Match`
alanındaki etiket güncel etiketle eşleştiğinden sunucu gövdesiz
`304` gönderir. Tarayıcı, saklanan yanıtın üstverisini günceller ve
Fetch'e saklanan başarılı yanıtı verir. Salon bilgisinin baytları
ilk `200` yanıtında gelmiştir. JavaScript bu baytları, son çağrıda
aldığı ve durum kodu da `200` olan yanıt nesnesinden okur.

## Yanıt 74

Yeni `run` değeri adresi değiştirir. Tarayıcının bu yeni deneme
için sakladığı bir yanıt yoktur. Atölye sunucusu denemeyi A
salonuyla başlatır ve ilk GET'i kaydeder. Eski adresi
doğrularsanız ilk denemede saklanan etiket, artık yayımlanmış
olan B salonunun etiketiyle karşılaştırılır. Sunucu B salonunu
ve yeni etiketi gönderir. İlk denemenin sayacı da bir artar.
Denemelerin ayrı tutulması, başka bir sekmedeki yayından
etkilenmeden deneyi tekrarlamanızı sağlar.

## Yanıt 75

Sunucu, tarayıcının özel önbelleğinde saklanabilecek dizin için
`Cache-Control` alanına `private, max-age=60` yazabilir. Yanıtın
yaşı bu sınırın altında kaldığı sürece normal okuma saklanan
kopyayı kullanabilir. Duyuru yanıtında ise `no-cache` yönergesi,
kopyanın yeniden kullanılmadan önce başarıyla doğrulanmasını
gerektirir. Duyuru her değiştiğinde güncellenen bir `ETag` tutun.
Tarayıcının elinde önceki kopya varsa etiketle koşullu istek
gönderebilir. Duyuru değişmediyse doğrulama için bir gidiş dönüş
yeterli olur ve sunucu gövdeyi tekrar göndermez.

## Yanıt 76

A denemesinde Fetch yanıtı beklerken ana iş parçacığı zamanlayıcıyı
çalıştırabilir. İsteğin **Timing** sekmesini açıp yanıt baytları
gelene kadar ne kadar beklendiğine ve aktarımın ne kadar
sürdüğüne bakın. Sunucu işlemlerini ağ ve aracı sistemlerden
kaynaklanan gecikmelerden ayırmak gerekiyorsa sunucudan da
zamanlama verisi toplayın. B denemesinde uzun görev,
zamanlayıcının çalışabileceği zamanı da kapsar. Ana iş parçacığını
neyin meşgul ettiğini görmek için **Main** satırındaki görevin
çağrı yığınını inceleyin. Ardından aynı işin küçültülmüş veya
dilimlere ayrılmış hâlini yeniden ölçün. Toplam sürelerin benzer
olması, hangi çözümü seçeceğinizi göstermez.

## Yanıt 77

Tamamlanmış bir promise'i bekleyen kod, çalışmasına mikro görev
olarak devam eder. Her dilim bir sonrakini kuyruğa ekleyerek aynı
mikro görev denetim noktasını döngü sonuna kadar meşgul tutabilir.
Zamanlayıcının geri çağrısı bir görev gerektirdiği için son
dilimin bitmesini bekleyebilir. Atölyedeki promise ise bir
zamanlayıcı göreviyle sonuçlanır. Sonraki dilim daha sonraki bir
turda çalışır ve uygun diğer görevlere fırsat doğar. Tahmininizi
sınamak için zamanlayıcı süresini ve **Main** satırını inceleyin.

## Yanıt 78

Başlangıç işareti tıklama işleyicisi çalışmaya başladıktan
sonra yazılır. Tıklamanın işleyiciyi beklediği süre ölçüme
girmez. Sonuç işareti DOM değişikliğini kaydeder. Değişikliğin
ekranda görünmesi için tarayıcının çizim yapması gerekir.
**Performance** panelinde gerçek bir tıklamayı kaydedip
etkileşim ve çizim olaylarını inceleyin. Bu kayıttan girdi
gecikmesini, olayın işlenmesini ve bir sonraki çizime kadar
geçen zamanı ayırabilirsiniz. Özel işaretler, uygulamaya ait
bölümü bu daha uzun aralıkta bulmanızı sağlar.

## Yanıt 79

Paneli bekleyen iki kontrollü promise ile başlatın. Etkinliği
**Web Studio** değeriyle sonuçlandırın ve `eventDone`
promise'ini bekleyin. Duyuru promise'i hâlâ beklerken
etkinliğin görünür olduğunu ve duyurunun yükleniyor
durumunda kaldığını denetleyin. Ancak bundan sonra duyuruyu
sonuçlandırın ve `noticeDone` promise'ini bekleyin. Artık
iki bilgi de görünmelidir. İki sonucu birlikte bekleyen
bir sürüm, son denetimden geçse bile ara denetimde başarısız
olur.

## Yanıt 80

Duyuruyu başarıyla sonuçlandırıp `noticeDone` promise'ini
bekleyin. Etkinliğin beklemede, görünümdeki duyuru
durumunun ise gizli olduğunu denetleyin. Ardından etkinlik
promise'ini reddedin ve `eventDone` promise'ini bekleyin.
Etkinlik hatasını ve duyurunun hâlâ gizli olduğunu
doğrulayın. Son başlık doğru olsa bile erken gelen duyuru
bir süre etkinliksiz görünmüş olabilir. Bu durumu ara
denetim yakalar.

## Yanıt 81

İstenen süreyi kaydeden ve testin tamamlayabileceği bir
promise döndüren gecikme işlevi verin. İlk hatadan sonra
istenen sürenin 3.000 milisaniye olduğunu ve o ana dek
yalnızca bir denemenin başladığını denetleyin. Gecikme
promise'ini sonuçlandırıp ikinci denemenin başlamasını veya
tamamlanmasını bekleyin ve sonraki çağrıyı doğrulayın.
Gerçek yanıtın doğru sınıflandırıldığını ve iptalin gerçek
isteğe veya gövde okumaya ulaştığını denetlemek için yerel
sunucuyla ayrı bir bütünleştirme testi çalıştırın.

## Yanıt 82

İlk istekte, etkinlik adresinden bir yönlendirme yanıtı ve
oturum açma sayfasının yolunda ikinci bir yanıt görünür.
İlk yanıtın `Location` başlığına bakın ve sunucunun o API
rotası için nasıl yönlendirme kararı verdiğini inceleyin.
İkincisinde API adresinde tek bir HTML yanıtı görürsünüz.
O adrese hangi işleyicinin veya genel sayfa kuralının yanıt
verdiğini araştırın. İki son gösterim de etkinlik okuyucusunun
beklentisini karşılamaz. İlk örnekteki yönlendirme ve
ikincisindeki değişmeyen adres, nedenleri ayırır.

## Yanıt 83

`name` alanını içeren nesne başarıyla çözümlenir. Gerekli
`title` alanı eksik olduğu için sözleşme denetimi başarısız
olur. İşlem izinde JSON çözümlemenin tamamlandığı, ham
gövdede ise beklenmeyen alan adı görülür. Ortasında kesilmiş
dizi çözümlenemez. Bu yüzden JSON okuyucusu alanları denetlemeden
önce bir sözdizimi hatasıyla reddedilir. Ham gövdeyi ve kaydedilen
aşamayı inceleyin. Bu durumda çözümleme başlar ama başarılı
tamamlanma kaydı oluşmaz.

## Yanıt 84

`404`, istenen adreste etkinlik kaynağının bulunamadığını
bildirir. Bir istek hatası gösterin. Uygulama hata gövdesini
tanıyorsa, bu gövdeyi etkinlik verisinden ayrı işleyip
sorunu açıklamak için kullanabilir. Boş `events` dizisi
içeren `200` ise sıfır kayıt bulunan başarılı bir yanıttır.
Boş durum mesajını gösterin ve normal denetimleri
kullanılabilir bırakın. Durum kodu ve veri sözleşmesi birlikte
iki sonucu ayırt etmenizi sağlar.

# 13. Hatırlama kısa sınavı

1. Eşzamansız işlem nedir? **Geçerli yığını beklerken işgal etmeden sonucu sonra gözlenen iştir.**
2. `setTimeout(fn, 0)` hemen çalışır mı? **Hayır.**
3. Sonraki task'tan önce ne biter? **Geçerli task ve microtask denetim noktası.**
4. Promise reaction mı sıfır timer mı önce? **Promise microtask.**
5. Uzun eşzamanlı döngü sayfayı dondurur mu? **Evet.**
6. Promise durumları nelerdir? **Pending, fulfilled, rejected.**
7. Settled promise değişir mi? **Hayır.**
8. `then` ne döndürür? **Yeni promise.**
9. `then` callback hata fırlatırsa? **Dönen promise reddedilir.**
10. Normal dönen catch ne yapar? **Sonraki promise'i dönen değerle fulfilled eder.**
11. `finally` değer alır mı? **Hayır.**
12. İlk retle duran combinator? **`Promise.all`.**
13. Bütün sonuçları veren? **`Promise.allSettled`.**
14. Async işlev ne döndürür? **Promise.**
15. `await` bütün tarayıcıyı durdurur mu? **Hayır.**
16. Bağımsız istekler nasıl birlikte başlar? **İkisini await etmeden önce başlatarak.**
17. `fetch` ne döndürür? **Response için promise.**
18. 404 fetch'i normalde reddeder mi? **Hayır.**
19. `response.ok` aralığı? **200-299.**
20. `response.json()` eşzamanlı mı? **Hayır.**
21. JSON parse neyi kanıtlar? **Sözdizimini, alan sözleşmesini değil.**
22. Content-Type neden denetlenir? **Temsilin decoder ile uyumunu doğrulamak için.**
23. Body normalde iki kez okunur mu? **Hayır.**
24. Fetch nasıl iptal edilir? **Abort edilmiş signal ile.**
25. Abort sunucuyu geri alır mı? **Hayır.**
26. Eski sonucu ne engeller? **Güncel request-id denetimi ve iptal.**
27. Empty hata mıdır? **Hayır.**
28. Backoff neyi değiştirir? **Denemeler arasındaki gecikmeyi.**
29. Jitter neden kullanılır? **Senkron tekrarları azaltmak için.**
30. CORS açılımı? **Cross-Origin Resource Sharing.**
31. Cross-origin okuma iznini kim verir? **Yanıtlayan sunucu.**
32. Preflight yöntemi? **`OPTIONS`.**
33. `no-cors` JSON'u okunur yapar mı? **Hayır.**
34. Credentialed CORS wildcard kullanır mı? **Hayır.**
35. Web Storage ne saklar? **String.**
36. Local storage eşzamansız mı? **Hayır.**
37. Local storage bütün sitelerce ortak mı? **Hayır, origin-scoped.**
38. Yazan belge kendi storage olayını alır mı? **Hayır.**
39. Eşzamansız yapılandırılmış tarayıcı veritabanı? **IndexedDB.**
40. Tarayıcı depolaması yetki kaynağı olabilir mi? **Hayır.**
41. `unhandledrejection` neyi gösterir? **Rejection amaçlanan işleyici sınırından kaçmıştır.**
42. `Promise.any` ne zaman reddedilir? **Bütün girdiler reddedildiğinde `AggregateError` ile.**
43. `Response.clone()` ne zaman çağrılır? **İki gövdeden biri tüketilmeden önce.**
44. Promise kendi başına genel iptal sağlar mı? **Hayır; alttaki işlem desteklemelidir.**
45. Birden çok iptal signal'ını ne birleştirir? **`AbortSignal.any()`.**
46. Sonuç bölgesinin tutarlı güncellendiğini ne belirtir? **`aria-busy="true"`.**
47. Uygulamanın yazdığı `application/json` CORS safelisted mıdır? **Normalde hayır.**
48. Safelisted olmayan response başlığını ne açabilir? **`Access-Control-Expose-Headers`.**
49. Tarayıcı depolaması silinebilir mi? **İlgili politika garanti vermiyorsa evet.**
50. Stale-response yarışı nasıl test edilir? **Denetlenen promise'leri sıra dışı sonuçlandırarak.**
51. Atölye `event.newValue` alanını inceledikten sonra anahtarı neden
    yeniden okur? **Olay tek bir değişikliği kaydeder. Anahtarı okumak,
    dinleyici çalışırken orada bulunan değeri verir.**
52. Yazmadan önce yeniden okumak, ikisini tek bir işlem hâline getirir mi?
    **Okuma ve yazma ayrı adımlardır. Arada başka bir sekme yazabilir.**
53. Sunucunun istediği gecikme kalan bütçeyi aşıyorsa atölye ne zaman
    yeniden dener? **Bu işlemde otomatik yeniden denemeyi durdurur.**
54. Yeniden deneme atölyesinde hangi iki işlem iptal sinyalini izler?
    **HTTP isteği ve bir sonraki denemeden önceki bekleme.**
55. A'nın sonucu gösterilmedikten sonra `finally` içinde sahiplik
    denetimi neden gerekir? **Temizlik yine çalışır ve B'nin ortak
    arayüz durumunu değiştirebilir.**
56. B başladıktan sonra ortak sonuç görünümünün sahibi hangi istektir?
    **A hâlâ çalışıyor olsa da önce hangi isteğin bittiğinden bağımsız olarak B.**
57. Bu ayrıştırıcının bir kaydı ayrıştırabilmesi için hangi sınırı
    görmesi gerekir? **Çözümlenen metindeki satır beslemesini.
    Varsa ondan önceki satır başına dönme karakteri de ayırıcıya aittir.**
58. Sayfa, akış listesinin tamamlandığını ne zaman bildirmelidir?
    **Gövde bittikten, çözücü son işlemini tamamladıktan ve bütün
    satırlar kayıt sınırı ve doğrulama denetimlerinden geçtikten sonra.**
59. `Promise.all(items.map(loadItem))` ifadesinde `loadItem`
    ne zaman çağrılır? **`map()` değerlendirilirken, elde edilen
    dizi `Promise.all()` işlevine verilmeden önce.**
60. Bir yükleme hata verirse bu havuzda sıradaki iş başlayabilir mi?
    **Evet. Hata etkin işi sonuçlandırır ve onun yerini boşaltır.**
61. Eşzamansız üreteç sonraki sayfayı ne zaman ister?
    **Tüketici, elindeki sayfayı tükettikten sonra bir etkinlik
    daha istediğinde ve bir devam belirteci bulunduğunda.**
62. Erken `break` üreteci nasıl etkiler?
    **Döngü yineleyicinin kapanmasını bekler. Bu sırada üretecin
    `finally` bloğu çalışır.**
63. Atölyede ikinci normal okumanın önbelleği kullandığını hangi
    gözlem gösterir?
    **Fetch salonu döndürürken etkinlik için GET sayısı birde kalır.
    Hem önbellekten gelen hem yeni indirilen bir yanıtta `200`
    bulunabilir. Atölyede bu durumları sayaç ayırır.**
64. Taze bir yanıt ve kullanılabilir bir etiket varsa
    `cache: "no-cache"` seçeneği ne yapar?
    **Doğrulama ister. Tarayıcı etiketi koşullu GET'te kullanabilir.
    `304` geldiğinde saklanan gövdeyi kullanabilir. Yeni bir
    `200` geldiğinde değişen yanıtı saklayabilir.**
65. 100 ms'lik zamanlayıcı neden yaklaşık 630. milisaniyede
    çalışabilir?
    **Tarayıcı, süre dolduktan sonra geri çağrıyı çalıştırabilir.
    Kesintisiz bir görev ana iş parçacığını yaklaşık 630.
    milisaniyeye kadar meşgul ederse geri çağrı kendisine sıra
    gelene kadar bekler.**
66. Atölyenin işaretleri hangi satırda, uzun JavaScript görevi
    hangi satırda görünür?
    **Chrome'daki Performance panelinde Timings satırı User Timing
    işaretlerini ve ölçümlerini gösterir. Main satırında görevler
    ve görevlerin içindeki işlemler bulunur. İki satırı
    karşılaştırarak hangi görevin bir işarete veya ölçüm aralığına
    denk geldiğini görebilirsiniz.**
67. Gerekli etkinliğin duyuru beklenirken göründüğü ne zaman
    denetlenir?
    **Etkinliği sonuçlandırıp `eventDone` promise'ini
    bekledikten sonra, duyuru promise'i hâlâ beklemedeyken.
    Yalnızca sonuca bakan bir denetim bu durumu kaçırır.**
68. Test neden `resolve` çağrısından sonra `eventDone`
    promise'ini bekler?
    **Girdinin sonuçlanması, bekleyen kodun devam etmesini
    sağlar. Tamamlanma promise'i, panelin yeni görünümü
    ne zaman yayımladığını bildirir. Böylece denetim
    güncellenmiş durumu okur.**
69. Son durum kodu `200` olan iki HTML yanıtını hangi
    kanıtla ayırabilirsiniz?
    **İstenen adresle son adresi karşılaştırın ve Network
    sekmesinde yönlendirme zincirine bakın. Yönlendirme
    başka bir adreste bitebilir. Doğrudan HTML yanıtı ilk
    adreste kalır.**
70. Okuyucu JSON çözümlemeyi tamamlıyor, sonra `title`
    eksik olduğu için hata veriyor. Hangi denetim
    başarısız oldu?
    **Etkinlik sözleşmesi denetimi. Nesne JSON sözdizimine
    uygundur. Uygulama etkinliği gösterebilmek için belirli
    bir alan adı ve değer türü ister.**

---

# 14. Özet ve sözlük

Eşzamansız tarayıcı programlama, belirsiz işlemleri geçerli çağrı yığınını
beklerken işgal etmeden koordine eder. Task, microtask, çizim ve host işi farklı
sorumluluklardır. Promise gelecekteki sonucu temsil eder; `async`/`await` aynı
modelin yapılandırılmış sözdizimidir. Fetch HTTP yanıt sınırını açar; JSON çözme
ve alan doğrulama ayrı adımlardır. Profesyonel arayüz loading, empty, error, ready
ve stale durumlarını ayırır; eski işi iptal eder ve eski sonucu reddeder. CORS
sunucunun verdiği tarayıcı okuma iznidir. Tarayıcı depolaması yerel tercihtir;
sır veya sunucu yetkisi değildir.

**Tablo 6.8 - Oturum 6 sözlüğü**

| Terim | Anlam |
|---|---|
| asynchronous operation | bekleme sırasında geçerli yığını işgal etmeyen işlem |
| task | script, timer veya kullanıcı olayına ait olay döngüsü işi |
| microtask | promise reaction gibi denetim noktası işi |
| promise | gelecekteki fulfillment veya rejection'ı temsil eden nesne |
| settlement | pending durumdan fulfilled/rejected duruma geçiş |
| async function | promise döndüren ve `await` kullanabilen işlev |
| Fetch API | HTTP biçimli istek ve yanıt arayüzleri |
| JSON | taşınabilir yapılandırılmış veri metin biçimi |
| data contract | değiştirilen verinin runtime şekil ve anlam koşulları |
| cancellation | artık gerekli olmayan işi durdurma isteği |
| stale response | daha yeni işlemden sonra gelen eski sonuç |
| backoff | denemeler arasındaki süreyi artıran politika |
| jitter | eşzamanlı tekrarları azaltan rastgele gecikme |
| CORS | seçili origin'lere tarayıcı okuma izni veren protokol |
| preflight | method/header iznini soran `OPTIONS` isteği |
| opaque response | betiğin içeriğini okuyamadığı kısıtlı yanıt |
| Web Storage | eşzamanlı origin-scoped string anahtar/değer deposu |
| IndexedDB | eşzamansız yapılandırılmış tarayıcı veritabanı |
| `unhandledrejection` | rejection'ın amaçlanan sahiplik sınırından kaçtığını bildiren host tanı olayı |
| `bodyUsed` | response gövdesinin tüketilmeye başlandığını gösteren bayrak |
| storage quota | origin verisi için tarayıcının yönettiği yaklaşık depolama sınırı |
| performans işareti | uygulamadaki bir anı kaydeden adlandırılmış zaman damgası |
| performans ölçümü | belirlenen iki sınır arasında geçen adlandırılmış süre |
| kontrollü promise | ne zaman ve nasıl sonuçlanacağını testin belirlediği girdi |
| regresyon testi | bir kusurun ortaya çıktığı koşulları yeniden sınamak için saklanan test |

## Öğretim elemanı rehberi

16-18 ders saati ve bağımsız laboratuvar zamanı ayırın. İlk toplantıda çağrı
yığını, microtask, timer ve çizim sırasını öğrencilerden tahmin etmelerini
isteyerek izleyin. İkinci toplantıda aynı isteği promise zinciri ve
`async`/`await` ile kurun. Üçüncüde Network üzerinden fetch rejection, HTTP
status, body decoding ve data validation sınırlarını ayırın. Dördüncüde iptal,
stale-result, iki origin ile CORS ve iki sekme ile Web Storage gösterin.

Yaygın yanılgılar: async ana thread'i paralelleştirir; sıfır timer hemen çalışır;
404 fetch'i reddeder; parse edilen JSON güvenilirdir; CORS istemci seçeneğidir;
abort sunucuyu geri alır; local storage güvenli veritabanıdır. Laboratuvarı test,
Network kanıtı, klavye davranışı, durum geçişleri, hata deneyleri ve sınır
açıklamasıyla değerlendirin; yalnız ekran görüntüsüyle değerlendirmeyin.

Zamanlama atölyesinde her sonucu göstermeden önce öğrencilerden
zamanlayıcının ne zaman çalışacağını tahmin etmelerini isteyin.
Performance panelini kullanamayan öğrencilerin sayfadaki ölçümleri
ve geri çağrının ne zaman çalıştığına ilişkin yazılı açıklamalarını
kabul edin. Öğrencinin başlangıç ve sonuç işaretlerinin neyi
kaydettiğini ve her denemede zamanlayıcının neden farklı bir anda
çalıştığını açıklamasını değerlendirin. Sayısal değerler cihazdan
cihaza değişebilir.

Kontrollü sonuçlanma atölyesinde öğrencilerden, son durumda
geçecek ama bir ara durumda başarısız olacak bir denetim
önermelerini isteyin. Sonuçların sırasını değiştirdiklerinde
hangi girdilerin ve denetimlerin değişmesi gerektiğini
açıklamalarını isteyin. Açıklamalarını görünüm kaydı ve
ilgili test üzerinden değerlendirin.

Yanıt tanılama atölyesinde iki HTML örneğini adlarını söylemeden
gösterin. Öğrencilerden hangi yanıtın adresi değiştirdiğini
bulmalarını ve sunucuda yapacakları ilk denetimi gerekçelendirmelerini
isteyin. Network ekran görüntüsüyle birlikte veya onun yerine
yanıt adreslerinin, durum kodlarının ve medya türlerinin yazılı
kaydını kabul edin.

## Standartlar ve ileri okuma

- WHATWG, [HTML Standard: Web application APIs and event loops](https://html.spec.whatwg.org/multipage/webappapis.html).
   Olay döngüsü, task kaynağı ve microtask modelinin normatif kaynağıdır.
- ECMA International, [ECMAScript Language Specification](https://tc39.es/ecma262/).
   Promise, job, async function ve `await` davranışını tanımlar.
- WHATWG, [Fetch Standard](https://fetch.spec.whatwg.org/). Request, Response,
   body, CORS ve credentials davranışının normatif kaynağıdır.
- IETF, [RFC 8259: The JSON Data Interchange Format](https://www.rfc-editor.org/rfc/rfc8259).
   JSON gramerini ve güvenlik değerlendirmelerini açıklar.
- MDN, [JavaScript execution model](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model),
   [Using promises](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises)
   ve [Using Fetch](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch).
   Standartları uygulamalı örneklerle bağlar.
- MDN, [Cross-Origin Resource Sharing](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS)
   ve [Web Storage API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Storage_API).
   Güncel tarayıcı izin ve depolama rehberidir.
- MDN, [AbortSignal](https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal),
   [Promise.withResolvers()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/withResolvers)
   ve [Storage API](https://developer.mozilla.org/en-US/docs/Web/API/Storage_API).
   İptal birleştirme, dışarıdan promise sonuçlandırma, yaklaşık kota, kalıcılık ve
   eviction için güncel rehberdir.
- W3C, [WAI-ARIA: aria-busy](https://www.w3.org/TR/wai-aria/#aria-busy).
   Değişen bölgeyi tek tutarlı güncelleme olarak sunma sözleşmesini açıklar.
- University of Washington CSE 154, [Async/Await](https://courses.cs.washington.edu/courses/cse154/20su/lectures/lec11-async-await/)
   ve [APIs, JSON, Fetch](https://courses.cs.washington.edu/courses/cse154/20sp/lectures/lec13-apis-json-fetch/).
   Promise'den HTTP verisine ilerleyen üniversite öğretim sırasını gösterir.
- Stanford CS142, [Web Applications lecture materials](https://web.stanford.edu/class/cs142/lectures.html).
   Tarayıcıdaki eşzamansız işi sunucu iletişimine bağlayan tamamlayıcı kaynaktır.
- Helsinki Üniversitesi, [Full Stack Open: Sunucudan veri alma](https://fullstackopen.com/en/part2/getting_data_from_server/).
   Uygulamayı büyüterek ilerleyen sırayı atölyedeki doğrudan Fetch
   kullanımıyla karşılaştırın. Ders bir istemci kütüphanesi kullanır.
   Hata davranışını çağırdığınız arayüzde doğrulayın.
- Marijn Haverbeke, [Eloquent JavaScript, 4. baskı, Bölüm 11](https://eloquentjavascript.net/11_async.html).
   Eşzamansız hatalar, hata işleme ve olay döngüsü için ek alıştırmalar
   sunar. Bu oturumun teknik inceleme tarihi 14 Aralık 2026'dır.
