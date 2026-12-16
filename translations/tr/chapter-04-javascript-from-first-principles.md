# Oturum 4 - İlk ilkelerden JavaScript

Campus Hub'da 80 kişilik bir etkinliğe 62 kişi kayıt yaptırmıştır. Kaç yer
kalmıştır? En az 18 boş yer isteyen biri bu etkinliği görebilmeli mi?
Hesabı zihninizde yapabilirsiniz. Programın aynı kararları verebilmesi için
girdileri, işlemi, eşitlik sınırını ve sonucu belirtmek gerekir. Bu oturumda
önce küçük bir dosyayı çalıştıracak, sonra aynı kararı sınanabilir bir
uygulama modeline dönüştüreceksiniz.

## Oturumun yol haritası

Tablo 4.1, bilgisayarın hazırlanmasından test edilmiş modele kadar her
aşamayı ürettiği kanıtla ilişkilendirir.

**Tablo 4.1 - Öğrenme sırası ve gözlenebilir kanıt**

| Aşama | Soru | Kanıt |
|---|---|---|
| İlk çalıştırma | Hangi ortam dosyayı yürüttü? | Terminal ve tarayıcı çıktısı |
| Dil temeli | Girdi hangi değere ve türe sahip? | Değer ve tür tahmini |
| Karar ve tekrar | Program bir sonraki adımı nasıl seçti? | Dal ve döngü izi |
| Model | İşlevler ve kayıtlar hangi sözleşmeyi kuruyor? | Sınama ve veri çıktısı |
| İleri konular | Başvuru, kapanış ve modül sınırı neyi koruyor? | Kimlik, arama ve çağrı izi |

## Ön koşullar

Depoyu açabilmeniz ve bir HTML dosyasını tarayıcıda bulabilmeniz yeterlidir.
İlk kez kod yazıyorsanız 0. bölümdeki doğrulama adımlarını atlamayın.
Bir programlama dili biliyorsanız koşul ve döngüler tanıdık gelebilir.
Dizge dönüşümüne, nesne kimliğine ve işlevlerin çağrı biçimlerine özellikle
dikkat edin. Bu noktalar başka dillerdekinden farklı olabilir.

## Öğrenme çıktıları

1. Bir betiğin kaynak dosyasını, çalışma ortamını ve ürettiği çıktıyı gösterin.
2. Değer, tür, bağlama ve kapsamı doğru adlandırın. Bir dönüşümü ve koşulu izleyin.
3. Bir döngünün başlangıç durumunu, ilerlemesini ve sona erişini açıklayın.
4. Giriş ve dönüş sözleşmesi açık olan işlevler yazın.
5. Dizileri, nesneleri, Map ve Set yapılarını gereken işleme göre seçin.
6. Kapanış, çağrı alıcısı, prototip ve modül aramalarını adım adım izleyin.
7. Dış verinin biçimini, türünü ve iş kurallarını ayrı ayrı doğrulayın.
8. Modeli sınayın ve tarayıcıdaki sonucu modelin ürettiği kararla eşleştirin.

# 0. Bilgisayarı hazırlayın ve ilk JavaScript programınızı çalıştırın

Önce kısa bir programı iki yerde çalıştıracağız. İlk denemede Node.js dosyayı açacak
ve terminale yazacak. İkinci denemede tarayıcı bir HTML belgesi açacak, belgenin
istediği JavaScript dosyasını çalıştıracak ve sonucu sayfaya yazacak. Her iki
denemede kaynak dosyayı, çalıştıran ortamı ve sonucu ayrı ayrı gösterin.
Şekil 4.1'deki sırayı her değişiklikte uygulayın. Dosyayı düzenleyin, kaydedin,
çalıştırın ve gözlemi yazın.

<!-- figure:javascript-first-run-workflow -->

## 0.1 Kurulumdan önce beş aracı tanıyın

Düzenleyici, diskteki kaynak metni değiştirir. Terminal, komut yazdığınız pencere
veya paneldir. Bu panelin içinde PowerShell gibi komutları yorumlayan bir kabuk
çalışır. Node.js, kabuğun başlattığı ve JavaScript dosyasını çalıştıran ortamdır.
Tarayıcı ise sayfayı açan, JavaScript çalıştıran ve sonucu gösteren başka bir
ortamdır. Tablo 4.2'de araçları ürettikleri kanıta göre ayırın.

**Tablo 4.2 - Çalışma araçları ve doğrulama kanıtı**

| Araç | Görevi | Kanıt |
|---|---|---|
| Visual Studio Code | Kaynak dosyayı düzenler | Dosya adı ve kaydedilmiş içerik |
| Terminal | Komut ve sonucu gösterir | Komut satırı ve sonraki çıktı |
| PowerShell veya Komut İstemi | Komutu yorumlar ve süreç başlatır | Çalışma dizini ve istem |
| Node.js | JavaScript'i terminalden çalıştırır | Sürüm ve program çıktısı |
| Tarayıcı | Belgeyi açar ve betiği çalıştırır | Görünen sayfa, Console ve Network |

Tarayıcıdaki Console panelinin kabuktan ayrı olduğunu bir denemeyle görün.
Tarayıcı Console panelinde `typeof document` yazdığınızda normal bir sayfada
`"object"` sonucu görünür. Node.js'de aynı ifade çoğu olağan çalışma ortamında
`"undefined"` verir. JavaScript aynı işleci değerlendirir. `document` adını
hangi ortamın sağladığı değişir.

## 0.2 Windows'ta Node.js kurulumu

Depoyu açtıktan sonra kökteki `.nvmrc` dosyasını okuyun. Bu dosya, örneklerin
sınandığı Node.js sürümünü gösterir. Bu baskıda sürüm `26.13.0` olarak
sabitlenmiştir. Sürüm numarasını [Node.js indirme sayfasında](https://nodejs.org/en/download)
veya [önceki sürümler arşivinde](https://nodejs.org/en/about/previous-releases)
bulun. Windows için bilgisayarınızın mimarisine uygun yükleyiciyi kullanın.
Kurulum tamamlanınca eski terminali kapatıp yeni bir terminal açın.

```powershell
node --version
npm --version
Get-Command node
```

İlk komut sürümü, ikinci komut paket yöneticisinin erişilebilirliğini gösterir.
Üçüncü komut PowerShell'in hangi `node` çalıştırılabilir dosyasını seçtiğini
gösterir. Birden çok sürüm yüklüyse doğru dosyayı seçmek için bu yola bakın.
Komut İstemi'nde aynı amaçla `where node` kullanabilirsiniz. Sürüm farklıysa
önce sürüm seçimini düzeltin, sonra programı çalıştırın.

## 0.3 Visual Studio Code'u kurun veya doğrulayın

[Visual Studio Code'u](https://code.visualstudio.com/) açın. File menüsünden
Open Folder seçip depo kökünü açın. Explorer panelinde `package.json` ile
`labs` klasörünün aynı düzeyde göründüğünü doğrulayın. Bir sunum dosyası gibi
tek bir dosya açtığınızda çalışma alanınızın tamamı görünmeyebilir.

Terminal menüsünden New Terminal seçin. Explorer dosyaları düzenlemek,
terminal ise komut çalıştırmak içindir. Yeni dosyanın adını `hello.js`
olarak doğrulayın. Windows dosya uzantılarını gizliyorsa düzenleyicide üst
sekmedeki adı veya terminalde `dir hello*` çıktısını okuyun. Kaydetme
işleminden sonra sekmedeki kaydedilmemiş değişiklik işaretinin kaybolduğunu
görün.

## 0.4 Terminali açın ve çalışma dizinini doğrulayın

Program başlatılırken göreli dosya adları terminalin çalışma dizinine göre
çözümlenir. PowerShell'de `Get-Location`, Komut İstemi'nde parametresiz
`cd` bu dizini gösterir. `dir package.json` ile depo kökünü doğrulayın.
Aşağıdaki komutlar o kökten başlar.

```powershell
dir package.json
cd labs/week-04
dir hello.js
node hello.js
```

`cd` yalnızca komutu yazdığınız terminalin çalışma dizinini değiştirir.
Birinci terminalde sunucu çalışıyorsa o terminali açık bırakın. İkinci
terminalde kökü yeniden doğrulayıp sınama komutlarını çalıştırın. Şekil 4.2
kaynak, komut ve çıktı arasındaki ilişkiyi gösterir.

<!-- figure:javascript-source-command-output -->

## 0.5 İlk Node.js programını oluşturun ve çalıştırın

`labs/week-04/hello.js` dosyasını açın. Bir dizge, tırnak içinde yazılan
metin değeridir. `console.log` çağrısı değeri terminalde gösterir.
Bağımsız bir deneme için şu iki satırı bir JavaScript dosyasına yazıp kaydedin.

```js
const course = "Campus Hub";
console.log(course);
```

Bu dosya için beklenen tek satır `Campus Hub` olur. `const` bir ad
tanımlar. `=` sağdaki değeri bu ada bağlar. `console.log(course)` çağrısı
adı okumak, değeri işleve vermek ve çıktıyı görmek için ilk küçük örnektir.
Tablo 4.3'te işaretleri tek tek izleyin.

**Tablo 4.3 - İlk betikteki işaretler**

| İşaret | Bu örnekteki görevi |
|---|---|
| `const` | Yeniden atanamayan bağlama bildirir |
| `=` | Başlangıç değerini bağlar |
| Tırnak | Dizge değerini sınırlar |
| Nokta | `console` nesnesindeki `log` özelliğini seçer |
| Ayraç | İşleve verilen girdiyi çevreler |
| Noktalı virgül | Deyimin sınırını belirtir |

Bir sözcüğü değiştirin, dosyayı kaydedin ve aynı komutu tekrar çalıştırın.
İlk satırda bir sözdizimi hatası yaparsanız kabuk hata metnini gösterebilir.
Dosyanın hatasız sürümünü geri kurup çalıştırmayı tekrar edin.

## 0.6 JavaScript'i tarayıcıda çalıştırın

Depo kökünde `npm run serve:week04:starter` komutunu başlatın. Terminalde
yazdırılan yerel adresi okuyun. Sunucu açıkken tarayıcıda adresin sonuna
`/hello-browser.html` yolunu ekleyin. Belge geldiğinde tarayıcı
`hello-browser.js` dosyasını ister. İstenen kaynakların gerçekten geldiğini
görmek için Network panelini açıp sayfayı yenileyin. Şekil 4.3, bu iki
isteğin ve sayfaya yazılan sonucun sırasını gösterir.

HTML (HyperText Markup Language) belgeyi ve görünen yer tutucuyu tanımlar.
Betiğin `textContent` ataması bu yer tutucunun metnini değiştirir.
`file:` ile açılan dosya ve `http:` üzerinden sunulan belge, dosyaya aynı
kaynaktan ulaşma kuralları açısından farklılık gösterebilir. Bu yüzden ders
örneğini komutun verdiği HTTP (Hypertext Transfer Protocol) adresinden açın.

<!-- figure:browser-javascript-load-path -->

### Dört dosyanın yanıtladığı dört soru

Tablo 4.4 ve Şekil 4.4'te dosyaları giriş noktalarına göre okuyun. Tarayıcı
adres çubuğunda gördüğünüz HTML, gezindiğiniz belgedir. JavaScript dosyasının
Network panelinde görünmesi, o belgenin istediği bir kaynak olduğunu gösterir.

**Tablo 4.4 - Dört giriş ve kaynak dosyası**

| Dosya | Hangi soruyu yanıtlar? | Sonucu nerede görürsünüz? |
|---|---|---|
| `hello.js` | Node.js diskteki ilk programı çalıştırabiliyor mu? | Terminal |
| `hello-browser.html` | Tarayıcı ilk betik için hangi belgeyi açıyor? | Selamlama sayfası |
| `hello-browser.js` | Belgedeki metni hangi davranış değiştiriyor? | Sayfa ve Console |
| `index.html` | Campus Hub örneği hangi ana belgeyle açılıyor? | Uygulama ana sayfası |

`events.js` ve `model.js` gibi modüller, giriş belgesinden başlayan
bağımlılık yolunda yüklenebilir. Bir dosyayı düzenlemeden önce hangi giriş
noktasından o dosyaya ulaşıldığını bulun. Açık sekme başka bir belgeyi
gösteriyorsa yaptığınız düzenlemenin orada görünmemesi beklenir.

<!-- figure:javascript-four-file-map -->

## 0.7 İlk hatayı okuyup bir sonraki denetimi seçin

İlk hatayı bütünüyle okuyun. Dosya yolu ve satır numarası varsa not alın.
Tarayıcıda Network ve Console ayrı kanıtlar verir. Terminalde komutun
paylaştığı hata koduyla programın yazdığı iletileri ayırın. Tablo 4.5'i
bir deneme sırası olarak kullanın.

**Tablo 4.5 - İlk çalıştırmada belirti ve sonraki denetim**

| Belirti | İlk denetim |
|---|---|
| `node` tanınmıyor | Yeni terminalde sürümü ve çalıştırılabilir dosya yolunu denetleyin |
| Giriş dosyası bulunamadı | Çalışma dizinini ve dosya adını doğrulayın |
| Tarayıcı adrese ulaşamıyor | Sunucu terminalindeki adresi ve süreci kontrol edin |
| Belge geliyor, betik 404 | HTML'deki `src` ve istenen adresi karşılaştırın |
| Betik geliyor, metin değişmiyor | Console'daki ilk hata ve Elements panelindeki hedefi inceleyin |

Bir denemede bir değişkeni değiştirin. Örneğin doğru dosyayı açıp yeniden
denedikten sonra hâlâ hata varsa hata metnini tekrar okuyun. Böylece hangi
düzeltmenin sonucu değiştirdiğini bilirsiniz.

# 1. Program, bir işi açık adımlara böler

Campus Hub iki sayıya bakarak boş yer sayısını bulur. Önce kapasiteyi ve kayıt
sayısını okur, sonra çıkarma yapar ve sonucu bir sonraki adıma verir. Bu adımları
ayrı yazmak, yanlış sonucun nerede oluştuğunu görmeyi sağlar. Bir algoritma,
girdiden sonuca ulaşmak için izlenen sonlu işlem tarifidir. Program ise o
tarifin çalıştırılabilir ifadesidir.

```js
const capacity = 12;
const registered = 10;
const remaining = capacity - registered;
console.log(remaining); // 2
```

Bir JavaScript motoru ifadeyi değerlendirir. Terminale ya da tarayıcıya yazmayı
sağlayan olanakları çalışma ortamı sunar. Şekil 4.5, dilin bu ortak kurallarını
Node.js ve tarayıcı ortamlarından ayırır.

<!-- figure:javascript-host-boundary -->

## 1.1 ECMAScript ve JavaScript

ECMAScript, dilin sözdizimini ve davranışını tanımlayan standarttır. İşlev
çağrısı, sayılar, diziler ve modüller gibi konuları belirtir. JavaScript
motoru bu kuralları uygular. Çalışma ortamı ise belgeye, dosya sistemine veya
başka olanaklara erişim sağlayan arayüzler ekler. Bir API (Application
Programming Interface), bu olanakları kullanmak için tanımlanmış programlama
arayüzüdür. Boş yer hesabını tarayıcı ve Node.js paylaşabilir. Sayfanın metnini
değiştiren kısım tarayıcının belge arayüzünü kullanır.

## 1.2 İlk dosyayı doğru dizinden çalıştırın

Depo kökündeyken `node labs/week-04/hello.js` komutunu çalıştırabilirsiniz.
`labs/week-04` klasörüne geçtikten sonra aynı dosyayı `node hello.js` ile
başlatırsınız. Önce hangi dizinde olduğunuzu yazdırın ve dosyanın o dizine
göre hangi yolda bulunduğunu doğrulayın. İki komutta da aynı dosyayı
seçtiğinizde aynı mesajı görmeyi bekleyin.

## 1.3 Yürütme sırası, yorumlar ve büyük küçük harf

Girdi değerleri işlenmeden önce okunur. Yukarıdaki üç bildirimde
`remaining`, ancak `capacity` ve `registered` değerleri hazırsa
hesaplanabilir. `remaining` ve `Remaining` iki ayrı addır. Yorum
işaretinden sonraki açıklama kodun niyetini anlatır. Bir koşulun neden
`>=` kullandığını belirten yorum, işareti değiştirmek isteyen kişiye
yardımcı olur.

Bazı satır sonlarında JavaScript kendiliğinden noktalı virgül ekler.
Özellikle `return` ifadesiyle döndürülecek değeri aynı satırda yazın.
Satır sonu araya girerse işlev `undefined` döndürebilir. Süslü ayraçlar
bir kod bloğunu, yuvarlak ayraçlar ise bu örneklerde çağrıyı veya gruplamayı
gösterir.

# 2. Değerlerin türleri, bağlamaların adları vardır

`12` ve `"12"` iki farklı değerdir. İlki sayı, ikincisi iki karakterli
dizgedir. Tür, bir değerle hangi işlemlerin yapılabileceğini ve işlemin ne
anlama geldiğini belirler. Ad ile değeri ayırmak için `const capacity = 12`
satırını okuyun. `capacity` bir bağlamanın adı, `12` ise değerdir.
Tablo 4.6'da programın işleyebileceği başlıca değerleri karşılaştırın.

**Tablo 4.6 - JavaScript değerleri**

| Tür veya kategori | Örnek | Campus Hub'daki kullanım |
|---|---|---|
| number | `12`, `2.5`, `NaN` | Kapasite ve süre |
| bigint | `9007199254740993n` | Çok büyük tamsayı |
| string | `"studio"` | Başlık ve kimlik |
| boolean | `true`, `false` | Karar sonucu |
| undefined | `undefined` | Henüz atanmadığı veya verilmediği belirtilen değer |
| null | `null` | Sözleşmede açıkça seçilen yokluk |
| symbol | `Symbol("label")` | Benzersiz özellik anahtarı |
| object | `{ capacity: 12 }` | Kayıt, dizi ve işlev nesneleri |

`typeof null` tarihsel olarak `"object"` döndürür. `null` değerini
açık eşitlikle denetleyin. `typeof []` sonucu da `"object"` olduğundan
diziyi belirlemek için `Array.isArray()` kullanın. `NaN` sayısal bir
hesabın veya dönüşümün sayı sonucu üretemediğini gösteren özel bir
`number` değeridir.

## 2.1 İfadeler bir değer üretir

Bir ifade bir değer üretir. `capacity - registered` sayıyı üretir,
`capacity >= registered` doğru veya yanlış değerini üretir. Bir atama,
ifadenin sonucunu bir bağlamaya yazar. Bir işlev çağrısından dönen değer
başka bir ifadenin içinde de kullanılabilir. Şekil 4.6'daki akışı izleyin.
Önce girdilerin değerini okuyun, işlemi çalıştırın ve sonucunu çağrının
girişine verin. Bu yüzden bir değeri üretmekle o değeri ekrana yazmak ayrı
adımlardır.

<!-- figure:javascript-evaluation -->

## 2.2 const, let ve yeniden atama

`const` bir adı başlangıç değerine bağlar ve aynı ada yeni bir değer
atanmasına izin vermez. Bağlandığı değer bir nesneyse nesnenin izin verilen
özellikleri yine değişebilir. `const event = { registered: 10 }` sonrasında
`event.registered += 1` geçerlidir. `event = {}` yeniden atama yapar ve
hata üretir. Bir döngü sayacı veya ilerleyen bir toplam gibi aynı adın
yeni bir değere işaret etmesi gerekiyorsa `let` kullanın.

`Object.freeze()` bir nesnenin doğrudan özelliklerini dondurur. İç içe
nesneler için ayrı bir karar gerekir. Bir veri sözleşmesinde hangi kısmın
değişebildiğini açıkça tanımlayın.

## 2.3 var, işlev kapsamı ve eski kodu okuma

`var`, blok kapsamı sağlayan `let` ve `const` öncesinde yaygın
olarak kullanılırdı. İşlev içindeki `var` adı, koşul bloğu kapandıktan
sonra işlevin içinde kalır. Aynı işlevde bir `var` bildirimini tekrar
yazmak mümkündür. İlk atama gerçekleşene kadar değeri `undefined`
olabilir. Tablo 4.7'de bildirimin kapsamını ve ilk okunabileceği zamanı
birlikte karşılaştırın.

**Tablo 4.7 - Bağlama bildirimleri**

| Bildirim | Kapsam | Başlatmadan önce okuma | Yeniden atama |
|---|---|---|---|
| `const` | Blok | `ReferenceError` | Yasak |
| `let` | Blok | `ReferenceError` | Geçerli |
| `var` | İşlev veya ilgili üst düzey ortam | Genellikle `undefined` | Geçerli |

Döngüde daha sonra çalıştırılacak işlevler aynı `var i` bağlamasını
okuyabilir. Döngünün sonunda hepsi son `i` değerini görür. `for`
başlığında `let i` kullanıldığında tur başına farklı bağlamalar oluşur.
Yeni kodda önce kapsamın sınırını ve yeniden atama ihtiyacını düşünün.

## 2.4 Dizgeler ve şablon dizgeleri

Dizge, metin verisidir. Tek veya çift tırnakla yazılabilir. Ters tırnakla
yazılan şablon dizgesinde `${...}` arasındaki ifade değerlendirilir.

```js
const title = "Data Lab";
const remaining = 2;
console.log(`${title}: ${remaining} seats`);
// Data Lab: 2 seats
```

Dizgeler değişmez değerlerdir. `trim()` ve `toLowerCase()` yeni dizgeler
üretir. Kullanıcının gördüğü başlıkla aramada kullanılacak düzenlenmiş metni
ayrı tutabilirsiniz. Metni HTML olarak yorumlatmadan ekrana yazmanın
yolunu 5. oturumda göreceksiniz.

# 3. İşleçler değerler arasında ilişki kurar

İşleç, bir veya daha fazla değer üzerinde işlem yapar. Çıkarma kapasiteyle
kayıt sayısından boş yeri hesaplar. `>=` işareti boş yeri gerekli eşikle
karşılaştırır. Kararın hangi durumda değiştiğini görmek için `remaining`
değerini önce eşikten bir küçük, sonra eşiğe eşit, sonra eşikten bir büyük
seçin. `===` tür dönüşümü uygulamadan karşılaştırır. `Object.is()`
işlevi de özdeşliği karşılaştırır ve işaretli sıfırla `NaN` için farklı
kurallar kullanır. Diziler ve nesneler için kimlik ile içerik karşılaştırması
ayrı sorulardır.

## 3.1 Tür dönüşümünü açıkça yapın

`"2" + 3` sonucu `"23"` olur. Toplama işlecinin bir girdisi dizge
olduğunda birleştirme gerçekleşebilir. Bir formdaki metni sayıya çevirmeden
önce boşluk, işaret, ondalık gösterim ve aralık için hangi girdilere izin
verdiğinizi belirleyin. `Number("")` sıfır verir, `parseInt("2x", 10)`
ise başlangıçtaki rakamları okuyup 2 döndürür. Tam girdinin doğrulanması
gerekiyorsa yalnızca dönüştürme sonucuna bakmak yeterli olmaz.

`Number.isFinite()` sonsuzluk ve `NaN` değerlerini ayırır.
`Number.isSafeInteger()`, tamsayı aritmetiğinde güvenli aralık şartını
da denetler. Yer isteği atölyesinde metni, dönüştürülmüş sayıyı ve
iş kuralının sonucunu ayrı ayrı göreceksiniz.

## 3.2 Doğruluk değeri ve kısa devre

Koşul değerlendirilirken JavaScript değeri doğru veya yanlış kabul eder.
Boş dizge, `0`, `0n`, `NaN`, `null`, `undefined` ve `false`
yanlış kabul edilir. Boş dizi ve boş nesne doğru kabul edilir.
`&&` ilk yanlış kabul edilen değerde, `||` ilk doğru kabul edilen değerde
durabilir. Her ikisi de değerlendirilen değerlerden birini döndürür.

`0 || 10` sonucu 10, `0 ?? 10` sonucu 0 olur. Çünkü `??` yalnızca
`null` veya `undefined` için sağ tarafa geçer. Bir etkinlikte 0 boş yer
geçerli bir sonuç olduğundan varsayılan değeri seçerken bu ayrım önemlidir.
`event.details?.room`, `details` bulunmadığında güvenli biçimde
`undefined` döndürür. Zorunlu verinin eksik olması için ayrıca hata
bildirimi planlayın.

## 3.3 Öncelik, gruplama, atama ve koşullu işleç

`3 + 2 * 4` sonucu 11, `(3 + 2) * 4` sonucu 20 olur. Ayraçlar
hesaplanacak alt ifadeyi açıkça gösterir. Bir koşulda `=` yazarsanız
atama gerçekleşir, `===` ise karşılaştırma yapar. `remaining > 0 ?
"open" : "full"` ifadesi iki etiketten birini üretir. Üç veya daha fazla
iş kuralı bir araya geldiğinde `if` bloklarıyla sıralamayı görünür
kılabilirsiniz. Karmaşık mantıksal ifadeyi önce alt koşullara ayırıp
her birine amacını gösteren bir ad verin.

# 4. Kontrol akışı işi seçer ve tekrarlar

Bir kararın dallarını sırayla izleyin. Önce girdinin geçerli olup olmadığına
karar verin. Geçerliyse kapasite ile isteği karşılaştırın. Eşitlik sınırını
hangi dalın kapsadığını özellikle işaretleyin. Bir döngüde benzer biçimde
bir sonraki adım koşula ve ilerlemeye bağlıdır. Şekil 4.7, karar ve
tekrarın neden aynı çizelgeyle izlenebildiğini gösterir.

<!-- figure:javascript-control-flow -->

## 4.1 switch ve koşullu işleç hangi kararlara uygundur?

`switch` bir değeri belirli seçeneklerle karşılaştırır. Örneğin
`"lab"`, `"talk"` ve `"workshop"` türleri için ayrı etiket
seçebilirsiniz. `case` karşılaştığı değer için ilk adımı verir.
`break`, `return` veya başka bir çıkış yoksa sonraki dala yürütme
sürebilir. Ortak davranış için bu geçişi kasıtlı kullanacaksanız bunu
belirtin. Eşik aralıkları için `if` daha doğrudan okunur. İki değerden
birini üretmek için koşullu işleç uygundur.

## 4.2 Döngünün durumu, koşulu, ilerlemesi ve çıkışı

Bir döngüye başlamadan önce işin hangi kısmını tamamladığınızı ifade eden
bir cümle yazın. Üç kartı sayarken, “`i` dizininden önceki kartlar işlendi”
cümlesi her turun başında doğru olmalıdır. Bu özelliğe döngü değişmezi
denir. Sonraki kartı işlediğinizde `i` değerini ilerletirsiniz. `i`
dizi uzunluğuna ulaştığında sıradaki kart kalmadığı için döngü biter.

**Tablo 4.8 - Uygun döngü seçimi**

| Biçim | Kullanım |
|---|---|
| `for...of` | Değerleri sırayla işle |
| `for` | Dizini, adımı veya yönü yönet |
| `while` | Her turdan önce bir koşulu sına |
| `do...while` | İlk turu mutlaka çalıştır |
| `for...in` | Sayılabilir dizge anahtarları üzerinde dolaş |

Boş dizi, tek öğe ve üç öğeyle döngüyü ayrı ayrı izleyin. İlerlemenin
`continue` sonrasında da gerçekleşip gerçekleşmediğini denetleyin.
Şekil 4.19, son geçerli dizinden sonraki ilk başarısız koşula kadar dört
denemeyi gösterir.

## 4.3 for...of ile yinelenebilir değerleri izleyin

`for (const event of events)` ifadesi her turda sıradaki etkinlik nesnesini
verir. Dizini kullanmayacaksanız değer üzerinden ilerlemek daha doğrudan
okunur. Dizin de gerekiyorsa `events.entries()` ile `[index, event]`
ikililerini alın. Dizi üzerinde ilerlerken asıl diziyi değiştirmek, sonraki
değerlerin konumunu değiştirebilir. Önce hangi kayıtların kaldırılacağını
belirleyip ayrı bir koleksiyon oluşturmanız incelemeyi kolaylaştırır.

## 4.4 Sayaçlı for döngüsüyle dizini yönetin

`for (let i = 0; i < events.length; i += 1)` üç parça içerir.
İlk parça bir kez çalışır. Koşul her turdan önce sınanır. Son parça turun
ardından ilerleme sağlar. Uzunluğu üç olan dizide geçerli dizinler 0, 1
ve 2'dir. `i = 3` olduğunda koşul yanlış çıkar. `<=` kullanırsanız
fazladan bir turda `events[3]` okunur ve sonuç `undefined` olur.
Son öğeden başa ilerlemek için `events.length - 1` değerinden başlayıp
`i >= 0` koşulunu kullanın ve her turda bir azaltın.

## 4.5 while ve do...while ilk sınamayı farklı yerde yapar

`while` önce koşulu değerlendirir. Koşul baştan yanlışsa gövdeye hiç
girilmez. `do...while` gövdeyi çalıştırıp koşulu ardından okur. İlk turda
boş bir kuyruğun değerini okuyacak bir yordamda ön test gerekir. En az
bir ölçümün mutlaka yapılacağı bir işte son test anlamlı olabilir.
`while` döngüsünde ilerlemeyi gövde içinde görünür kılın. Koşulu
etkileyen değerin hangi satırda değiştiğini saptayamıyorsanız sonsuz
döngü ortaya çıkabilir.

## 4.6 break, continue, iç içe döngüler ve etiketler

`break` içinde bulunduğu döngüyü bitirir. `continue` o turun kalan
satırlarını atlar. Sayaçlı `for` döngüsünde `continue` sonrasında
başlıktaki güncelleme çalışır. `while` döngüsünde güncelleme gövdede
`continue` sonrasına yazıldıysa atlanır. İç içe iki döngüde etiketsiz
`break` yalnızca iç döngüyü bitirir. Dış döngüyü bitirmek için bir etiket
kullanılabilir. Bir aramayı ayrı bir işleve alıp eşleştiği anda
`return` ile dönmek, aramanın giriş ve çıkışını görünür kılar.

## 4.7 for...in sayılabilir özellik anahtarlarını gezer

`for...in`, nesnenin sayılabilir dizge anahtarlarını gezer. Kendi
anahtarlarının yanında prototipten gelen sayılabilir anahtarları da
görebilir. Bir kayıt yalnızca kendi girişleriyle işlenecekse
`Object.entries(record)` ile kendi sayılabilir dizge anahtarlarını
ve değerlerini okuyun. Sembol anahtarları bu iki biçimde de bulunmaz.
Dizi değerleri için `for...of` seçin. Bir dizide `for...in` ile
görülen dizin anahtarı dizge türündedir.

# 5. İşlev hesaplamaya ad verir ve sınır çizer

Kapasiteyle kayıt sayısını okuyan bir işlev, aynı hesabın başka bir
terminal programında, tarayıcıda ve sınamada kullanılmasını sağlar.
İşlev bildiriminde hangi girdilere ihtiyaç olduğunu, hangi sonucu
vereceğini ve geçersiz girdiye ne yapacağını belirleyin. Şekil 4.8
argümanların çağrıya girmesini, yerel hesaplamayı ve dönüş değerini gösterir.

```js
function seatsRemaining(capacity, registered) {
  return Math.max(0, capacity - registered);
}
console.log(seatsRemaining(12, 10)); // 2
```

Bu küçük örnek sayısal ve geçerli girdileri varsayar. Sınırda metin veya
geçersiz bir kayıt geliyorsa önce kurallarla doğrulayın.

<!-- figure:function-call-boundary -->

## 5.1 Parametreler girdiyi tanımlar, argümanlar değerleri sağlar

Parametre bildirimdeki addır. Argüman ise çağrı sırasında bu ada bağlanan
değerdir. Bir argüman verilmezse değer genellikle `undefined` olur.
Varsayılan parametre, argüman atlandığında veya `undefined` verildiğinde
çalışır. `null` bu varsayılanı devreye sokmaz. `...rest` kalan
argümanları bir diziye toplar. Nesneyi parametrede parçalayarak
`{ capacity, registered }` gibi alanları adlarıyla alabilirsiniz.
Bu biçim alan sırasına bağımlılığı azaltır. Nesnenin kendisi yoksa
parçalama işleminden önce onu ele alın.

## 5.2 Bir çağrı tek bir JavaScript değeri döndürür

`return` işlevi bitirir ve bir değeri çağırana verir. `return`
yazılmadığında veya değersiz yazıldığında çağrı `undefined` döndürür.
`console.log()` ekrana yazdırır. Ekranda bir sayı görmeniz, işlevin o
sayıyı döndürdüğünü kanıtlamaz. Bir hesaplama hem değer hem de açıklama
sağlayacaksa bunları tek bir nesnede paketleyebilirsiniz. Örneğin
`{ kind: "open", remaining: 2 }` hem kararı hem kalan yeri taşır.

### Çağıran kod sonuçları birbirinden ayırabilsin

Yer isteği reddedildiğinde sonucun bir tür alanı taşıması yararlıdır.
`{ kind: "invalid", reason: "format" }` ile
`{ kind: "unavailable", remaining: 1 }` farklı tepki gerektirir.
Birincisinde giriş düzeltilir. İkincisinde geçerli istek için daha küçük
bir sayı seçilir. Başarı ve hata biçimlerini tasarlarken her dalın
tüketicinin kullanabileceği bilgi taşımasını sağlayın. 7. oturumda
TypeScript ile bu tür alanının sonuç biçimini daraltmasını inceleyeceğiz.

## 5.3 İşlev çağrısının farklı biçimleri

Tablo 4.9'daki ifadelerde noktanın ve `new` sözcüğünün yerini izleyin.
Bir işleve başvurmak, işlevi o anda çağırmaktan farklı bir işlemdir.
`events.map(titleOf)` işlevi yöntem çağrısına verir.
`events.map(titleOf())` önce `titleOf` işlevini çağırıp sonucunu
`map` yöntemine verir.

**Tablo 4.9 - Çağrı biçimleri ve başlıca anlamları**

| Biçim | Görevi |
|---|---|
| `f(x)` | Doğrudan çağrı |
| `obj.f(x)` | Alıcısı olan yöntem çağrısı |
| `items.map(f)` | Başka işleve geri çağrı olarak verme |
| `f.call(obj, x)` | Alıcıyı açık vererek çağırma |
| `f.apply(obj, args)` | Alıcıyı ve dizi benzeri argümanları verme |
| `f.bind(obj)` | Alıcısı bağlı yeni çağrılabilir değer üretme |
| `new Model(x)` | Kurucu çağrısı |
| `f(...args)` | Yinelenebilir argümanları yayma |

## 5.4 İşlev bildirimi, işlev ifadesi ve ok işlevi

`function count() { ... }` bir bildirimdir. `const count = function
() { ... }` bir işlev ifadesinin değerini ada bağlar. Ok işlevinde
`event => event.title` bir ifade gövdesidir ve değerini döndürür.
Süslü ayraçla yazılan blok gövdesinde açık `return` gerekir.
Nesne ifadesini doğrudan döndürmek için `event => ({ id: event.id })`
biçiminde ayraç kullanın. Ok işlevi kendi `this` bağlamasını
oluşturmaz ve `new` ile kurucu olarak çağrılamaz.

## 5.5 Kapsam, bir adın nerede okunabileceğini belirler

Bir işlev, tanımlandığı metinsel çevredeki adlara erişebilir. Bu kurala
sözcüksel kapsam denir. İçerdeki bir bağlama dışarıdakiyle aynı adı
kullanırsa o kapsamda içteki ad bulunur. Dıştaki bağlama kendi değerini
korur. Bir çağrının nereden yapıldığı, işlevin dışarıdaki sözcüksel
adları nerede aradığını değiştirmez. Bir hata ayıklayıcıda Scope panelini
açıp önce yerel bağlamaları, ardından dış kapsamı inceleyin.

## 5.6 Yan etkiler, saf hesaplamalar ve komut-sorgu ayrımı

Saf hesaplama aynı girdiler için aynı sonucu üretir ve gözlemlenebilir
dış durumu değiştirmez. Boş yer sayısı buna örnektir. Ekrana yazmak, bir
nesneyi değiştirmek ve dosyaya kayıt yapmak yan etkidir. Programın
görünür davranışı için bu etkiler gereklidir. Bunların nerede oluştuğunu
açık tutarsanız model sınamalarını tarayıcıdan bağımsız çalıştırabilirsiniz.
Sonucu okuyan sorguyla durumu değiştiren komutu ayrı adlandırın.

# 6. Diziler sıralı koleksiyonları modeller

Dizinin sırası önemlidir. İlk kayıt 0 dizininde yer alır. Üç kayıtlı bir
dizide uzunluk 3, son geçerli dizin 2'dir. Son öğe için
`events.at(-1)` de kullanılabilir. Dizi boşsa son öğe de
`undefined` olur. Şekil 4.9'da dizin ile uzunluğun farklı sorulara
yanıt verdiğine dikkat edin. Bir etkinliği kimliğiyle bulmakla dizideki
konumuyla seçmek ayrı işlemlerdir. Sıralama veya filtreleme konumu
değiştirebilir, etkinlik kimliği aynı kalır.

<!-- figure:javascript-array-indexes -->

## 6.1 Yoğun diziler, boş dizinler ve açık yokluk

`[undefined]` dizisinde 0 dizinine bir değer atanmıştır. `Array(1)`
ise uzunluğu 1 olan bir dizi oluşturur ve 0 dizininde kendi özelliği
bulunmaz. Her ikisini de `[0]` ile okuyunca `undefined` görebilirsiniz.
`Object.hasOwn(array, 0)` ayrımı gösterir. `map` seyrek dizide
boş dizinlerde geri çağrıyı atlayabilir. `for...of` sırayla okurken
o konumda `undefined` verir. Veride bilinen bir yokluğu açık bir
iş değerine bağlayın. Çoğu ders örneğinde yoğun diziler işlenir.

## 6.2 Yerinde değişiklik ve kopyalama sözleşmeleri

Tablo 4.10'daki yöntemleri kullanmadan önce şu soruyu sorun. Çağıran,
verdiği diziyi daha sonra aynı sırada görmek istiyor mu? `sort()`
diziyi yerinde sıralar. `toSorted()` sıralı yeni bir dizi verir.
`slice()` bir aralık kopyalar. Kopya sığdır, yani iki dizideki
aynı nesneye erişilebilir. Nesneye de bağımsız bir değer gerekiyorsa
hangi iç alanların kopyalanacağını ayrıca planlayın.

**Tablo 4.10 - Yaygın dizi işlemleri**

| İşlem | Sonuç | Kaynak diziye etkisi |
|---|---|---|
| `push`, `pop` | Sona ekleme, sondan çıkarma | Yerinde değiştirir |
| `unshift`, `shift` | Başa ekleme, baştan çıkarma | Yerinde değiştirir |
| `splice` | Konumdan ekleme veya çıkarma | Yerinde değiştirir |
| `slice` | Aralığın sığ kopyası | Yapısını korur |
| `sort`, `reverse` | Sıralama veya ters çevirme | Yerinde değiştirir |
| `toSorted`, `toReversed` | Yeni sırada sığ kopya | Yapısını korur |
| `toSpliced`, `with` | Değiştirilmiş yeni dizi | Yapısını korur |

## 6.3 Parçalama ve yayma konumları görünür kılar

`const [first, second] = events` dizinin ilk iki konumundaki değerleri
bağlar. Eksik bir konumda `undefined` elde edilir. Parçalamadaki varsayılan
değer yalnızca `undefined` için kullanılır. `const [first, ...rest] =
events` baştaki değeri ve kalan öğelerin yeni dizisini verir. Yayma
işlemi `[...events, next]` biçiminde yeni bir dizi oluşturur.
`rest` girdileri toplar, yayma ifadesi ise bir kaynağın değerlerini
başka bir konuma açar.

## 6.4 Dönüşüm yöntemleri niyeti açıklar

`filter` öğeleri koşula göre seçer. `map` seçilen her öğeden yeni bir
değer türetir. `find` ilk eşleşmeyi, `some` en az bir eşleşme olup
olmadığını, `every` bütün öğelerin koşulu sağlayıp sağlamadığını
bildirir. Boş dizide `some` sonucu yanlış, `every` sonucu doğrudur.
`reduce` bir birikim değeri taşır. Boş koleksiyon için başlangıç
değeri verin. Şekil 4.10, önce uygun etkinliklerin seçilmesini, sonra
başlıklarının türetilmesini gösterir.

<!-- figure:javascript-array-pipeline -->

## 6.5 Dizi işlemlerini Campus Hub üzerinde izleyin

Üç etkinliği birer kimlik ve boş yer değeriyle düşünün. Uygunluğu filtre,
görünür etiketi dönüşüm, alfabetik veya sayısal düzeni sıralama belirler.
Sayısal sıralamada `(a, b) => a.remaining - b.remaining` kullanırsanız
sonucun işaretine göre hangi öğenin önce geleceği belirlenir. İki sayı
eşitse yöntem girdideki sıralarını korur. Eşitlik için iş kuralınızda
başka ölçüt varsa onu karşılaştırıcıya ekleyin.

Şekil 4.11'de gerçek tarayıcı çıktısında döngü izleri, işlev dönüşleri ve
dizi işlemleri yan yana görülür. Şekil üzerindeki İngilizce etiketlerden
`original` kaynak listeyi, `copied` kopyalanan listeyi, `index`
ise dizini belirtir. Kaynak listeyle değiştirilmiş sonucu karşılaştırın.

<!-- media:week-04-language-evidence -->

## 6.6 Etkinlikleri açık bir karşılaştırma kuralıyla sıralayın

Dört etkinlik B, C, A, D sırasıyla gelsin. Sırasıyla 2, 10,
2 ve 0 boş yerleri vardır. Campus Hub arama sayfası daha çok
boş yeri olan etkinlikleri üstte gösterecekse C, A ve B'den
önce gelir. A ile B'nin eşitliğinde ise ayrı bir kurala
ihtiyaç vardır. Sıralama atölyesindeki Şekil 4.38, bu iki
etkinlik için farklı sıralama kurallarını karşılaştırır.

Önce metinle sayının nasıl karşılaştırıldığını ayırın.
Dizinin varsayılan sıralaması, tanımlı öğeleri dizgeye
dönüştürür ve 16 bitlik Unicode Dönüşüm Biçimi'nin
(UTF-16) kod birimlerini karşılaştırır.
`[2, 10, 2, 0].toSorted()` sonucunda `[0, 10, 2, 2]`
elde edilir. `"10"` dizgesi `"1"` ile başlar ve `"1"`,
`"2"` değerinden önce gelir. Sayılardan oluşan bir dizide
`(a, b) => a - b` küçük sayıları öne alır. Etkinlik
kayıtlarından oluşan bir dizide önce okunacak özelliği,
sonra sayfanın ihtiyaç duyduğu sıralama yönünü seçin.

```js
function compareBySeats(a, b) {
  return b.remaining - a.remaining;
}
```

İkinci bir ölçüt gerektiğinde boş yer karşılaştırmasını yeniden
kullanın. İlk sonucu saklayın ve sayılar farklıysa bu sonucu
hemen döndürün. Kimlik, boş yerler eşitse devreye girer.

```js
function compareBySeatsThenId(a, b) {
  const seatOrder = compareBySeats(a, b);
  if (seatOrder !== 0) return seatOrder;

  if (a.id < b.id) return -1;
  if (a.id > b.id) return 1;
  return 0;
}
```

`a` ve `b`, sıralama işleminin karşılaştırmak üzere
verdiği iki kayıttır. İşlev işaretli bir sayı döndürür.
Negatif sonuç `a` kaydını `b` kaydından önce, pozitif
sonuç sonra yerleştirir. Sıfır, seçilen ölçütlerin eşit
olduğunu gösterir. C ile B karşılaştırıldığında 2'den 10
çıkarılır ve -8 elde edilir. C önce gelir. B ile A'nın
boş yerleri 2'şer olduğu için ilk karşılaştırma sıfır
döndürür. İkinci işlev, bu durumda etkinlik kimliklerine
bakar. Örnekte B, A'dan sonra geldiği için 1 döndürür.
Önce A yer alır.

### Eşitlik durumunda uygulanacak kuralı seçin

Eşit etkinlikler girdi sırasını koruyacaksa
`events.toSorted(compareBySeats)` kullanın. Buna
**kararlı sıralama** denir. İlk girdide sonuç C, B, A, D
olur. Girdi D, A, C, B sırasına çevrilince C, A, B, D
elde edilir. Eşit sayılan iki kaydın birbirine göre
konumu, her çalıştırmada girdideki sırayı izler.

Farklı istemciler aynı doğrulanmış kayıtları aynı sırada
gösterecekse `events.toSorted(compareBySeatsThenId)`
ile benzersiz kimliği son ölçüt olarak kullanın.
Bu durumda her iki girdi de C, A, B, D sırasını verir.
Örnekte sabit kimlikler karşılaştırılır. Aksan içeren
veya harf sırası dile göre değişen etkinlik adlarını
sıralamak için etkinlik planı atölyesindeki gibi yerel
ayara duyarlı bir karşılaştırma kullanın. Bu karşılaştırma
da eşitlik verirse son ölçüt olarak benzersiz kimliği
kullanmak, sırayı girdiden bağımsız kılar.

`toSorted()` yeni bir dizi döndürür ve kaynak dizinin
sırasını korur. `sort()` dizinin kendisini yeniden
sıralar. Aynı diziyi tutan her çağıran bu değişikliği
görür. Yeni dizi, özgün kayıtların referanslarını
taşımaya devam eder. Atölyedeki karşılaştırıcı kayıtları
okur ve alanlarına atama yapmaz.

### Karşılaştırıcıyı ikili ve üçlü örneklerle sınayın

Sıralama motoru hangi öğeleri hangi sırada
karşılaştıracağına kendi karar verebilir. Geri çağırım,
aynı ikiliyi her gördüğünde tutarlı bir sonuç vermelidir.
Bir kaydı kendisiyle karşılaştırınca sıfır elde edilmelidir.
Argümanların yerleri değiştiğinde işaret tersine dönmeli,
eşitlik varsa iki sonuç da sıfır kalmalıdır. A, B'den
önce veya B ile eşit sıradaysa ve B de C'den önce veya
C ile eşit sıradaysa aynı ilişki A ile C arasında da
geçerli olmalıdır. Bu özellikler sırasıyla yansıma,
işaretlerin ters simetrisi ve geçişlilik olarak adlandırılır.

Örneğin `(a, b) => a.remaining > b.remaining` bir
Boole değeri üretir. Sıralama karşılaştırıcısında
`true` 1'e, `false` 0'a dönüşür. Boş yerler farklıysa
işlev bir yönde “sonra”, diğer yönde “eşit” der.
Karşılaştırıcı iki yönü de ayırt etmelidir. Geri çağırımın
içinde yer sayılarını değiştirmeyin ve kaç kez çağrılacağına
dayanarak karar vermeyin. `undefined` bir alan, çıkarma
işlemini `NaN` sonucuna götürebilir. Sıralama bu sonucu
sıfır olarak ele alır. Sıralamadan önce kayıt sözleşmesini
denetleyin. Atölye sınamaları örnek verideki ikilileri
ve üçlüleri denetler, ardından iki girdi sırası için
elde edilen listeleri karşılaştırır.

# 7. Nesneler adlandırılmış bilgileri modeller

Dizi sıralı üyeler, nesne ise adları olan bilgiler taşır. Bir etkinlikte
`{ id: "data", capacity: 12, registered: 10 }` yazdığınızda hangi
sayının kapasite olduğu doğrudan görülür. `event.capacity` bilinen
anahtarı okur. `event[field]` ise `field` değişkeninden gelen anahtarı
kullanır. İsteğe bağlı bir iç alan için `event.room?.name` yazılabilir.
Zorunlu alanı her seferinde varsayılan bir değerle kapatmak yerine
veri girişinde kuralı doğrulamak, hatanın kaynağını görünür kılar.

## 7.1 İlkel değer kopyalama ve nesne kimliği

Bir sayı başka bir ada atandığında sayı değeri aktarılır. Nesne başka
bir ada atandığında her iki ad aynı nesneye başvurabilir. Şekil 4.12'de
iki adın aynı karta ulaşmasını izleyin. Bir ad üzerinden
`event.registered += 1` yapıldığında diğer ad üzerinden okunan kayıt
sayısı da değişir. `{ ...event }` yeni bir dış nesne verir. İçindeki
başka bir nesne ayrı kopyalanmadıkça iki dış nesne onu paylaşır.
İşlevlere de değer geçirilir. Geçirilen bir nesne başvurusu üzerinden
yapılan özellik değişikliği çağıran kod tarafından görülebilir.

<!-- figure:value-reference-identity -->

### Değiştireceğiniz yolu kopyalayın

İki öğretim elemanının aynı yayımlanmış etkinlik için ayrı oda önerileri
hazırladığını düşünün. `{ ...event }` ifadesi yeni bir dış kayıt oluşturur.
İki taslak da önceki `room` nesnesine başvuruyorsa `draft.room.name`
ataması ikisinden de okunabilen odayı değiştirir. Kimliği her düzeyde
`===` ile ayrı sınayın. Dış kayıtlar için sonuç yanlış, oda nesneleri
için doğru olabilir.

Yalnızca oda adı değişecekse dış kayıttan odaya kadar uzanan yolu
kopyalayın. `{ ...event, room: { ...event.room, name: "Lab B" } }`
paylaşmayı amaçladığınız alanları korur ve oda için yeni bir nesne
oluşturur. Desteklenen verinin bağımsız bir anlık kopyası için
`structuredClone(event)` kullanılabilir. İşlem yeni bir nesne ağı
kurarken ağın içindeki ortak başvuruları ve döngüleri korur. Map ve Date
gibi değerleri destekler. İşlevler ve Belge Nesne Modeli (DOM, Document
Object Model) düğümleri bu yolla kopyalanamaz. Özellik tanımlayıcıları
ve özel prototipler de kopyalama sözleşmesinin dışındadır. Tarayıcı ve
Node.js bu işlemi sağlar. Şekil 4.22, yayımlanan kaydın sığ kopyayla
paylaştığı oda değiştiğinde üç kopyalama yolunun sonucunu gösterir.

Kopyalama biçimini amaca göre seçin. Yerel bir değişiklikte gereken yolu
kopyalayıp diğer veriyi paylaşabilirsiniz. Daha sonra bağımsız
kullanılacak bir anlık kopyada, veri türleri ve ağın boyutu uygunsa
yapılandırılmış kopyalama kullanabilirsiniz. 14.4. bölümde göreceğiniz
JSON (JavaScript Object Notation) dönüşümü JSON veri modeline uyar.
Bunu ancak o temsil uygulamanın veri sınırına uygunsa seçin.

## 7.2 Özelliğin varlığı, sahipliği, gezilmesi ve silinmesi

Bir özelliği okuyup `undefined` almak, özelliğin hiç bulunmadığını
kanıtlamaz. Kendisine `undefined` atanmış olabilir. `Object.hasOwn`
nesnenin kendisinde olup olmadığını, `in` işleci ise prototip zinciri
dâhil bulunup bulunmadığını gösterir. `Object.keys` kendi sayılabilir
dizge anahtarlarını verir. `Reflect.ownKeys` kendi sembol anahtarlarını
ve sayılabilir olmayan anahtarları da görür. `delete`, silinebilir
kendi özelliğini kaldırır. Prototipte aynı ad varsa bir sonraki okumada
o değere ulaşılabilir.

### Özelliğin hangi işlemlere izin verdiğini inceleyin

Bir özelliğin anahtarı ve değerinin yanında davranış kuralları da vardır.
`Object.getOwnPropertyDescriptor(record, "id")` ile nesnenin kendi
özelliğine ait bu kuralları inceleyebilirsiniz. Veri özelliğinin
`writable` alanı, değere atama yapılıp yapılamadığını gösterir.
Erişimci tanımlayıcısı ise okuma veya yazma sırasında çağrılan
`get` ya da `set` işlevini tanımlar. Her iki biçim de
`enumerable` ve `configurable` alanlarına sahip olabilir. İlki
dizge anahtarları için `Object.keys()` gibi işlemleri, ikincisi
özelliğin silinmesini ve kurallarının sonradan değiştirilmesini etkiler.

Tarayıcının Console panelinde şu denemeyi yapın. Nesne gösterimi
olağan, düzenlenebilir bir özellik oluşturur. İkinci özellik
`Object.defineProperty()` ile daha sıkı varsayılanlarla eklenir.

```js
const record = { id: "garden" };
Object.defineProperty(record, "revision", { value: 2 });
const revision = Object.getOwnPropertyDescriptor(record, "revision");
console.log(Object.hasOwn(record, "revision"), record.revision);
console.log(Object.keys(record).join(","));
console.log(revision.writable, revision.enumerable, revision.configurable);
```

Üç satır sırasıyla `true 2`, `id` ve `false false false` olur.
Bir özelliği okumak, listelemek ve değiştirmek ayrı kurallara tabidir.
Normal bir kayıtta `Object.freeze()`, yeni özellik eklenmesini ve
mevcut özelliklerin yeniden yapılandırılmasını engeller. Kendi veri
özelliklerini de yazmaya kapatır. İç içe kayıtlar değişebilir. Tasarım
gereği içteki veri de değişmeyecekse her düzeyde nasıl üretileceğini
ve hangi başvuruların paylaşılacağını belirleyin.

# 8. Hatalar araştırılabilir kanıt sağlar

`SyntaxError` kaynak metnin ayrıştırılamadığını, `ReferenceError`
bir ada erişilemediğini, `TypeError` ise değerin istenen işlemi
desteklemediğini gösterebilir. Hata yığınında kendi kodunuzdaki ilk ilgili
satırı bulun. Kesme noktası koyup girdiyi, türünü ve çağrı yığınını okuyun.
Şekil 4.13'te gözlemden nedene, düzeltmeden yeniden sınamaya geçişi izleyin.

`try` içinde hata çekebilecek işlemi sınırlayın. `catch` ile hatayı
sınıflandırın. Beklenen bir kullanıcı giriş hatasını anlaşılır sonuçla
bildirin. Bilinmeyen bir program hatasını sessizce yutmak, sonraki
hesaplamada yanlış verinin kullanılmasına yol açabilir. `finally`
kaynakları serbest bırakmak için yararlıdır. Bu bloktan yeni bir dönüş
veya hata çıkarmak önceki sonucu geçersiz kılabileceğinden dikkat edin.

<!-- figure:javascript-debugging -->

## 8.1 Hatanın nedenini koruyun ve işlemi temiz biçimde sonlandırın

Robotik Gecesi önizlemesi, etkinlikte kaç boş yer kaldığını
göstersin. Kapasite 4 ve kayıt sayısı 1 olduğunda ekranda
3 boş yer görünür. Kapasite 0 geldiğinde önizleme
hatasıyla iki farklı kişi ilgilenir. Öğrenci, etkinlik
bilgilerinin nasıl düzeltileceğini öğrenmek ister. Hatayı
araştıran kişi ise kayıt defterinin kapasiteyi reddettiğini
bilmek ister.

`new RegistrationLedger(capacity, registered)` ifadesi,
bu iki sayıdan bir yer sayacı oluşturur. 12.2. bölümde
anlatılan yapıcı, sayılardan biri izin verilen aralığın
dışına çıkarsa `RangeError` üretir.
Önizleme bu hataya bağlam ekler ve asıl hatayı saklar.
Bunun için `Error` sınıfını genişleten küçük bir
`PreviewError` sınıfı tanımlar ve `name` özelliğini
`"PreviewError"` yapar. Sınıf üst sınıfın yapıcısını
kullanır. İlk argüman iletiyi, ikinci argüman hatanın
nedenini taşıyabilir.

```js
function preparePreview(event) {
  const { title, capacity, registered } = event;
  let ledger;
  try {
    ledger = new RegistrationLedger(capacity, registered);
  } catch (cause) {
    if (!(cause instanceof RangeError)) throw cause;
    throw new PreviewError("Could not build the event seat preview.", { cause });
  }
  return { title, remaining: ledger.remaining };
}
```

Yapıcı tamamlanırsa yürütme `catch` bloğundan sonraki
dönüş satırına geçer. Bir hata fırlatırsa yürütme
`catch` bloğuna atlar ve fırlatılan değer `cause`
adına bağlanır. İlk satır, bu katmanın açıklayabildiği
aralık hatasını denetler. Başka bir değer gelirse
aynı değer yeniden fırlatılır. Aralık hatasında yeni
hata nesnesi hangi işlemin başarısız olduğunu belirtir
ve asıl hatayı `cause` özelliğinde saklar. Hata
ayıklayıcı hem `error.name` hem de `error.cause.message`
değerini inceleyebilir. Yeni hata ile nedeni farklı
bilgiler taşır ve yığın izleri farklı olabilir.

`try` bloğu yapıcı çağrısını çevreler. Çağıran kod
`null` gönderirse özellikleri ayrıştırma işlemi bloğa
girmeden önce hata üretir. Burada yorumlanabilecek bir
kapasite alanı yoktur. Bu `TypeError`, argümanın yapısıyla
ilgilidir. Önizleme hatası atölyesindeki Şekil 4.42,
bilinen kapasite hatasının iki katmandan nasıl geçtiğini
gösterir.

### Bilinen sonucu arayüz sınırında ele alın

Çağıran kod önizlemeyi başlatır ve düğmeyi meşgul
olarak işaretler. `preparePreview()` işlevini çağırır.
Başarıyı ya da tanıdığı hatayı, arayüzün işleyebileceği
bir sonuç kaydına dönüştürür. `finally` bloğu her iki
durumda da meşgul işaretini temizler.

```js
function attemptPreview(event, setBusy) {
  setBusy(true);
  try {
    return { ok: true, preview: preparePreview(event) };
  } catch (error) {
    if (!(error instanceof PreviewError)) throw error;
    return { ok: false, error };
  } finally {
    setBusy(false);
  }
}
```

Başarı durumunda `return`, başarı kaydını hazırlar.
Kayıt çağırana ulaşmadan önce `finally` bloğu çalışır.
Geçersiz kapasitede `catch` başarısızlık kaydını
hazırlar ve aynı temizleme işlemi yapılır. Beklenmeyen
hata `catch` içinde yeniden fırlatılır. Yürütme
deyimden çıkarken temizleme yine gerçekleşir. Temizleme
değer döndürürse ya da hata fırlatırsa bekleyen sonucun
yerini alabilir. Asıl sonucu taşımak için temizleme
işini dar tutun ve normal biçimde tamamlanmasını sağlayın.

Atölyedeki geri çağırım düğmenin `disabled` özelliğini
değiştirir ve `true` ile `false` değerlerini kaydeder.
İki güncelleme de tek bir eşzamanlı çağrıda gerçekleşir.
Tarayıcı ekrana ancak iki güncelleme bittikten sonra
çizebilir. Bu nedenle geri çağırımın iki kez
çalıştığını iz kaydı gösterir. 6. bölümde ağ yanıtını
bekleyen işlemleri inceleyeceksiniz. Bu işlemlerde
yükleme durumu birden fazla ekran güncellemesi boyunca
görünür kalabilir.

Bu örnekteki `instanceof PreviewError` denetimi gibi
kararları belirli bir hata türüne dayandırın. İnsanlar
için yazılan iletiler değişebilir veya çevrilebilir.
Arayüz öğrenciye ne yapabileceğini anlatan ayrı bir
ileti gösterir. Laboratuvardaki tanı alanı, başarısız
işlemi ve asıl nedeni örnek verilerle gösterir.
Başka bir etkinlikte hata araştırırken dıştaki hatayla
birlikte ilk başarısız argümanı inceleyin.

# 9. Küçük sınamalar davranışı tekrarlanabilir kılar

Bir sınamayı üç adımda okuyun. Önce girdiyi hazırlayın. Hesabı çağırın.
Sonucu beklenen değerle karşılaştırın. 0 boş yer ve eşik değerine eşit
boş yer, koşulun sınırını sınar. Bir nesneyi yanlış türde veren deneme
hata kararını sınar. Kaynak dizinin aynı sırada kaldığını doğrulayan
deneme ise kimlik ve değişiklik sözleşmesini sınar.

```js
import test from "node:test";
import assert from "node:assert/strict";

test("exactly enough seats are eligible", () => {
  const remaining = 2;
  const requested = 2;
  assert.equal(remaining >= requested, true);
});
```

Bu örneği `.mjs` dosyası olarak kaydedip `node --test dosya.mjs`
ile çalıştırın. Çıktıda adlandırılan sınamanın geçtiğini görürsünüz.
Laboratuvarda karşılaştırmayı doğrudan yinelemek yerine gerçekten
kullandığınız işlevi içe aktarın. Böylece üretim kodundaki yanlış
karşılaştırma sınamayı etkiler.

## 9.1 Kapanış anı sınamasını tekrarlanabilir kılın

Campus Hub, kayıtların `2026-12-18T15:00:00.000Z` anında
kapanacağını ilan etsin. Sondaki `Z`, Eşgüdümlü Evrensel
Zamanı (UTC, Coordinated Universal Time) gösterir. Duyuruda
yazılı ana gelindiğinde kayıtlar kapanmış olmalıdır.
Bitiş anı, kabul edilen zaman aralığının dışında kalan
**üst sınırdır**. Bu andan önce başvuru kabul edilebilir.
Bitiş anındaki bir başvuru reddedilir. Şekil 4.44,
sınayacağımız üç anı işaretler.

JavaScript bu anları, UTC ile 1 Ocak 1970'in başlangıcından
itibaren geçen tamsayı milisaniye sayısıyla gösterebilir.
Atölye, ilan edilen zaman damgasını `Date.parse()` ile
okuyup bitiş değerini elde eder. Uygulama gerçek bir
etkinliği denetlerken geçerli zamanı `Date.now()` ile
okuyup sayıyı karar işlevine verebilir. Karar işlevi
zamanı argüman olarak aldığı için bir sınama, beklemeden
ve bilgisayarın saatini değiştirmeden istediği anı seçebilir.

```js
function canRegisterAt(now, deadline) {
  if (!Number.isSafeInteger(now) || !Number.isSafeInteger(deadline)) {
    throw new RangeError("Both instants must be safe integer millisecond values.");
  }
  return now < deadline;
}
```

`now` sınanan andır. O anki gerçek zaman veya sınama
için seçilmiş sabit bir değer olabilir. `deadline`,
etkinlik için ilan edilen bitiş anıdır. İki argüman
aynı birimi kullanır. Denetim, geçersiz sayısal
değerleri ve zaman damgası dizgelerini karşılaştırmadan
önce reddeder. Böylece JavaScript'in karşılaştırma
sırasında örtük dönüşüm yapması önlenir. İşlev, çağıran
kodun önceden zaman değeri olarak yorumladığı değerleri
karşılaştırır. Tarih çözümleme ve saat dilimi seçimi
çağıran koda aittir. Yayındaki hizmet, etkinliğin bitiş
anını kendi saatini kullanarak uygular. Tarayıcıdaki
atölye, kuralı yerel bir hesap olarak incelemenizi sağlar.

### Durumları gereksinimden çıkarın

Sabit bir bitiş anı için üç durum yazın. Bir milisaniye
önce `true` bekleyin. Tam bitiş anında `false`,
bir milisaniye sonrasında yine `false` bekleyin. Bu
komşu değerler geçişin iki yanını ve tam sınırdaki
kararı sınar. Ayrı bir geçersiz girdi sınamasına
`NaN` gibi bir argüman verin. Bu durumda denetimin
hata fırlatması gerekir. Böylece kapanmış kayıtla
kullanılamayan zaman değerini ayırırsınız.

Sınama dosyası beklenen üç kararı örnek veri olarak
saklar ve her satıra ayrı bir sınama adı verir.
`assert.equal(canRegisterAt(deadline + offset, deadline), expected)`
ifadesi kuralı sabit bir girdiyle çağırır. Boole
sonucunu yazılı gereksinimden alınan değerle
karşılaştırır. Beklenen değerler de uygulamadaki aynı
karşılaştırmayla hesaplansaydı kural değiştiğinde iki
taraf birlikte değişebilirdi. Kodu çalıştırmadan önce
beklenen değerleri gereksinime göre belirleyin.

### Sınamanın olası hatayı yakaladığını doğrulayın

Atölyede bilerek hatalı yazılmış bir `<=` kuralı
vardır. Bu kural bitişten bir milisaniye önce ve
sonra doğru kuralla aynı sonucu verir. Yalnızca
eşitlikte farklı karar verir. Hatalı kural seçildiğinde
ortadaki satırda beklenen sonuç **Kapalı**, gözlenen
sonuç **Açık** olur. Şekil 4.45 bu tek uyuşmazlığı
gösterir. Geçen diğer iki satır, sıradan erken ve geç
örneklerin tek başına bu hatayı neden yakalayamadığını
açıklar.

Sonraki sınır sınamalarında da aynı yöntemi kullanın.
Gereksinimi belirleyin, yapılması olası bir karşılaştırma
hatası seçin ve yazdığınız durumun bu hatayı yakaladığını
doğrulayın. Sınamayı gerçek saatten bağımsız kurun ve
her durumu temsil ettiği anla adlandırın. Geçen
sınamalar, seçtiğiniz durumlarda kuralın nasıl çalıştığını
belgeler. Saat bilgisinin nereden geldiği veya sunucunun
son isteği hangi anda kabul ettiği ayrı bir gereksinimse
onu ayrıca inceleyin.

# 10. Yürütme, hazırlık, çağrılar ve dönüşler

Bir işlev çağrıldığında çalışma zamanı o çağrıya ait parametreleri ve yerel
bağlamaları hazırlar. İşlev başka bir işlevi çağırırsa yeni çağrı
yığının üstüne gelir. İçteki iş bittiğinde denetim önce çağırana,
ardından daha dıştaki adıma döner. Şekil 4.14, çağrı çerçeveleriyle
sözcüksel bağlamaların ilişkisini gösterir.

Özyinelemede bir işlev daha küçük bir sorun için kendini çağırabilir.
İki şeyi önceden belirtin. Temel durum çağrıyı nasıl durdurur? Her adım
sorunu o duruma nasıl yaklaştırır? Çok derin bir iş için çağrı yığını
sınırını zorlamayan döngü ya da açık veri yığını tercih edilebilir.

<!-- figure:javascript-call-stack-closure -->

## 10.1 Bildirim zamanı, hoisting ve geçici ölü bölge

Yürütme bir kapsama girdiğinde bildirimlere ilişkin bağlamalar hazırlanır.
Bir işlev bildiriminin işlev değeri genellikle gövde yürütülmeden önce
hazırdır. `var` bağlaması atamadan önce `undefined` verebilir.
`let`, `const` ve `class` bağlamaları başlatılana kadar okunamaz.
Kapsamın başından başlatmaya kadar olan aralığa geçici ölü bölge
(temporal dead zone) denir. Tablo 4.11, aynı “erken okuma” sorusuna
bildirimlerin verdiği farklı yanıtları gösterir.

**Tablo 4.11 - Bildirimden önce okumaya ilişkin kurallar**

| Bildirim | Erken okuma | Güvenli çalışma kuralı |
|---|---|---|
| İşlev bildirimi | İşlev değeri hazır olabilir | İşlevi erişilebilir kapsamda bildirin |
| `var` | `undefined` olabilir | Atamayı ve ilk okumayı ayrı izleyin |
| `let`, `const`, `class` | `ReferenceError` | Başlatmayı kullanımdan önce görünür kılın |

Bir iç blokta `const remaining` tanımlarsanız blok başlamışken bu ad
dıştaki `remaining` değerine geri dönmez. İç bağlama bulunur ve
başlatılmamışsa hata oluşur.

## 10.2 Kapanışlar sözcüksel erişimi korur

Bir işlev tanımlandığı kapsamdaki adlara bağlı kalabilir. Bu işlev,
onu oluşturan çağrı döndükten sonra bile o bağlamaları okuyup
değiştirebilir. Buna kapanış (closure) denir.

```js
function makeCounter() {
  let count = 0;
  return () => ++count;
}
const a = makeCounter();
const b = makeCounter();
console.log(a(), a(), b()); // 1 2 1
```

Her `makeCounter()` çağrısı ayrı bir `count` bağlaması oluşturur.
Dönüşte alınan işlev o çağrının bağlamasına bağlıdır. Bir sayaç nesnesini
bir değişkenden diğerine atarsanız aynı işlevi paylaşırsınız. Sayaç
üreticisini yeniden çağırırsanız ayrı durum elde edersiniz.

### Bir geri çağırımın döngüden sonra hangi adları okuduğunu izleyin

Campus Hub üç etkinliğin her biri için bir düğme
oluştursun. Robotik Gecesi 0, Web Atölyesi 1, Kampüs
Orkestrası 2 dizininde yer alıyor. **Geri çağırım**,
programın başka bir parçasının çağırması için saklanan
işlevdir. Burada kurulum kodu üç işlev oluşturur.
Bir tıklama, kurulum bittikten çok sonra bu işlevlerden
birini çağırabilir.

İlk sürüm, eski JavaScript kodunda görülebilen bir
hatayı göstermek için `var` kullanır. Her ok ifadesi
ayrı bir işlev oluşturur. Üçü de işlev kapsamındaki
aynı `index` bağlamasını okur. Döngü, koşul
`index === 3` anında yanlış olana kadar bu bağı
artırır. Döngüden sonra üç işlevden herhangi biri
çağrıldığında 3 okunur. Dizinin son dizini 2 olduğu
için `events[3]` ifadesi `undefined` değerini verir.

```js
function handlersWithVar(events) {
  const handlers = [];
  for (var index = 0; index < events.length; index += 1) {
    handlers.push(() => ({ key: index, event: events[index] }));
  }
  return handlers;
}
```

`handlers.push()` işlevi diziye yerleştirir.
İşlevin içindeki arama, geri çağırım daha sonra
çalıştırıldığında yapılır. Geri çağırım bağlaması
atölyesindeki Şekil 4.46, üç işlevin aynı `var`
bağlamasına eriştiğini gösterir.

Sayaçlı bir `for` döngüsünün başlığında `let`
ile bildirilen ad için her yinelemede ayrı
bir bağlama oluşur. Böylece geri çağırımlar
sonradan çalışırken 0, 1 ve 2 değerlerini
okuyabilir. `let index` döngünün dışında
bildirilip döngü başlığında bu ada atama
yapılsaydı işlevler yine tek bağlamayı paylaşırdı.
Bildirimin bulunduğu yer davranışı belirler.

```js
function handlersWithLet(events) {
  const handlers = [];
  for (let index = 0; index < events.length; index += 1) {
    handlers.push(() => ({ key: index, event: events[index] }));
  }
  return handlers;
}
```

### Liste değişebiliyorsa etkinliğin kimliğini saklayın

`let` sürümü dizideki konumu doğru hatırlar. Kaynak
diziyi yerinde ters çevirip 0 dizinini tekrar
okuyun. Artık o konumda Kampüs Orkestrası vardır.
Robotik Gecesi düğmesini temsil eden geri çağırım,
liste yeniden sıralandığında Robotik Gecesi'ni bulmalıdır.
Kurulum sırasında etkinliğin kimliğini saklayın.
Geri çağırım çalıştığında o kimlikle arama yapın.

```js
function handlersWithId(events) {
  return events.map(({ id }) => () => ({
    key: id,
    event: events.find(event => event.id === id),
  }));
}
```

`map()` her kayıt için dıştaki ok işlevini çağırır.
İşlev, kaydın `id` özelliğini ayrıştırarak yeni bir
parametre bağlamasına alır ve içteki ok işlevini
döndürür. İçteki işlev çağrıldığında dış çağrıdan
kalan kimliği okur. Bu nedenle liste yeniden
sıralandıktan sonra da ilk işlev `"robotics"` kimliğini
arar. Etkinlik silinmişse `find()` sonucu
`undefined` olur. Sayfa bu durumda başka bir kaydı
açmadan etkinliğin bulunmadığını gösterebilir.

Bu geri çağırımlar, kurulum sırasında verilen
aynı dizideki güncel kayıtları kullanır. Uygulama
başka bir yerde bu dizinin yerine yeni bir dizi
koyarsa eski parametreye bağlı geri çağırım eski
diziyi görmeye devam eder. Daha büyük bir
uygulamada geri çağırım çalıştığında kimliği
güncel modelde arayın. Bir nesne referansını
saklamak da nesnenin alanlarını sonraki değişikliklere
açık bırakır. Atölye ilkel değer olan kimliği
saklar ve aramayla bulduğu kaydı okur. 5. bölümde
böyle bir işlevi çağıran tarayıcı olay işleyicisini
inceleyeceksiniz.

## 10.3 Bir ağacı özyinelemeli çağrılarla veya açık yığınla gezin

Campus Hub, etkinliklerini fakültelere göre gruplandırabilir.
Mühendislik grubunda Robotik Gecesi ve Web Atölyesi bulunur.
Sanat grubunda Kampüs Orkestrası vardır. Bir grup, başka bir
grubu da içerebilir. Programın tamamında kaç boş yer olduğunu
öğrenmek için Mühendislik etkinliklerindeki yerleri toplayın.
Sanat için de aynı hesabı yapıp iki ara toplamı birleştirin.
Mühendislik gelecek hafta atölyeler için yeni bir alt grup açsa
da aynı hesaplama kuralı geçerli olur.

Bu yapıya **ağaç** denir. En üstteki Campus Hub kaydı ağacın
**köküdür**. Her kayıt bir **düğümdür**. Bir grup, bir dizi
aracılığıyla **çocuk düğümlerine** bağlanır. Etkinlik, boş yer
sayısını taşıyan bir **yaprak düğümdür** ve alt düğümü yoktur.
Program ağacı atölyesindeki Şekil 4.32, grupları, etkinlikleri
ve çağrılar tamamlandıkça dönen toplamları gösterir. Örnekte
ağaç sonludur. Her etkinlik bir kez yer alır. Boş yer sayıları
negatif olmayan güvenli tamsayılardır ve toplam tam olarak
temsil edilebilecek büyüklüktedir.

### Bir çağrıyı girdisinden dönüş değerine kadar izleyin

Aşağıdaki işlev bir düğüm alır. İkinci parametre isteğe bağlı bir
geri çağırım işlevidir. Atölye, ziyaret edilen her kimliği
kaydeden bir işlev gönderir. Bu parametre verilmezse
varsayılan ok işlevi herhangi bir işlem yapmaz. Aynı işlevi
her alt çağrıya ileterek ağacın tüm düzeylerindeki ziyaretleri
tek bir sırayla kaydedebiliriz. `visit(node.id)` çağrısının
dönüş değeri kullanılmaz. `countSeats()` işlevinin sonucu,
ziyaret edilen etkinliklerdeki boş yerlerin toplamıdır.

```js
function countSeats(node, visit = () => {}) {
  visit(node.id);
  if ("seats" in node) return node.seats;

  let total = 0;
  for (const child of node.children) {
    total += countSeats(child, visit);
  }
  return total;
}
```

Çağrı bir etkinlik aldığında boş yer sayısını hemen döndürür.
Bu dal **temel durumdur**. Üç boş yeri olan etkinlik de hiç boş
yeri olmayan etkinlik de bu dala girer. `"seats" in node` ifadesi
alanın varlığını sınar. `if (node.seats)` gibi bir sınama sıfırı
yanlış değer olarak yorumlar ve etkinliği hatalı biçimde grup
dalına yönlendirir. Boş grup da sıfır döndürür. Döngü hiç
çalışmadığı için yerel toplam başlangıç değerinde kalır.

**Özyinelemeli durumda** işlev, her çocuk için kendisini yeniden
çağırır. Campus Hub ile başlayın. Bu çağrı Mühendislik
düğümünde, Mühendislik çağrısı da Robotik Gecesi düğümünde
bekler. Robotik Gecesi çağrısı Mühendislik'e 3 döndürür.
Mühendislik bu sayıyı kendi toplamına ekler. Web Atölyesi
çağrısı 2 döndürür. Mühendislik 5 değerini döndürür ve
Campus Hub çağrısı bu değeri kendi toplamına ekler. Sanat
grubu orkestradan 0 alıp 0 döndürür. Kök, iki grubun
katkısını aldıktan sonra 5 döndürür.

Robotik Gecesi çağrısı sırasında üç `countSeats` çağrısı
etkindir. Her çağrının parametreleri kendisine aittir.
Grup çağrılarının yerel toplamları da ayrıdır. Robotik
Gecesi çağrısı döndüğünde kendi çerçevesi yığından çıkar.
Mühendislik bundan sonra Web Atölyesi'ni ziyaret eder.
Bir dalı izleyip sonra kardeş düğüme geçmeye **derinlik
öncelikli gezinme** denir. Geri çağırım düğümü çocuklarından
önce kaydettiği için ziyaret sırası **ön sıra** düzenindedir.
Ara toplamlar ise çağrılardan dönülürken hesaplanır.

### Bekleyen düğümleri bir dizide tutun

Sonlu bir ağaçta her alt çağrı bizi bir yaprağa veya boş
gruba yaklaştırır. Bir bağlantı üst düğümlerden birine
geri dönerse çağrılar sürebilir. Geçerli bir ağaç da çağrı
yığınını dolduracak kadar derin olabilir. En yüksek çağrı
derinliği çalışma ortamına ve bağlama bağlıdır. Girdinin
derinliğini kontrol edemediğinizde bekleyen düğümleri
normal bir dizide tutan açık bir yığın kullanabilirsiniz.

```js
function countSeatsWithStack(root, visit = () => {}) {
  const pending = [root];
  let total = 0;
  while (pending.length > 0) {
    const node = pending.pop();
    visit(node.id);
    if ("seats" in node) {
      total += node.seats;
    } else {
      for (let index = node.children.length - 1; index >= 0; index -= 1) {
        pending.push(node.children[index]);
      }
    }
  }
  return total;
}
```

`pop()` dizinin son öğesini çıkarır. Kökte önce Sanat'ı,
sonra Mühendislik'i ekleyin. Böylece çıkarılan ilk öğe
Mühendislik olur. Mühendislik işlenirken önce Web Atölyesi,
sonra Robotik Gecesi eklenir. Bu anda `pending` dizisinde
sırayla Sanat, Web Atölyesi ve Robotik Gecesi bulunur.
Sonraki `pop()` çağrısı Robotik Gecesi'ni çıkarır.
Çocukları sağdan sola eklemek, özyinelemeli çağrının
soldan sağa ziyaret sırasını korur.

Ağaçta `n` düğüm varsa iki algoritma da her düğümü bir
kez ziyaret eder. Her ziyarette yapılan iş sabitse
çalışma süresi `O(n)` olur. Özyinelemeli işlevde kökten
yaprağa uzanan bir yol üzerindeki her düğüm için en fazla
bir çağrı çerçevesi etkindir. Ağacın düğüm sayısıyla
ölçülen yüksekliği `h` ise yığın alanı `O(h)` olur.
Geniş bir ağaçta açık yığında `O(n)` bekleyen düğüm
bulunabilir. Bu hesaplar girdi ağacını ve isteğe bağlı
ziyaret kaydını kapsamaz. Her ziyareti kaydetmek iki
yöntemde de `O(n)` ek alan gerektirir.

Atölye kendi modülünde oluşturduğu ağaçlarla çalışır.
Uygulama dışından gelen veriyi doğrulamak gerekir.
Paylaşılan düğümler veya çevrimler içeren bir graf için
hangi düğümlerin bir kez sayılacağına karar verin. Örneğin
iki grup aynı etkinlik kaydına bağlanırsa etkinliğin yerleri
her grup için mi, tüm kampüs için bir kez mi sayılmalı?
Her etkinliği bir kez saymak istiyorsanız ziyaret edilen
düğümleri bir kümede tutabilirsiniz. Çağrıları diziyle
değiştirmek tek başına sayma kuralını ve çevrim davranışını
değiştirmez.

---

# 11. İşlevler çağrılabilen değerlerdir

İşlev bir değişkene atanabilir, başka işleve argüman olarak verilebilir
ve bir çağrıdan döndürülebilir. `events.filter(isOpen)` çağrısında
`isOpen` koşulu tarif eden bir değer olarak verilir. `filter` onu
uygun zamanda çağırır. Bir işlevden yeni işlev döndürmek, belirli bir
eşik gibi yapılandırmayı saklamayı sağlar. Örneğin `atLeast(2)`
sonucu, eşiği kapatan bir koşul işlevi olabilir.

## 11.1 Yöntem çağrıları ve this

`obj.method()` çağrısında normal işlevin `this` değeri genellikle
çağrının alıcısı olan `obj` nesnesidir. `const work = obj.method`
ile işlevi ayırıp `work()` biçiminde çağırırsanız aynı alıcı
sağlanmaz. Katı kipte doğrudan çağrıda `this` değeri
`undefined` olur. `obj.method.bind(obj)` ile alıcıya bağlı bir
işlev oluşturabilirsiniz. Bir başka yol `() => obj.method()`
gibi yöntemi daha sonra alıcısıyla çağıran bir sarmalayıcıdır.

# 12. Nesneler prototip zinciri üzerinden özellik bulur

Nesne üzerinde doğrudan bir özellik aranır. Bulunamazsa prototipe geçilir.
Arama eşleşmede veya `null` prototipte biter. Şekil 4.15,
bir yöntem çağrısında davranışın nasıl paylaşılabildiğini gösterir.
`Object.getPrototypeOf()` zincirin bir adımını gözlemlemek için kullanılır.
Bir örneğe aynı adlı kendi özelliğini eklemek, prototipte bulunan
özelliği o örnek için gölgeler. Bir sınıfta örnek yöntemler çoğunlukla
prototip üzerinde paylaşılır. Örneğe özel veri, örneğin kendisinde
tutulur.

<!-- figure:javascript-prototype-chain -->

## 12.1 Sınıflar prototip modeli üzerinde düzen sağlar

`class`, örneğin oluşturulmasını ve paylaşılan davranışı birlikte
tanımlamaya yarar. `constructor` başlatmayı yapar. Normal örnek yöntemi
örnek üzerinden, `static` yöntem sınıf üzerinden çağrılır. `#`
ile bildirilen özel alan yalnızca sınıfın tanımladığı uygun bağlamda
erişilebilir. Bir alt sınıfın kurucusu `this` değerini kullanmadan önce
`super(...)` aracılığıyla üst sınıfı başlatır. Yalnızca veri taşıyan
basit etkinlikler için nesne ve işlev yeterli olabilir. Davranış ve
değişmezler ortak bir sınır gerektiriyorsa sınıfı değerlendirin.

## 12.2 Rezervasyonlar değişirken örneğin geçerliliğini koruyun

Dört kişilik bir etkinlikte bir kayıt olsun. İki kişilik
istek kabul edilince kayıt sayısı üçe çıkar. İkinci bir iki
kişilik istek geldiğinde kayıt sayısı üçte kalmalıdır.
Bu sınıfın bir **değişmezi** vardır. Örnek oluşturulduğunda
ve her işlemden sonra bu kural geçerli olmalıdır. Kayıt
sayısı sıfır ile kapasite arasında, uçlar dahil, bir
tamsayıdır. Kapasite pozitif ve güvenli bir tamsayıdır.

Kayıt defteri iki sayıyı özel alanlarda saklar. Sınıfı
yukarıdan aşağı okuyun. Yapıcı önce değişmezi kurar.
Okuyucu özellik kaç yer kaldığını bildirir. Rezervasyon
yöntemi isteği denetler ve ancak denetimler geçerse
sayıyı değiştirir. Son olarak `toRecord()` iki değeri
yeni bir düz nesneye kopyalar. `new RegistrationLedger(4, 5)`
ifadesini de düşünün. Yapıcı beş kaydın dört kişilik
kapasiteyi aştığını saptar ve örnek oluşturma işlemi hatayla durur.

```js
class RegistrationLedger {
  #capacity;
  #registered;

  constructor(capacity, registered = 0) {
    if (!Number.isSafeInteger(capacity) || capacity < 1) {
      throw new RangeError("Capacity must be a positive safe integer.");
    }
    if (!Number.isSafeInteger(registered) || registered < 0 || registered > capacity) {
      throw new RangeError("Registered must be a safe integer within capacity.");
    }
    this.#capacity = capacity;
    this.#registered = registered;
  }

  get remaining() {
    return this.#capacity - this.#registered;
  }

  reserve(count) {
    if (!Number.isSafeInteger(count) || count < 1) {
      throw new RangeError("Reservation count must be a positive safe integer.");
    }
    if (count > this.remaining) return false;
    this.#registered += count;
    return true;
  }

  toRecord() {
    return { capacity: this.#capacity, registered: this.#registered };
  }
}
```

`new RegistrationLedger(4, 1)` ifadesi yapıcıyı çağırır
ve yeni örnekte iki özel alanı başlatır. Burada dört
kapasiteyi, bir başlangıçtaki kayıt sayısını gösterir.
İkinci argüman verilmezse başlangıç sayısı sıfırdır.
Her `new` çağrısı bağımsız alan değerleri oluşturur.
Açık yöntemler ve okuyucu, örneklerin paylaştığı sınıf
prototipinde tanımlıdır. Kayıt defteri atölyesindeki
Şekil 4.36, bir isteğin özel alanlara nasıl ulaştığını
ve sonucun nasıl okunduğunu gösterir.

### Okuyucuyu özellik gibi okuyun, yöntemi çağırın

Okuyucuyu kullanmak için `ledger.remaining` yazın.
Özellik okununca okuyucunun gövdesi çalışır ve güncel
farkı verir. `ledger.remaining()` yazmak önce bir
sayı okur, sonra bu sayıyı işlev gibi çağırmaya çalışır
ve `TypeError` oluşur. Okuyucunun yazıcı karşılığı
yoktur. Bu nedenle katı kipte çalışan modülde
`ledger.remaining = 10` ataması da `TypeError` üretir.
Program boş yer sayısını ayrıca saklayıp güncel tutmak
zorunda kalmaz.

Değişiklik istemek için `ledger.reserve(2)` çağrısını
yapın. Sıfır, kesirli bir sayı veya `"2"` dizgesi yöntem
sözleşmesine uymaz ve `RangeError` oluşur. Geçerli bir
miktar da boş yer sayısını aşabilir. Bu durumda yöntem
`false` döndürür ve örneğin durumu korunur. İstenen
miktar boş yer sayısına eşitse istek kabul edilir.
Kayıt sayısı kapasiteye ulaşır ve okuyucu sıfır döndürür.
Formdan gelen sayısal metni yöntemi çağırmadan önce
doğrulayın ve sayıya dönüştürün.

`ledger.reserve(2)` çağrısı `ledger` nesnesini `this`
olarak verir. `const reserve = ledger.reserve` yazıp
sonra `reserve(2)` çağrısı yaparsanız işlev çağrı
alıcısını kaybeder. Sınıf yöntemi katı kipte çalışır.
`this` değeri `undefined` olduğundan `this.remaining`
okunurken hata oluşur. Düğme işleyicisine işlem vermek
için `() => ledger.reserve(2)` kullanabilir veya alıcıyı
`ledger.reserve.bind(ledger)` ile bağlayabilirsiniz.

### Aktaracağınız veriyi açıkça belirleyin

Baştaki `#`, özel alan sözdiziminin bir parçasıdır.
Sınıfın dışından `ledger.#registered` erişimi yazılırsa
kod ayrıştırılamaz. Alt çizgiyle başlayan bir ad ise
sıradan bir özellik olur. Özel alanlar `Object.keys()`
sonucunda, nesne yayılımında veya standart JavaScript
Nesne Gösterimi (JSON) serileştirmesinde görünmez.
Bu örnekte `Object.keys(ledger)` sonucu `[]` olur.
Örnek iki özel değeri de saklamaya devam eder.
`Object.freeze(ledger)` sıradan özellikleri etkiler.
Sınıfın kendi yönteminin özel alanları değiştirmesini
engellemez.

Arayüzün sayılara ihtiyacı varsa `ledger.toRecord()`
çağrısını yapın. Yöntem, iki sayıyı içeren yeni bir
nesne oluşturur. Rezervasyondan önce alınan kayıt,
sayılar kopyalandığı için önceki değerleri korur.
Bu kaydı serileştirerek hangi verileri aktardığınızı
belirleyebilirsiniz. Doğrulanmış kayıttan yeni bir
örnek oluşturmak için alanları
`new RegistrationLedger(record.capacity, record.registered)`
çağrısına verin. Yapıcı ilk örnekteki değişmezi yine
uygular. Düz nesneye sınıf prototipi atamak tek başına
özel alanları kurmaz.

Durum taşıyan bir modelin güncellemelerini tek yerde
denetlemek için sınıf kullanabilirsiniz. Her işlem
çağıran kodun saklayacağı yeni veri üretiyorsa düz kayıt
ve saf işlevler de uygun bir seçimdir. Denetleyici,
bileşim yoluyla bir kayıt defteri tutup onun açık
yöntemlerini çağırabilir. Bu laboratuvarda tarayıcı
bellekte tek defter tutar. Birden çok istemcinin
katıldığı gerçek bir sistemde sunucu kapasiteyi
denetlemeli ve her rezervasyonu tek işlemde kaydetmelidir.

---

# 13. Koleksiyonu yanıtlayacağı soruya göre seçin

Bir sırayı dolaşmak için `Array`, alanları adlarıyla okumak için
nesne, kimlikten kayda ulaşmak için `Map`, bir kimliğin üyeliğini
sorgulamak için `Set` kullanabilirsiniz. Tablo 4.12'de her yapının
asıl sorusunu okuyun. `Map` anahtarlara ekleme sırasıyla ulaşmanızı
sağlar. Aynı anahtarla `set` çağrısı önceki değeri değiştirir.
Yinelenen kimliğin veri hatası sayıldığı yerde önce `has` denetimi yapın.

**Tablo 4.12 - Koleksiyon seçimi**

| Yapı | Soru | Örnek |
|---|---|---|
| Array | Hangi öğeler ve hangi sırada? | Görünür etkinlikler |
| Object | Bu kaydın hangi alanları var? | Başlık, kapasite, kayıt |
| Map | Kimlik hangi kayıtla eşleşiyor? | Etkinlik dizini |
| Set | Bu kimlik koleksiyonda var mı? | Kayıtlı etkinlikler |

Bir dizide `find`, ilk eşleşmeye kadar kayıtları sırayla okur.
Çok sayıda kimlik sorgusu bekleniyorsa dizini bir kez kurup yeniden
kullanmayı değerlendirin. Dizin ek bellek kullanır. Kaynak liste
değiştiğinde dizinin hangi adımda güncelleneceğini belirleyin. Şekil
4.20, kaynak kayıtlarla dizinin farklı sorulara yanıt verdiğini gösterir.

## 13.1 Yinelenebilir değerler ve yineleyiciler

Yinelenebilir (iterable), `Symbol.iterator` özelliğiyle yineleyici
sağlayabilen değerdir. Yineleyici `next()` çağrısında `{ value,
done }` biçiminde bir kayıt döndürür. `for...of` bu protokolü
kullanır. Dizi, dizge, Map ve Set yinelenebilir. Map üzerinde
varsayılan dolaşım `[key, value]` çiftleri verir. Bir üreteç işlevi
`function*` ve `yield` ile değerleri gerektiğinde üretir.
Tükenmiş bir yineleyiciye yeniden başlamak için, kaynak izin veriyorsa
yeni yineleyici alın.

### Üretecin duraklamasını ve erken çıkışı izleyin

Üreteç işlevini çağırmak bir yineleyici oluşturur. Gövde,
`next()` ile ilk öğe istendiğinde çalışmaya başlar. `yield`
çağırana bir değer verir ve yürütmeyi duraklatır. Sonraki istek
kaldığı yerden devam eder. Sonucun iki alanını da gözlemleyin.
Üretilen değer `undefined` olduğu hâlde `done: false`
gelebilir. Üreteç tamamlandığında `done: true` bitişi bildirir.

Atölyede ilk etkinlik doludur. İkinci etkinlikte iki, üçüncüde dört
boş yer vardır. İlk uygun kimliği alınca duran `for...of` döngüsü
yalnızca ilk iki kaydı denetler. `break` çalıştığında döngü
üretecin `return()` yöntemiyle kapanmasını sağlar. Üretecin
`finally` bloğu çalışır ve `closed` yazılır. Tam taramada da üç
kayıt okunduktan sonra aynı temizleme yapılır. Bu düzen, işin
ihtiyaç duyuldukça yapılmasını veya tüketici işi bitirince üretecinin
kullandığı kaynağın serbest bırakılmasını sağlar. 6. oturumda bu modeli
beklemeli işlemler için genişleteceksiniz.

## 13.2 İki listeyi küme işlemleriyle karşılaştırın

Campus Hub'daki bir atölyeye katılmak için başlangıç
eğitimini tamamlamak gerekiyor. Kayıt dosyasındaki
kimlikler sırasıyla `S-03`, `S-01`, `S-02`, `S-01`
ve `S-05`. Eğitim dosyasında ise `S-01`, `S-03` ve
`S-04` var. Beş kayıt satırı dört ayrı kişiye karşılık
geliyor. Atölye için hem kayıt olan hem eğitimini
tamamlayan kişileri bulmamız gerekiyor. Ayrıca eğitimini
bekleyen kayıtlı kişileri ve atölyeye kaydı bulunmayan
eğitim kayıtlarını ayrı listelerde görmek istiyoruz.

Benzersiz katılımcı kimliklerini toplamak için
`new Set(registrationRows)` yazın. `S-01` ikinci kez
geldiğinde kümede zaten vardır. Aynı kimliğin ikinci
satırı yeni üye eklemez. Küme ilk eklenme sırasını
korur. `registered.size` benzersiz kayıt sayısını
verir. `registered.has("S-01")` üyeliği sınar.
Yinelenen satırlar denetim için gerekli olabilecekse
özgün diziyi de saklayın. Atölye kayıt satırlarını ve
bunlardan oluşan kümeyi birlikte gösterir.

Kümeler değerleri `SameValueZero` kuralıyla karşılaştırır.
Katılımcı kimliklerinde aynı dizge eşleşir. `1` sayısı
ile `"1"` dizgesi farklı değerlerdir. Kümede bir
`NaN` değeri başka bir `NaN` değeriyle eşleşir.
Pozitif ve negatif sıfır tek değer sayılır. Nesneler
kimliğe göre karşılaştırılır. Aynı `id` özelliğine sahip
ayrı ayrı oluşturulmuş iki nesne iki ayrı üyedir.
Her katılımcı tek üye olacaksa doğrulanmış kimlik
dizgesini küme üyesi olarak kullanın.

### Kesişimi ve iki yönlü farkı okuyun

```js
function reconcileRoster(registered, completed) {
  const eligible = registered.intersection(completed);
  return {
    eligible,
    pending: registered.difference(completed),
    unregistered: completed.difference(registered),
    eligibleInRegistrationOrder: [...registered].filter(id => eligible.has(id)),
  };
}
```

**Kesişim**, iki kümede de bulunan üyelerden oluşur.
Bu örnekte `S-01` ve `S-03` bulunur. İlk **fark**,
kayıtlılar kümesinden eğitimi tamamlayanları çıkarır
ve `S-02` ile `S-05` kalır. Bu katılımcıların eğitimini
tamamlaması gerekir. İkinci fark işlemi ters yönde
yapılır. Eğitimi tamamlayanlardan kaydı olanları
çıkarınca `S-04` kalır. Bu kişinin eğitim kaydı
vardır, atölye kaydı yoktur. Eğitim listesi atölyesindeki
Şekil 4.40, her kimliğin bu üç bölgeden hangisinde
olduğunu gösterir. Fark işleminde noktanın solundaki
küme, hangi listeden başlayacağınızı belirler.

Bir rapor iki listeden herhangi birinde yer alan
herkesi istiyorsa `registered.union(completed)`
ile **birleşimi** alın. Örnekte beş kimlik vardır.
`registered.symmetricDifference(completed)` ise
yalnızca bir listede bulunanları verir. Bu
**simetrik fark**, eğitimini bekleyen iki kişiyi
ve kaydı olmayan bir kişiyi içerir. Her işlem yeni
bir küme döndürür. Girdi kümeleri üyelerini korur.

Bazı yöntemler Boole değeri döndürür.
`registered.isSubsetOf(completed)`, bütün kayıtlıların
eğitimi tamamlayıp tamamlamadığını sorar. `S-02` ve
`S-05` eğitimini beklediği için sonuç `false` olur.
`completed.isSupersetOf(registered)`, alıcı ve argümanın
yerini değiştirerek aynı soruyu sorar.
`registered.isDisjointFrom(completed)`, kesişimin boş
olup olmadığını sorar. İki katılımcı her iki kümede de
bulunduğu için sonuç `false` olur. Küme işlemleri,
kursun sabitlediği çalışma ortamında ve destekleyen
tarayıcılarda kullanılabilir.

### Ekranda gösterilecek sırayı ayrıca seçin

`intersection()`, üye sayısı daha az olan kümenin
sırasını izler. Kümelerin üye sayısı eşitse noktanın
solundaki kümenin sırasını izler. Eğitim kümesi
`S-01` ile başlar ve kayıt kümesinden küçüktür.
Bu nedenle kesişimde önce `S-01`, sonra `S-03`
gelir. Katılım ekranı kayıt sırasını izlemeliyse
kayıtları baştan sona okuyun ve kesişimde bulunan
kimlikleri alın. İşlev bu amaçla `registered`
kümesini diziye açıp `eligible.has(id)` ile filtreler.
Dizide aynı iki katılımcı vardır. Bu kez önce `S-03`,
sonra `S-01` gelir. Girdi kümelerinin büyüklüğü
sonradan değişse bile arayüzün sıralama kuralı bellidir.

Arayüzün kimlikten tam katılımcı kaydına ulaşması gerekiyorsa
`Map` kullanın. `Set` bir kişinin kümede bulunup bulunmadığını
söyler. `Map` kimliği katılımcının adı veya başka özellikleriyle
eşleyebilir. Atölye örnek kimlikler kullanır ve bu iki
sorumluluğu ayrı tutar.

## 13.3 Kayıtları bir araya getiren anahtarı belirleyin

Campus Hub'da salon çizelgesine eklenecek üç etkinlik var. Robotik
Gecesi ile Web Atölyesi `ENG-101` salonunda, Optik Gösterimi ise
`SCI-101` salonunda yapılacak. İki salonun da kapısında Lab 1 yazıyor.
Çizelge üç etkinliği tek bir Lab 1 başlığında toplarsa katılımcılar
yanlış binaya gidebilir. İlk olarak hangi bilginin iki etkinliği
aynı salonda göstermek için yeterli olduğuna karar verin.

**Gruplama**, koleksiyondaki kayıtları birer anahtar altında toplar.
Bu örnekte her grup bir salonun etkinliklerini içerir. Filtreleme,
hangi kayıtların listede kalacağını belirler. Gruplama bütün
kayıtları ilgili gruplara dağıtır. Sayma işlemi bundan sonra
yapılabilir. Üç etkinlikten, birinde 2 ve diğerinde 1 etkinlik
bulunan iki salon grubu oluşabilir. Çizelge toplam kapasiteyi
gösterecekse her gruptaki kayıtların kapasite alanlarını toplamalıdır.

`Object.groupBy(items, selectKey)` ve `Map.groupBy(items, selectKey)`,
anahtarı belirleyen işlevi her öğe için çağırır. İşlev, o öğeyi ve
sıfırdan başlayan konumunu alır. Döndürdüğü anahtar için yöntem
var olan grubu bulur veya boş bir grup açar. Öğeyi grubun sonuna ekler.
Her grup, öğelerin karşılaşılma sırasını koruyan yeni bir dizidir.
Bu dizilerdeki nesneler özgün kayıtlara başvurur. Girdi olarak diziler
ve üreteçler gibi yinelenebilir değerler kullanılabilir. Aynı girdiden
üç görünüm çıkarırken önce bir dizi oluştururuz. Böylece üreteçten
gelen değerleri bir kez okur, üç görünümde de aynı kayıtları kullanırız.

```js
export function groupRoomEvents(events) {
  const schedule = [...events];
  return {
    byName: Object.groupBy(schedule, event => event.room.name),
    byReference: Map.groupBy(schedule, event => event.room),
    byCode: Object.groupBy(schedule, event => event.room.code),
  };
}
```

Çıktıya bakmadan önce Şekil 4.50'deki üç anahtar seçimini inceleyin.

**Salon adı.** İşlev her etkinlik için `"Lab 1"` döndürür. Sonuçta tek bir
grup oluşur. İşlev ad kuralını doğru uygular. Sorun, adın iki
salonu ayırt etmeye yetmemesidir.

**Salon nesnesi.** İşlev, salon nesnesinin kendisini döndürür.
`Map.groupBy()`, `Map` ile aynı anahtar kurallarını kullanır.
İki etkinlik aynı salon nesnesini gösteriyorsa aynı gruba girer.
Atölyede Web Atölyesi'nin salon nesnesi kopyalandığında üçüncü bir
nesne oluşur. İki salon nesnesinin kodu ve adı aynı kalsa bile
`Map` artık üç grup içerir. Mühendislik binasının özgün
grubunu okumak için `byReference.get(engineering)` çağrısına
ilk salon nesnesini verin.

**Salon kodu.** İşlev `"ENG-101"` ya da `"SCI-101"` döndürür.
Uygulama her koda tek bir salon atıyorsa kod, kopyalanan veya
yeniden yüklenen kayıtlarda salonu tanımaya yarar. İlk grubu
`byCode["ENG-101"]` ile okuyun. Bilinmeyen koddan `undefined`
döner. Bir görünüm yalnızca liste istiyorsa ve bulunmayan bir
grubu boş listeyle göstermek uygunsa `byCode[code] ?? []` kullanın.

`Object.groupBy()`, prototipi `null` olan bir nesne döndürür.
Grupları nesnenin kendi özellikleri saklar. Kalıtımla gelen
`hasOwnProperty` yöntemi bulunmaz. Bir anahtarın varlığını
`Object.hasOwn(byCode, code)` ile denetleyin. Yöntem, simge dışındaki
anahtarları metne dönüştürür. Bu yüzden `1` sayısı ile `"1"`
metni aynı gruba düşer. `Map` bunları ayrı anahtarlar olarak
tutar. `Map` anahtarları ilk eklenme sırasına göre dolaşır.
Nesnede ise dizi dizini biçimindeki anahtarlar diğer metin
anahtarlarından önce, sayısal sırayla gelir. `Object.entries()`
simge anahtarlarını listelemez. Anahtar türünü veya ekleme sırasını
korumak gerekiyorsa `Map` kullanın. Sonuç türlerinin ayrıntıları
için [MDN Object.groupBy()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/groupBy)
ve [MDN Map.groupBy()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map/groupBy)
sayfalarına bakabilirsiniz.

Gruplar, oluşturuldukları andaki sınıflamayı yansıtır. Bir etkinlik
başka salona taşındığında eski grup üyeliği kendiliğinden değişmez.
Etkinlik nesnesinin alanı yerinde güncellenmişse eski grup hâlâ
aynı nesneyi gösterir. Bu nesneyi okuduğunuzda yeni salonu
görürsünüz. Gruplama anahtarı değişince görünümü yeniden oluşturun.
Boş yer önbelleği atölyesinde de aynı soruyla karşılaşmıştık.
Türetilen sonucun geçerli kalması için hangi girdi alanlarının
değişmemesi gerekir?

Gruplama yöntemleri statiktir. Yöntemleri `Object` ve `Map`
üzerinden çağırın. Daha eski bir tarayıcıyı desteklemeniz
gerekiyorsa yöntemi kullanmadan önce bulunup bulunmadığını sınayın.
Bir `for...of` döngüsü ve `Map` ile aynı gruplama işlemini
eski çalışma ortamlarında da yapabilirsiniz. Her etkinliğin kodunu
okuyun, kod için grup yoksa boş bir dizi oluşturun ve etkinliği
diziye ekleyin. Sonuç bir `Map` olduğu için grupları `get()`
ile okuyun. Sınıflama ve sayma üzerine daha kapsamlı bir alıştırma
için [Eloquent JavaScript'in üst düzey işlevler bölümüne](https://eloquentjavascript.net/05_higher_order.html)
bakabilirsiniz.

## 13.4 Salon dizini kurup her etkinliği bir salonla eşleyin

Etkinlik listesinde artık her kaydın `"ENG-101"` gibi bir salon kodu
var. Ekranda gösterilecek salon adı ayrı bir listede duruyor. Campus
Hub, Mühendislik Laboratuvarı'nın adını değiştirmek için salon
listesindeki tek bir kaydı güncelleyebilir. O kodu kullanan tüm
etkinlikler yeni adı gösterebilir. Çizelgeyi oluştururken etkinliğin
`roomCode` alanını salon kaydının `code` alanıyla eşleyin. İki
koleksiyondaki bilgiyi bir eşleme kuralına göre bir araya getiren bu
işleme **birleştirme** (*join*) denir.

Önce `find()` kullanın. Her etkinlik için salon listesinin başından
başlayıp kod eşleşene kadar ilerleyin. Eşleşme bulunamazsa
`undefined` döner. Atölye, işlemi elle de izleyebilmeniz için
karşılaştırma işlevinin kaç kez çağrıldığını sayar.

```js
export function scanRooms(events, rooms) {
  let comparisons = 0;
  const rows = events.map(event => {
    const room = rooms.find(candidate => {
      comparisons += 1;
      return candidate.code === event.roomCode;
    });
    return { ...event, room: room ?? null };
  });
  return { rows, comparisons };
}
```

İkinci yaklaşımda önce bir **arama dizini** oluşturun. Bu dizin,
her salon kodunu bir salon kaydına bağlayan `Map` koleksiyonudur.
Ardından etkinlikleri sırayla gezip her kodu dizinde arayın.
Şekil 4.52, dört etkinlik ve iki salon için bu iki yaklaşımı gösterir.

```js
export function indexRooms(rooms) {
  const byCode = new Map();
  for (const room of rooms) {
    if (byCode.has(room.code)) {
      throw new RangeError(`Duplicate room code: ${room.code}`);
    }
    byCode.set(room.code, room);
  }
  return byCode;
}

export function attachRooms(events, byCode) {
  return events.map(event => ({
    ...event,
    room: byCode.get(event.roomCode) ?? null,
  }));
}
```

Salon listesinde her kod için tek kayıt olmalıdır. Robotik Gecesi
ile Web Atölyesi aynı salonu kullanabilir. Aynı kodu taşıyan iki
salon kaydı ise eşlemeyi belirsiz kılar. Doğrudan `set()`
çağrılırsa önceki kaydın yerini sonraki alır. Önce `has()` ile
bakmak, işlevin bitmiş dizini döndürmeden yinelenen kodu reddetmesini
sağlar. Bir anahtar gerçekten birden çok salon kaydına karşılık
geliyorsa Bölüm 13.3'teki gibi kayıtları gruplayın. Hem tarama
hem `Map`, `"101"` metnini `101` sayısından ayırır. Eşlemeden
önce veri sınırında kod biçimini belirleyip doğrulayın.

Tasarım Atölyesi'nin `ART-201` kodu başlangıçta listede yoktur.
Kod etkinliği tutar ve `room` alanına `null` yazar. Sayfa,
etkinliğin başlığını gösterip eksik salon bilgisini bildirebilir.
Bu sonuç, ilişkisel veritabanlarındaki **sol birleştirmeye** (*left
join*) benzer. Burada sol taraf etkinlik listesidir. Yalnızca salonu
kesinleşmiş etkinliklerin yer aldığı bir rapor için `room` alanı
`null` olan satırları çıkarabilirsiniz. Her kodun tek salonu
gösterdiği bu örnekte kalan kayıtlar **iç birleştirmenin** (*inner
join*) sonucudur. [UC Berkeley CS 186 birleştirme notları](https://cs186berkeley.net/notes/note2/)
bu iki sonucu Yapılandırılmış Sorgu Dili (SQL) ile açıklar.

Etkinlik sayısı `E`, salon sayısı `R` olsun. Tekrarlanan
taramalarda en çok `E × R` kod karşılaştırması yapılır.
Dizinli yaklaşım, `R` salonun üzerinden bir kez geçer, ardından
`E` etkinliği bir kez dolaşır. Çıktıya ek olarak `R` dizin
girdisi için bellek kullanır. `Map` işlemleri ortalamada sabit
süreliyse beklenen çalışma süresi `O(R + E)` olur.
JavaScript, `Map` erişiminin ortalamada eleman sayısından daha
yavaş büyümesini şart koşar. Sabit süre, bu hesabın çalışma ortamına
ilişkin varsayımıdır. Atölyedeki karşılaştırma ve arama sayıları
farklı işlemleri ölçer. Bu sayılar algoritmayı izlemeye yarar.
Geçen süre ise çalışma ortamına ve iş yüküne bağlıdır. Kısa bir
salon listesinde tek arama için `find()` yeterli olabilir.
Kullanılan işlemler için [MDN Array.find()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/find)
ve [MDN Map](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map)
sayfalarına bakabilirsiniz.

Birleştirme, her etkinlik için salon kaydına başvuran yeni bir
nesne üretir. Salon adı yerinde güncellenirse aynı başvuru yeni
ada ulaşır. Bir salon eklenir, silinir veya yeni bir nesneyle
değiştirilirse ya da kodu değişirse dizini ve çizelgeyi yeniden
oluşturun. Eski dizin kullanılırsa çizelge artık geçerli olmayan
bir salon kaydını göstermeye devam edebilir.

# 14. Yerleşik araçlar veri sınırlarını tanımlar

Yerleşik türler ve işlevler sayıyı, metni, zamanı, veri değişimini ve
desenleri işler. Tablo 4.13'te her aracın yanıtladığı sınır sorusunu
okuyun. Bir dönüşümün başarılı olması, girdinin iş kurallarını
sağladığını tek başına göstermez.

**Tablo 4.13 - Yerleşik araçların sınır soruları**

| Araç | Önceki soru |
|---|---|
| `Number`, `BigInt`, `Math` | Hassasiyet, aralık ve birim nedir? |
| `String`, `Intl` | Karakterler ve yerel gösterim nasıl yorumlanır? |
| `Date`, `Intl.DateTimeFormat` | Aynı an hangi saat diliminde gösterilir? |
| `JSON` | Metin doğru biçimde mi ve veri beklenen yapıda mı? |
| `RegExp` | Metin kuralın tamamına uyuyor mu? |

## 14.1 Sayıların kesinliği belirli sınırlar içindedir

`Number` değerleri ikili kayan nokta gösterimi kullanır. Bu yüzden
ondalık kesirlerin tümü tam temsil edilemez. `0.1 + 0.2`
çıktısı `0.30000000000000004` olur. Ölçüm değerlerini
karşılaştırırken uygulama ve ölçü birimine uygun tolerans seçin.
Kesin para hesabında en küçük para biriminde tamsayı ya da
uygun bir ondalık aritmetik çözümü değerlendirin.

En büyük güvenli pozitif tamsayı `Number.MAX_SAFE_INTEGER`
değeridir ve `9007199254740991` sonucunu verir. Dış metinden bu
sınırın üstünde gelen kimlikleri dizge olarak saklamak uygundur.
Aritmetik gerekiyorsa biçim denetiminden sonra baştan `BigInt`
ile okuyun. Kesinliğini önceden yitirmiş bir sayıyı daha sonra
`BigInt` türüne çevirmek özgün rakamları geri getirmez.

### Bilet ücretini ondalık metinden kesin toplama kadar izleyin

Campus Hub'daki bir atölyenin bilet ücreti 19,95 Türk lirası
olsun. Bir lira 100 kuruş olduğundan aynı ücret 1.995 kuruştur.
Üç bilet için 1.995 ile 3'ü çarpınca 5.985 kuruş elde edilir.
Makbuzda bu tutar 59,85 lira olarak görünür. Tutar işlem boyunca
üç biçim alır. Girdi metindir. Hesaplama, atölyenin kullandığı en
küçük birimde tamsayıyla yapılır. Makbuzda biçimlendirilmiş tutar
görünür. Bilet ücreti atölyesindeki Şekil 4.34 bu üç biçimi izler.

Önce başka bir hesaba bakın. JavaScript'te `0.1 + 0.2` işlemi
`0.30000000000000004` sonucunu verir. Onda birin onluk tabanda
yazımı kısadır. İkili tabanda ise kesir basamakları tekrar eder.
`Number` sınırlı sayıda anlamlı ikili basamak sakladığı için
yakın bir değeri temsil eder. Saklanan iki değeri toplayıp
sonucu temsil edilebilir bir değere yuvarladığınızda, doğrudan
`0.3` yazdığınızda saklanan değerden farklı bir sayı elde
edebilirsiniz.

Ölçümde kabul edilebilir farkı ölçüm biriminde belirleyin.
Örneğin bir odanın genişliğine ilişkin iki ölçüm arasında
bir milimetrelik fark kabul ediliyorsa metre cinsinden
tolerans bu sınırı yansıtmalıdır. `Number.EPSILON`, `1`
ile ondan büyük, temsil edilebilir en yakın sayı arasındaki
farktır. Aralıklar sayıların büyüklüğüne göre değişir.
Bu sabit tek başına ölçüm toleransını belirleyemez.
`(0.1 + 0.2).toFixed(2)` gösterim için `"0.30"` dizgesini
üretir. Hesaplamada elde edilen sayıyı değiştirmez.

Bilet modeli sıfır veya pozitif ücret kabul eder. Tam kısım
bir ile sekiz rakam arasındadır. İsteğe bağlı noktadan sonra
bir veya iki rakam bulunabilir. Başta ve sonda yer alan
boşluklar kırpılır. `0.1` on kuruş, `0.01` bir kuruştur.
Aşağıdaki desen ve tamamlama işlemi bu farkı korur.

```js
const pricePattern = /^([0-9]{1,8})(?:\.([0-9]{1,2}))?$/;

function parseMinorUnits(priceText) {
  const match = pricePattern.exec(priceText.trim());
  if (!match) return null;

  const [, whole, fraction = ""] = match;
  return BigInt(whole) * 100n + BigInt(fraction.padEnd(2, "0"));
}
```

İlk grup `"19.95"` girdisinden `"19"`, ikinci grup `"95"`
değerini yakalar. `(?:` ile başlayan grup, nokta ve kesir
kısmının birlikte isteğe bağlı olmasını sağlar. Bu gruptaki
`\.` gerçek bir noktayla eşleşir. Dizi ayrıştırmasındaki ilk
virgül eşleşmenin tamamını atlar. Kesir kısmı yoksa
`fraction` boş dizgeyle başlar. `padEnd(2, "0")` işlemi
`"1"` değerini `"10"`, boş dizgeyi `"00"` yapar.
Tam lira sayısını `100n` ile çarparak kuruşa çeviririz.
Kesir kısmını eklediğimizde `1995n` elde ederiz. Sondaki
`n` bir `BigInt` sabitini gösterir. Ayrıştırıcı geçersiz
metinde `null` döndürür. `0n` geçerli bir ücrettir ve
hata koşulundan ayrı denetlenir.

Model, bilet sayısının 1 ile 99 arasında bir tamsayı
olduğunu doğrular. Sonra doğrulanmış miktarı `BigInt`
türüne dönüştürüp çarpar. Atölyedeki bu sınırlı değerler,
`Number` türünün güvenli tamsayı aralığına da sığar.
Burada `BigInt`, birimin tamsayı olduğunu açıkça gösterir
ve daha büyük tamsayıların nasıl kayıpsız tutulduğunu
örnekler. `1995n * 3` ifadesi `TypeError` üretir. Bu
çarpmada iki işlenen aynı sayısal türde olmalıdır.

Biçimlendirici `5985n` değerini `100n` ile böler.
Tamsayı bölme `59n`, kalan işleci `85n` verir. İki
parçadan `"59.85"` dizgesini oluşturun. Ardından
Türk lirasının para birimi kodu olan `"TRY"` ile
`Intl.NumberFormat` kullanın. Kursun çalışma ortamında
biçimlendirici bu ondalık dizgeyi doğrudan okuyabilir.
Ondalık ayırıcıyı ve para birimi gösterimini seçilen yerel
ayara göre oluşturur. Atölye iki gösterimi yan yana
verir. `BigInt` değerini JavaScript Nesne Gösterimi
(JSON) ile iletirken `"totalMinor":"5985"` gibi bir
dizge alanı ve para birimi üzerinde anlaşın. Doğrudan
`BigInt` değeri alan standart `JSON.stringify()` çağrısı
hata verir. Alıcı, metni tamsayıya dönüştürmeden önce doğrular.

İkiden fazla ondalık basamağı olan ücretler bu girdi
sözleşmesine uymaz. Başka işlemler için yuvarlama kuralı
gerekebilir. Örneğin `100n / 3n` işlemi `33n`,
`100n % 3n` işlemi `1n` döndürür. Üç bilete 100 kuruş
dağıtırken bir kuruş artar. Payların toplamı ilk tutara
eşit olmalıysa kalan kuruşun kime verileceğini belirleyip
sonucu sınayın. Bu atölye yerel girdilerden örnek bir
fiyat hesaplar. Canlı bir sistemde geçerli tutarı sunucu
hesaplar ve doğrular.

### Baytları açıkça tanımlanmış görünümlerle okuyun

`ArrayBuffer` baytları tutar. Türlendirilmiş dizi, baytları belirli bir
sayısal türde öğeler olarak okur. Örneğin `Uint8Array` her baytı
işaretsiz 8 bitlik bir değer olarak görür. `DataView`, yan yana
iki baytı işaretsiz 16 bitlik bir tamsayı olarak yorumlayabilir.
Bu işlem bayt konumunu ve bayt sırasını açıkça belirtmenizi sağlar.
Uygulama yayımlanmış ikili bir biçimi okuyorsa bir alanın kaç bayt
olduğunu ve hangi sırayla okunduğunu o biçim belirler.

Atölye 258 sayısını, en anlamlı baytı önce gelecek biçimde iki bayta
yazar. Bu düzene büyük uçlu (big endian) denir.
`view.setUint16(0, 258, false)` çağrısında `0` bayt konumudur ve
`false` bu sırayı seçer. Bayt dizisi `[1, 2]` olur çünkü
`1 × 256 + 2 = 258` eşitliği geçerlidir. `bytes.subarray(0, 1)`
ile alınan görünüm ilk baytı kaynak tamponla paylaşır. Bu görünüm
üzerinden sıfır yazınca 16 bitlik sonuç 2'ye düşer. Daha önce
`bytes.slice()` ile alınan kopya `[1, 2]` değerini korur.
İlk baytları değiştirmeden önce ters sırayla okunacak değeri
tahmin edin ve `view.getUint16(0, true)` ile doğrulayın.

## 14.2 Metin için Unicode modeli

JavaScript dizgelerinin `length` değeri UTF-16 (Unicode Transformation
Format, 16 bit) kod birimlerini sayar. `"\u{1F39F}".length` sonucu
2'dir. Buradaki kaçış gösterimi, tek bir Unicode bilet simgesini belirtir.
`[..."\u{1F39F}"].length` sonucu 1'dir. Bu ikinci işlem Unicode kod noktalarını
sayar. Bir kişinin tek karakter gördüğü birleşik diziler birkaç kod
noktası içerebilir. `Intl.Segmenter` ile grafem kümelerini
ayırabilirsiniz. Eşdeğer yazımları aramada aynı kabul etmek
istiyorsanız normalleştirme biçimini seçip test edin. Görsel başlığın
yazımını koruyun.

### Başlığı koruyup bir arama anahtarı hazırlayın

Bir öğrencinin `İLETİŞİM Atölyesi` adlı etkinliği bulmak için
`iletişim` yazdığını düşünün. Kartta özgün başlık gösterilir.
Geçici arama anahtarı için ayrı bir kural uygulanır. Atölyede baştaki ve
sondaki boşluklar alınır ve metin Unicode Normalleştirme Biçimi C'ye
(NFC, Normalization Form C) dönüştürülür. Ardından `tr-TR` yerel
ayarıyla küçük harfe çevrilip yeniden normalleştirilir. Aynı adımlar
hem sorguya hem başlığa uygulanır.

Normalleştirme, eşdeğer karakter dizilerini aynı gösterime getirir.
Örneğin `I\u0307`, büyük I harfinden sonra birleşen bir üst nokta
içerir. NFC bunu `İ` biçiminde birleştirebilir. Büyük ve küçük
harf ilişkisi ise ayrı bir kuraldır. Türkçede `İ` harfinin küçüğü
`i`, `I` harfinin küçüğü `ı` olur. Varsayılan
`toLowerCase()`, `İ` için `i\u0307` üretir. Araya giren üst
nokta, anahtarın `iletişim` ile bire bir alt dizge olarak eşleşmesini
engelleyebilir. Ekranda özgün yazımı koruyun ve aramalarda aynı anahtar
üretme kuralını uygulayın.

`includes()` bir alt dizgeyi karakterleriyle arar. Bu atölyede
sorgudaki nokta gerçek bir noktadır. Boşluklar alındıktan sonra sorgu
boşsa tüm kayıtlar görünür. Aksanları yok sayma, birden fazla sözcükle
arama ve sıralama ayrı tasarım kararlarıdır. Başlıkları sıralamak için
uygun yerel ayarla kurulan bir `Intl.Collator` karşılaştırma işlevi
sağlar. Bu işlev dizgeleri bütün olarak karşılaştırır. Şekil 4.24,
sorgudan ekrandaki özgün başlığa kadar arama yolunu gösterir.

### Başlık uzunluğu sınırının neyi ölçtüğünü belirleyin

Bir Campus Hub kartı, etkinlik başlığının ilk üç
karakterini gösterebilir. Başlık aksanlı bir harfle veya
birkaç öğeden oluşan bir emojiyle başladığında “ilk üç”
ifadesini açmak gerekir. Sınırın ekrandaki karakterlere,
JavaScript dizgesine ya da kodlanmış veriye uygulanacağını
belirleyin. Her biri farklı bir uzunluk verebilir.

Atölye aşağıdaki başlığı kullanır. Klavyeniz aksanlı harfi
tek parça olarak yazsa bile kaçış dizileriyle aynı girdiyi
elde edebilirsiniz.

```js
const title = "A\u0301\u{1F469}\u200D\u{1F4BB}\u{1F39F}!";
```

Şekil 4.58'deki grupları inceleyin. İlk görünen harf,
birleştirici akut aksan taşıyan A'dır. Ardından kadın
teknoloji uzmanı emojisi gelir. Bu emoji kadın simgesini,
sıfır genişlikli birleştiriciyi (ZWJ) ve dizüstü bilgisayar
simgesini içerir. Bilet ve ünlem işareti başlığı tamamlar.
Satır, okuyucunun karakter olarak algıladığı birimlere
yakın dört **grafem kümesi** içerir.

**Kod noktası.** Unicode'da bir öğeyi belirten sayısal
değerdir. Dizgeyi yayma sözdizimiyle bir diziye açmak, kod
noktalarını tek tek dolaşır. Aksan ve birleştirici birer
kod noktası sayılır. Bu yüzden `[...title].length`
**7** sonucunu verir. Alttaki Unicode dizisini incelemek
istediğinizde bu ölçü işe yarar.

**Kod birimi.** JavaScript, dizge uzunluğunu ve kesim konumunu
16 bitlik Unicode Dönüşüm Biçimi (UTF-16) kod birimleriyle
ölçer. Bazı kod noktaları iki kod birimi kullanır.
Bu örnekte harf ile aksan birlikte 2, uzman emojisi 5,
bilet 2, ünlem ise 1 birim kullanır. `title.length`
**10** döndürür. Hiper Metin İşaretleme Dili'ndeki (HTML)
`maxlength` özelliği de kod birimlerini sayar. Bu nedenle
`maxlength="3"`, üç grafemlik bir önizlemeden farklı bir
sınır koyar. [MDN maxlength](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/maxlength)

**Bayt.** Metnin 8 bitlik Unicode Dönüşüm Biçiminde (UTF-8)
kapladığı yeri ölçmek için `TextEncoder` ile kodlayın.
Sonuç, her bayt için bir öğe içeren `Uint8Array` olur.
Şekildeki dört grup sırasıyla 3, 11, 4 ve 1 bayt kullanır.
Toplam **19** bayttır. Bu sayı yalnızca kodlanmış başlığı
ölçer. Başlığı taşıyan JSON kaydının bayt sayısı ayrıca
hesaplanır. [MDN TextEncoder.encode()](https://developer.mozilla.org/en-US/docs/Web/API/TextEncoder/encode)

**Grafem sınırı.** `Intl.Segmenter` kurucusuna
`granularity: "grapheme"` verildiğinde metin grafemlere
ayrılır. Her parçanın `segment` dizgesini alın. Kartın
gösterebileceği kadar tam parça seçip araya ayırıcı koymadan
birleştirin. Atölye bu önizlemeyi, aynı sayıyla kod birimi
konumundan kesilen metinle karşılaştırır.
[Unicode metin bölümleme kuralları](https://www.unicode.org/reports/tr29/) ·
[MDN Intl.Segmenter](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Segmenter)

```js
const segmenter = new Intl.Segmenter(undefined, { granularity: "grapheme" });
const encoder = new TextEncoder();

export function measureTitle(text, limit) {
  if (!Number.isSafeInteger(limit) || limit < 0) {
    throw new RangeError("The preview limit must be a nonnegative safe integer.");
  }
  const clusters = Array.from(segmenter.segment(text), part => part.segment);
  return {
    bytes: encoder.encode(text).length,
    codeUnits: text.length,
    codePoints: [...text].length,
    clusters,
    preview: clusters.slice(0, limit).join(""),
    codeUnitCut: text.slice(0, limit),
  };
}
```

Sınır üç olduğunda grafem önizlemesi aksanlı harfi, uzman
emojisini ve bileti içerir. Kod birimi kesimi, harf ve
aksandan sonra kadın kod noktasını oluşturan iki birimin
arasına denk gelir. Çiftin tek kalan ilk birimi, tanı için
yazdırılan JSON dizgesinde `\ud83d` olarak görünür.
Ayrışık `"Cafe\u0301"` örneğinde dört birimden kesmek
başka bir farkı gösterir. Kesim e harfini alır, aksanı
dışarıda bırakır. Dört grafem seçilince aksan harfle kalır.

Önizleme, başlığın özgün değerini korur. Düzenleme için
özgün değeri saklayın. Daha kısa görünümü gerektiği yerde
oluşturun. Depolama sözleşmesi bir bayt sınırı koyuyorsa
kodlanmış veriyi o kurala göre ölçün. Form bir grafem
sınırı belirtiyorsa kayıt nerede kabul ediliyorsa orada
bu ölçüyü doğrulayın. Normalleştirme kod noktası ve bayt
sayısını değiştirebilir. Sözleşme normalleştirilmiş girdi
istiyorsa ölçümden önce belirlenen kuralı uygulayın.

## 14.3 Zaman anı ve yerel gösterim

`Date` bir zaman değerini tutar. Saat dilimi, o anın ekranda nasıl
görüntüleneceğini etkiler. `2026-12-14T09:00:00Z` ifadesindeki
`Z`, UTC (Coordinated Universal Time) zamanını belirtir.
`Intl.DateTimeFormat` ile yerel ayar ve saat dilimi seçilerek aynı
an başka bir biçimde gösterilebilir. Bir dersin “her pazartesi 09.00”
kuralı ise takvim ve saat dilimi bilgisi gerektirir. Bir kez gerçekleşen
anı ve yinelenen yerel takvim kuralını ayrı modelleyin.

### Zaman damgasını girişte okuyup gösterimde biçimlendirin

Bir kayıtta `2026-12-16T22:30:00Z` değeri geldiğini düşünün.
Parçaları sırayla okuyun. Tarih 16 Aralık, saat 22.30, `Z` ise
Eşgüdümlü Evrensel Zamanı (UTC, Coordinated Universal Time) belirtir.
JavaScript'teki `Date` nesnesi zamanı milisaniye cinsinden bir
sayı olarak saklar. Aynı an UTC'de 16 Aralık saat 22.30, İstanbul'da
17 Aralık saat 01.30 olarak gösterilebilir. Şekil 4.24 iki gösterimin
aynı değerden nasıl türediğini gösterir.

Atölye `YYYY-MM-DDTHH:mm:ssZ` biçimini kabul eder. İlk denetim
yazımı doğrular. İkinci denetim değeri ayrıştırır ve
`toISOString()` ile geri dönüştürerek takvim alanlarının aynı
kaldığını doğrular. `2026-02-30T22:30:00Z` gibi görünüşte uygun bir
tarih, çalışma ortamı onu Mart ayına aktarsa bile denetimden geçmez.
`+03:00` gibi bir fark geçerli bir anı ifade edebilir. Bu atölyenin
girdi sözleşmesi ise `Z` ile biten biçimi kabul eder. Saat içermeyen
bir son teslim tarihi veya her hafta yerel saatle 09.00'da başlayan
bir toplantı için ayrı bir temsil gerekir. Mevsime göre saatlerin
değiştiği yerlerde bazı yerel saatler atlanabilir veya iki kez
yaşanabilir. Randevu planlayan özellik bu durumları nasıl
ele alacağını belirlemelidir.

`Intl.DateTimeFormat` için yerel ayar dil ve sunum biçimini, saat
dilimi ise gösterilecek saati belirler. Atölye, gün, saat ve dakika
alanlarını ayrı ayrı sınamak için `formatToParts()` kullanır. Böylece
sınama çalışma ortamının noktalama ve boşluk seçimlerine bağımlı
kalmaz. Şekil 4.25, gerçek bir tarayıcı çalıştırmasını gösterir.

### Atlanan saati, tekrarlanan saati ve geçen süreyi ayırt edin

İki Campus Hub katılımcısı, New York'taki bir ortak etkinliğe
varış saati olarak aynı tarihte 01.30'u bildiriyor. Kayıt
sistemine göre varışlar arasında bir saat var. İki bildirimin
de nasıl doğru olabildiğini anlamak için üç bilgiyi birbirinden
ayırın.

**Yerel tarih ve saat.** Takvimin ve saatin gösterdiği
değerdir. Örneğin 1 Kasım 2026 günü saat 01.30, katılımcının
yazdığı bilgiyi verir. Sistemin bu bilgiyi zaman çizelgesinde
bir ana yerleştirmek için ek veriye ihtiyacı olabilir.

**UTC farkı.** `-04:00` değeri yerel saatin Eşgüdümlü Evrensel
Zaman'dan (UTC) dört saat geride olduğunu gösterir. UTC'yi bulmak
için yerel saatten bu farkı çıkarın. `-04:00` farkıyla 01.30,
UTC'de 05.30'a karşılık gelir. `-05:00` farkıyla 01.30 ise
06.30'a karşılık gelir.

**Adlandırılmış saat dilimi.** `America/New_York`, İnternet
Tahsisli Sayılar Kurumunun (IANA) Saat Dilimi Veritabanı'ndaki
bir kural kümesini belirtir. Geçerli UTC farkı zaman anına göre
değişir. New York'ta yaz saati 2026'da 8 Mart'ta başladı ve
1 Kasım'da bitti. “Her pazartesi New York saatiyle 09.00”
gibi yerel saate bağlı bir kuralınız varsa saat diliminin
adını saklayın. [IANA Saat Dilimi Veritabanı](https://www.iana.org/time-zones) ·
[ABD Ulusal Standartlar ve Teknoloji Enstitüsünün yaz saati kuralları](https://www.nist.gov/pml/time-and-frequency-division/popular-links/daylight-saving-time-dst)

Şekil 4.54'teki iki geçişi karşılaştırın. Martta yerel saat,
`-05:00` farkıyla 01.59'u gösterdikten bir dakika sonra
`-04:00` farkıyla 03.00'ı gösterir. 02.00 ile 02.59 arası
atlanır. O gün 02.30'a konan bir randevu bu **saat boşluğuna**
düşer. Kasımda ise saat, ilk 01.00 diliminin sonundan ikinci
bir 01.00 diliminin başına döner. Bu **tekrar aralığında**
01.30 randevusu iki farklı ana karşılık gelebilir.

Bu durumlar seçilen dilimin saat kurallarına bağlıdır. Atölye
açıkça belirtilen UTC zaman damgalarıyla başlar. Böylece her
zaman anı baştan bellidir. `Intl.DateTimeFormat`, yerel saati
UTC farkıyla birlikte gösterir. Biçimlendirici `GMT-4` gibi
etiketler yazabilir. GMT, Greenwich Ortalama Zamanı anlamına
gelir. Geçen süreyi bulmak için kayıttaki milisaniye değerlerini
birbirinden çıkarın. Farkı 60.000'e bölerek dakikayı bulun.

```js
import { parseUtcSeconds } from "./schedule-model.js";

export function describeInterval(startText, endText, locale, timeZone) {
  const start = parseUtcSeconds(startText);
  const end = parseUtcSeconds(endText);
  const clock = new Intl.DateTimeFormat(locale, {
    timeZone,
    year: "numeric",
    month: "2-digit",
    day: "2-digit",
    hour: "2-digit",
    minute: "2-digit",
    hourCycle: "h23",
    timeZoneName: "shortOffset",
  });
  return {
    startParts: clock.formatToParts(start),
    endParts: clock.formatToParts(end),
    elapsedMinutes: (end.getTime() - start.getTime()) / 60_000,
  };
}
```

“Yarın aynı yerel saatte” koşulu için takvim kurallarını
izleyin. New York'ta 7 Mart 2026 günü saat 09.00,
UTC'de 14.00'tür. 8 Mart günü 09.00 ise UTC'de 13.00'tür.
Bu iki an arasında 23 saat vardır. İlk ana sabit 24 saat
eklerseniz ertesi gün yerel saat 10.00 olur. Özelliği
tasarlarken takvime göre mi yoksa geçen süreye göre mi
ilerleyeceğinizi belirleyin.

Yeni bir randevu girerken işlem ters yönde yürür. Yerel
tarih, yerel saat ve saat dilimi adıyla başlayın. Saat
atlanmışsa randevuyu kaydırmaya veya geçerli bir saat
istemeye karar verin. Saat tekrarlanıyorsa önceki ya da
sonraki anı seçin. Yerel bileşenlerle oluşturulan bir `Date`,
çalışma ortamının saat dilimini kullanır. Atlanan saati
boşluğun uzunluğu kadar ileri alır ve tekrarlanan saatte
önceki anı seçer. Campus Hub formunda uygulanan kuralı
ve seçilen UTC farkını gösterin. Desteklenen çalışma ortamı
Temporal sağlıyorsa `Temporal.ZonedDateTime` ile açık bir
seçim kuralı belirleyebilirsiniz. Örneğin iki durumu da
reddedip arayüzün kullanıcıdan seçim istemesini sağlayın.
Atölyedeki biçimlendirici, bilinen bir zaman anını yerel
saate çevirir. [MDN Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) ·
[MDN Intl.DateTimeFormat seçenekleri](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DateTimeFormat/DateTimeFormat) ·
[MDN Temporal.ZonedDateTime](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime)

## 14.4 JSON güven sınırındaki metindir

JSON (JavaScript Object Notation), yapılandırılmış veri değişiminde
kullanılan bir metin biçimidir. `JSON.parse()` metnin sözdizimini
okur. Geçerli JSON içinde yanlış türde bir kapasite ya da eksik kimlik
bulunabilir. Veriyi modelde kullanmadan önce nesne biçimini,
gerekli özellikleri ve aralıkları doğrulayın. `JSON.stringify()`
her JavaScript değerini kayıpsız taşımaz. `Date` çoğu zaman dizgeye
dönüşür. Döngüsel başvurular hata oluşturabilir. `BigInt` için
açık bir aktarım biçimi tasarlayın.

### Bir kayıt grubunu kullanmadan önce doğrulayın

Campus Hub bir etkinlik listesiyle birlikte biçim sürümünü alır.
Uygulama, `version: 1` ve `events` dizisi içeren bir nesne bekler.
Her etkinlikte boş olmayan bir kimlik dizgesi ve başlık, negatif
olmayan güvenli bir yer sayısı ve 14.3. bölümdeki biçime uygun UTC
zaman damgası bulunmalıdır. Şekil 4.26, metnin alınmasından güncel
listenin değiştirilmesine kadar geçen adımları gösterir.

İlk denetim metinle ilgilidir. `JSON.parse()`, bir JavaScript
değeri döndürür veya bozuk JSON için `SyntaxError` hatası verir.
`null` ve `[]` geçerli JSON değerleridir. İçe aktarıcı bir kayıt
grubunu temsil eden nesne beklediği için bu değerleri reddeder.
Sonraki denetimler etkinlik sözleşmesini uygular. Hem
`"seats": "4"` hem `"seats": 4` ayrıştırılabilir. İlki dizge,
ikincisi sayı üretir. Sayı kuralını ikincisi karşılar.
`"0042"` gibi bir kimliğin baştaki sıfırları korunur çünkü
Campus Hub kimliği bir etiket olarak kullanır.

Bazı kurallar dizinin tamamını ilgilendirir. İçe aktarıcı kimlikleri
bir kümede tutar ve aynı kimlikle yeniden karşılaşırsa grubu reddeder.
Aday listeyi yerel olarak oluşturur ve ancak her kayıt denetimden
geçtiğinde döndürür. Çağıran kod güncel listeyi tek atamada
değiştirebilir. İkinci kayıt geçersizse `events[1].seats` gibi
bir yol ilgili alanı gösterir. Önceki liste kullanılabilir durumda
kalır. Dizi dizinleri sıfırdan başladığı için bu yol ikinci kaydı
işaret eder.

### Hangi veriyi dışarı yazacağınızı belirleyin

`JSON.stringify()`, her JavaScript değer türü için ayrı kurallar
uygular. Console panelinde aşağıdaki iki ifadeyi deneyin.

```js
console.log(JSON.stringify({ id: "0042", seats: 0, note: undefined }));
console.log(JSON.stringify([undefined, NaN]));
```

Çıktıda `{"id":"0042","seats":0}` ve `[null,null]` görünür.
Nesnede `undefined` değerli bir özellik yazılmaz. Dizide
`undefined`, konumlar korunsun diye `null` olarak yazılır.
`NaN` gibi sonlu olmayan bir sayısal değer de `null` olur.
Bir tarih dizge olarak aktarılabilir. Dönüşte metni
ayrıştırdığınızda bu dizgenin anlamını etkinlik sözleşmesi belirler.
Alıcı programın eksik bir alanı açıkça verilen bir değerden
ayırabilmesi için dışarı yazılan alanları belirleyin.

### Alanı göndermemekle değerini kaldırmayı ayırt edin

Robotik Gecesi'nde üç boş yer var. Etkinliğin notunda
“Dizüstü bilgisayar getirin.” yazıyor. Düzenleyici, yalnızca
değiştirmek istediği alanları içeren bir nesne gönderebilir.
Bu işleme **kısmi güncelleme** denir. `{"seats":0}` gönderirse
Campus Hub boş yer sayısını sıfıra indirir ve notu saklar.
`{"note":null}` gönderirse notu kaldırır ve boş yer sayısını
korur. İki alanın güncelleme talimatı birbirinden bağımsızdır.

**Gönderilmeyen alan.** `{}` nesnesi iki alanı da içermez.
Uygulama mevcut değerleri korur. JavaScript nesnesinde bir
alana `undefined` atanırsa `JSON.stringify()` o alanı
çıktıya yazmaz. Karşı taraf bu durumda anahtarı hiç görmez.

**Açık kaldırma talimatı.** `{"note":null}` içinde anahtar
vardır ve değeri JSON'da temsil edilebilir. Atölyenin kuralına
göre `null`, notun bulunmadığını gösterir. `seats` alanı ise
yalnızca negatif olmayan güvenli tam sayıları kabul eder.
Bu yüzden `{"seats":null}` doğrulamadan geçmez.

**Açık değer ataması.** `{"note":"","seats":0}` içinde iki
alan da vardır. Boş metin, uzunluğu sıfır olan bir metin
değeridir. Atölye bu değeri saklar. Sıfır, hiç boş yer
kalmadığını bildirir. Başka bir uygulama boş notları reddetmeyi
seçebilir. Böyle bir kuralı veri sözleşmesine yazın ve sınayın.
Şekil 4.56, anahtar gönderilmediğinde, `null` ile gönderildiğinde
ve bir metinle gönderildiğinde ne olduğunu gösterir.

`Object.hasOwn(edit, "note")` çağrısı anahtarın nesnenin kendi
özelliği olup olmadığını sınar. Değer `null` ya da `undefined`
olsa bile var olan bir anahtar için `true` döner.
`if (edit.seats)` koşulu sıfır değerini atlar.
`edit.note ?? current.note` ifadesi, gelen talimat `null`
olduğunda eski notu korur. Bu işlemler değerle ilgili farklı
sorulara yanıt verir. Güncellemede önce anahtarın varlığını
sınamak gerekir. [MDN Object.hasOwn()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/hasOwn) ·
[MDN JSON.stringify()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON/stringify)

```js
const failure = reason => ({ ok: false, reason });

export function applyEventEdit(current, text) {
  if (typeof text !== "string") return failure("syntax");
  let edit;
  try {
    edit = JSON.parse(text);
  } catch (error) {
    if (!(error instanceof SyntaxError)) throw error;
    return failure("syntax");
  }
  if (edit === null || typeof edit !== "object" || Array.isArray(edit)) {
    return failure("shape");
  }
  if (Object.keys(edit).some(key => key !== "note" && key !== "seats")) {
    return failure("field");
  }

  const seats = Object.hasOwn(edit, "seats") ? edit.seats : current.seats;
  const note = Object.hasOwn(edit, "note") ? edit.note : current.note;
  if (!Number.isSafeInteger(seats) || seats < 0) return failure("seats");
  if (note !== null && typeof note !== "string") return failure("note");

  return { ok: true, event: { ...current, seats, note } };
}
```

Mevcut kayıt önceden doğrulanmıştır. İşlev gelen metni okur,
beklenen biçimde bir nesne olup olmadığına bakar ve yalnızca
düzenlenebilir iki alanı kabul eder. Yeni etkinliği döndürmeden
önce aday değerleri yerel değişkenlerde hesaplar.
`{"note":null,"seats":"0"}` içinde not talimatı geçerlidir,
ancak boş yer talimatı metindir. İşlev boş yer hatasını
bildirir ve çağıran kod mevcut kaydın tamamını korur. Yanlış
yazılan alan adı da reddedilir. Böylece düzenleyici hatayı
fark edip düzeltebilir.

Başarılı sonuç mevcut başlığı ve kimliği korur. Çağıran kod,
işlem başarılı olduğunda etkinliği yeni kayıtla değiştirir.
Böylece **doğrulama** ile **değişikliği uygulama** ayrı
adımlardır. Tarayıcı atölyesinde sayfa etkinliği taslak olarak
tutar. İleride sunucu tarafında kayıt yapılırken hangi
kaydın düzenleneceği, kullanıcının yetkisi ve eşzamanlı
değişikliklerin nasıl ele alınacağı da belirlenir.

## 14.5 Düzenli ifadeler metin biçimini tanımlar

`/^[0-9]+$/` ifadesi, metnin başından başlayıp bir veya daha fazla
ASCII rakamını arar. Uçtaki satır sonu gibi durumlarda JavaScript'teki
`$` davranışını ve kullanılan bayrakları denetleyin. Tam eşleşmenin
önemli olduğu sınırda girdinin ön işlemlerini ve kabul edilen karakterleri
açıkça tanımlayın. Deseni doğruladıktan sonra sayısal tür ve aralık
kurallarını ayrıca uygulayın. `g` veya `y` bayrağı kullanan bir
desen, sonraki aramaya ilişkin `lastIndex` durumunu tutabilir.
Aynı `test()` çağrısını iki kez yaptığınızda sonucu etkileyebilir.

### Derslik kodundan alanları ayırın

Campus Hub'da `EN-203` kodu `EN` binasını, 2. katı ve `03`
numaralı dersliği belirtir. Aşağıdaki desen bu üç parçayı adlandırır.
Her ad, yakalama grubunun başında `?<` ile `>` arasında yazılır.

```js
const room = /^(?<building>[A-Z]{2})-(?<floor>[0-9])(?<room>[0-9]{2})$/;
const match = room.exec("EN-203");
console.log(match.groups.building, match.groups.floor, match.groups.room);
```

Çıktı `EN 2 03` olur. Yakalanan değerler dizgedir. Atölye kat
bilgisini sayıya çevirir ve derslik etiketi olan `03` değerini korur.
Ardından binanın varlığını ve kat ile derslik numarasının kampüs
sınırlarına uyup uymadığını denetler. `EN-299` aynı desene uyar,
ancak derslik numarası izin verilen sınırı aşar. Şekil 4.28,
yakalanan alanları ve ardından yapılan denetimleri gösterir.

Çağıran kod yalnızca bir mantıksal değer istiyorsa `test()` kullanın.
Eşleşen metin, yakalama grupları veya başlangıç konumu gerekiyorsa
`exec()` kullanın. `exec()` eşleşme bulamazsa `null` döndürür.
`groups` alanını okumadan önce sonucu denetleyin. Parantezler,
yakalama yapmadan da seçenekleri gruplayabilir. Örneğin
`(?:EN|SC)`, binayı belirten iki kısaltmadan birini seçer.
Atölye, kampüs kurallarının kodun yazım biçiminden bağımsız
okunup sınanabilmesi için bir bina kümesi kullanır.

### Bir notu tarayıp arama konumunu izleyin

Derslik doğrulamasında başlangıç ve bitiş işaretleri tüm girdiyi
sınırlar. `m` bayrağı bu işaretlere satır temelli davranış
kazandırdığı için doğrulama deseni onu kullanmaz. Bir notun
sözcükleri arasında birkaç derslik kodu bulunabilir. Atölyedeki
tarama deseni iki uçta `\b` kullanır, `g` bayrağıyla da notun
tamamında aday arar. Bu sınırlar, örneğin ASCII derslik kodları ve
olağan ayraçları için uygundur. Çağıran kod, adayları kabul edilen
derslikler arasında göstermeden önce tek tek doğrular. Eşleşmenin
`index` alanı, girdinin başından itibaren UTF-16 kod birimlerini
sayar. Bu ölçüyü 14.2. bölümdeki metin örnekleriyle karşılaştırın.

Genel arama bayrağıyla kullanılan `matchAll()`, eşleşmeler için
bir yineleyici verir ve yakalama bilgilerini korur. Atölye her
taramaya yeni bir desen nesnesiyle başlar. Aynı genel desen
nesnesini `test()` veya `exec()` ile yeniden kullanırsanız
sonraki çağrıdan önce `lastIndex` değerine bakın. `/EN-203/g`,
`"EN-203"` girdisiyle eşleştiğinde konum 6 olur. Aynı nesne ve
girdiyle ikinci `test()` çağrısı oradan başlar, eşleşme bulamaz
ve konumu 0'a döndürür. Üçüncü çağrı başarılıdır. Yapışkan
`y` bayrağı eşleşmenin tam `lastIndex` konumunda başlamasını
ister. Genel arama ileride de eşleşme arayabilir. Şekil 4.29,
tarayıcıda üç çağrının sonuçlarını gösterir.

### Metni şablonla veya geri çağırım işleviyle değiştirin

Bir Campus Hub tabelasında `A.1 | A.1 | AB1` yazıyor.
Düzenleyici `A.1` olarak yazılan iki etiketi değiştirmek
istiyor. Önce etiketleri nasıl bulacağınıza, ardından
her eşleşmenin yerine ne yazacağınıza karar verin.
Bu iki kararın kuralları ayrıdır.

Etiketi tam yazımıyla aramak için ilk bağımsız değişkene
bir dizge verin. `"A.1"` içindeki nokta, yazıldığı
gibi eşleşir. Bu yüzden `AB1` eşleşmez.
`text.replace("A.1", "West")` ilk eşleşmeyi,
`text.replaceAll("A.1", "West")` ise iki eşleşmeyi
de değiştirir. İki yöntem de yeni bir dizge döndürür.
Özgün notu saklayıp dönen metni uygun yerde gösterin
veya kaydedin. Bu tabelada ayırıcılar belli olduğu için
alt dizge araması yeterlidir. Yapılandırılmış bir salon
listesinde güncellenecek kaydı salon alanından seçin.

Yeni değer bir dizge olduğunda JavaScript bu değeri
**değiştirme şablonu** olarak yorumlayabilir.
`$&` dizisi, eşleşen metnin tamamını ekler. Böylece
`"[$&]"` her etiketi köşeli ayraç içine alır.
`"$$"` ise tek dolar işareti yazar. Düzenli ifade
kullanıldığında `$1` ilk yakalama grubunun değerini
yazar. `$<building>` de varsa `building` adlı
grubun değerini ekler. Bu diziler ikinci bağımsız
değişkenin kurallarına aittir. Arama kuralını ilk
bağımsız değişken belirler. Şekil 4.60 bir eşleşme
için iki değiştirme yolunu gösterir.
[MDN String.replace()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/replace)

Yeni etiketin girildiği gibi görünmesini istiyorsanız
**geri çağırım işlevi** kullanın. JavaScript her
eşleşmede işlevi çağırır ve dönen dizgeyi doğrudan ekler.
Düzenleyici `[$&]` yazdıysa hem dolar işareti hem de
ve işareti korunur. Aranan değer bir dizgeyse çağırım
sırasıyla eşleşen alt dizgeyi, özgün metindeki başlangıç
konumunu ve özgün metni alır. Konum, sıfırdan başlayan
UTF-16 kod birimi dizinidir. Önceki değiştirme çıktıyı
uzatsa da sonraki eşleşmenin konumu kaynak metne aittir.

```js
export function compareReplacements(text, search, replacement) {
  const offsets = [];
  if (search === "") return { first: text, all: text, literal: text, offsets };

  const first = text.replace(search, replacement);
  const all = text.replaceAll(search, replacement);
  const literal = text.replaceAll(search, (_match, offset) => {
    offsets.push(offset);
    return replacement;
  });
  return { first, all, literal, offsets };
}
```

Tabeladaki iki eşleşme 0 ve 6 konumlarında başlar.
Atölye, her seçimin sonucunu göstermek için üç çıktı
sunar. Arama alanı boşsa atölye özgün tabelayı korur.
`replaceAll("", value)` doğrudan çağrılırsa JavaScript
yeni değeri metnin başına, sonuna ve her kod birimi
sınırına ekler. Arama alanı isteğe bağlıysa yöntem
çağrılmadan önce boş girdiye ne yapılacağını belirleyin.
[MDN String.replaceAll()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/replaceAll)

Etiketler bir desene uyuyorsa düzenli ifade, eşleşmenin
parçalarını çıktı için yakalayabilir. Aşağıdaki örnek
`EN-203` kodundan `EN` binasını, `2` katını ve
`03` odasını çıkarır. Geri çağırım önce tam eşleşmeyi,
ardından yakalama değerlerini alır. Yalnızca bu değerleri
kullanıyorsanız parametre listesini orada bitirin.
Baştaki sıfırın kalması için oda numarasını metin olarak
tutun. `g` bayrağı, `replace()` çağrısının nottaki
tüm salon kodlarını işlemesini sağlar. `replaceAll()`
çağrısına düzenli ifade veriyorsanız `g` zorunludur.

```js
export function formatRoomLabels(note) {
  return note.replace(
    /\b([A-Z]{2})-([0-9])([0-9]{2})\b/g,
    (_match, building, floor, room) => `${building} / ${floor} / ${room}`
  );
}
```

Biçimlendirici, salon kodunun gösterimini değiştirir.
Özgün kayıttaki kimlik yerinde kalır. Salonun gerçekten
var olup olmadığını belirlemek için salon eşleme
atölyesindeki gibi özgün kodu doğrulayın veya dizinde arayın.

# 15. Modüller bağımlılıkları açıkça gösterir

Modül, tanımları bir kapsamda toplar ve `export` ile başkalarının
kullanabileceği adları açar. `import` bu adları kaynak modülden
bağlar. Hangi modülün hesapladığını, hangisinin kullanıcı arayüzünü
çizdiğini ve hangisinin sınadığını Şekil 4.16'da izleyin. Tarayıcı
HTML'deki `type="module"` girdisinden modül ağını yükler. Node.js
çalıştırılan dosyanın uzantısına ve paket ayarına göre modül biçimini
belirler. Göreli içe aktarma yolu, onu içeren modüle göre çözülür.

İçe aktarılan ad, dışa aktarılan bağlamayı canlı izler. İçe aktaran
modül yeniden atama yapamaz. Karşılıklı içe aktarmada bir ad
başlatılmadan önce okunabilir. Modelin arayüze bağlı olmaması bu
gibi döngüleri önlemeye ve model sınamalarını kolaylaştırmaya yardım eder.

<!-- figure:javascript-module-graph -->

## 15.1 Katı kip bazı hata türlerini görünür kılar

ECMAScript modülleri katı kipte çalışır. Klasik bir betik veya işlev
belirli koşullarda `"use strict"` yönergesiyle bu kipi seçebilir.
Daha önce bildirilmeyen bir ada atama yapmak katı kipte hata
üretir. Normal işlevin alıcısız çağrısında `this`
`undefined` olur. Hata kipleri değiştiği için eski bir klasik betiği
modüle dönüştürürken yalnızca sözdizimini değiştirip bırakmayın.
İlk yüklemeyi, yöntem çağrılarını ve paylaşılan varsayımları sınayın.

## 15.2 Belleği çalışma zamanı yönetir, erişilebilirlik önemini korur

Çöp toplama, programın köklerinden artık ulaşılamayan nesnelerin
belleğini geri kazanabilir. Bir nesneyi diziden çıkarmak, o nesneye
giden bütün yolları kaldırmış sayılmaz. Bir Map, bir kayıtlı dinleyici
ya da bir kapanış nesneye erişimi sürdürebilir. Kapanan görünümlerde
dinleyicileri ve artık işlenmeyecek verileri yaşam döngüsüne göre
temizleyin. Belleğin hangi anda geri kazanılacağını uygulama
davranışının parçası yapmayın.

### Girdileri değişmeyen bir hesaplamanın sonucunu saklayın

Robotik Gecesi kaydında kapasite sekiz, kayıtlı kişi sayısı beştir.
Etkinlik kartında üç boş yer görünür. Üç sayısı **türetilmiş veridir**.
Sayfa yeniden çizildiğinde bu iki alan değişmemişse kart aynı sonucu
yeniden hesaplayabilir. Hesabın dayanağı, kaydın güncel alanlarıdır.

Çıkarma işlemi her çizimde tekrarlanabilecek kadar ucuzdur. Bu kez kartın
büyük bir oturma planını tarayarak yan yana boş yerleri bulması gerektiğini
düşünün. Sayfanın birkaç bölümü değişmeyen aynı plan için bu hesabı istiyorsa
ilk sonucu saklamak yararlı olabilir. Bir hesaplamanın sonucunu bu şekilde
saklayıp aynı girdilerle yeniden kullanmaya **memoizasyon** denir. Aranan
girdi önbellekte yoksa sonuç hesaplanıp eklenir (*cache miss*). Girdi varsa
saklanan sonuç okunur (*cache hit*). Şekil 4.48'de önce kayıttan saklanan
değere giden yolu, ardından bir kişi daha kaydolduğunda olanları izleyin.

Atölyede sonucu elle doğrulayabilmek için çıkarma işlemini kullanıyoruz.
`labs/week-04-state/cache-model.js` dosyasındaki kurucu işlev her okuyucu
için ayrı bir önbellek oluşturur. Döndürdüğü yöntemler, önbelleğe ve
hesaplama sayacına kapanış üzerinden erişir.

```js
export function createSeatReader() {
  const cache = new WeakMap();
  let computations = 0;

  return {
    read(event) {
      if (cache.has(event)) return cache.get(event);

      const remaining = Math.max(0, event.capacity - event.registered);
      cache.set(event, remaining);
      computations += 1;
      return remaining;
    },
    invalidate(event) {
      return cache.delete(event);
    },
    get computations() {
      return computations;
    },
  };
}
```

Burada anahtar, etkinlik nesnesinin kendisidir. İki değişken aynı nesneyi
gösteriyorsa önbellekte aynı girdiye ulaşır. `{ ...event }` ifadesi yeni
bir nesne oluşturur. Alanları ve etkinlik kimliği aynı kalsa bile yeni
nesnenin bellek kimliği ayrıdır. Sayaç yalnızca sonuç yeniden hesaplanınca
artar. `get computations()` erişimcisi, arayüzün sayacı bir özellik gibi
okumasını sağlar. `has(event)`, kaydedilen sonuç sıfır olsa da girdinin
varlığını saptar. `if (cache.get(event))` koşulu ise sıfır okuduğunda
girdi yokmuş gibi davranır ve hesabı gereksiz yere tekrarlar.

`event.registered += 1` ataması mevcut nesnenin bir alanını değiştirir.
Önbellek aynı nesneyi bulur ve güncel kayıtta iki boş yer kalmışken üç
sonucunu döndürür. Saklanan değer artık **güncelliğini yitirmiştir**.
Kayıtlar yerinde güncelleniyorsa sonucu etkileyen her değişiklikten sonra,
bir sonraki okumadan önce ilgili girdi silinmelidir. `invalidate(event)`
bu girdiyi kaldırır. Değişiklik için yeni bir kayıt oluşturulduğunda,
okuyucu yeni nesneyi alır ve ilk okumada hesabı yapar. Yayma sözdizimi
yalnızca dış kaydı kopyalar. Hesap iç içe bir oturma planına bağlıysa
güncelleme sırasında eski kaydın iç verileri de korunmalıdır.

Anahtar, sonucu değiştirebilecek bütün girdileri ayırt etmelidir. Bazı
görünümlerin erişilebilirlik için ayrılan koltukları saydığını, bazılarının
bu yerleri dışarıda bıraktığını düşünün. Aynı etkinlik nesnesi için iki
geçerli sonuç vardır. Her kural için ayrı bir okuyucu oluşturabilir veya
etkinliğin önbellek girdisinde kuralı sonuca bağlayan küçük bir `Map`
tutabilirsiniz. Önbellekte arama zaman alır ve saklanan girdiler bellekte
yer kaplar. Memoizasyon kullanmaya karar vermeden önce gerçekçi bir
iş yükünde tekrarlanan okumaların maliyetini ölçün.

Ulaşılabilir durumdaki bir `Map`, anahtarlarını bellekte tutar ve
girdilerinin listelenmesini sağlar. Girdileri incelemek veya sayısına
sınır koymak istediğinizde bu özellikler işe yarar. `WeakMap`, bir
nesneyi veriyle ilişkilendirir. Bu ilişki tek başına anahtar nesneyi
bellekte tutmaz. Koleksiyonda girdi listesi, `size` özelliği ve
`clear()` yöntemi bulunmaz. Atölye başa dönerken yeni bir okuyucu
oluşturur. Sayaç yalnızca hesabın kaç kez çalıştığını gösterir ve çöp
toplama hakkında bilgi vermez. Atölyede anahtarlar nesnedir. Güncel
JavaScript, genel simge kaydına eklenmemiş simgeleri de zayıf anahtar
olarak kabul eder. Metin biçimindeki bir etkinlik kimliğini anahtar
yapmak için `Map` gibi metin anahtarlarını destekleyen bir yapı
kullanın. Koleksiyon işlemleri ve anahtarların yaşam süresi için
[MDN WeakMap](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/WeakMap)
ve [ECMAScript koleksiyon belirtimine](https://tc39.es/ecma262/multipage/keyed-collections.html#sec-weakmap-objects)
bakabilirsiniz.

## 15.3 Canlı içe aktarımı kaynak modülden ekrana kadar izleyin

Campus Hub sayfası açıldığında etkinlikte iki boş yer vardır. Sayfa güncel
sayıyı ekranda gösterir. Özet modülü de etkinliğin dolu olup olmadığına aynı
sayıyla karar verir. İki modül ayrı sayaç tutarsa bir yer ayrıldığında
ekrandaki sayı azalabilir, özet ise hâlâ iki boş yer gösterebilir.
Atölyede sayıyı `seat-pool.js` tutar. Bu modül, sayının sıfırın altına
inmesini önleyen kuralı da uygular.

```js
// seat-pool.js
export let remaining = 2;

export function reserveSeat() {
  if (remaining === 0) return false;
  remaining -= 1;
  return true;
}
```

`import { remaining, reserveSeat } from "./seat-pool.js"` satırındaki
süslü parantezler iki adlı dışa aktarımı seçer. Sayfa `remaining` adını
her okuduğunda kaynak modüldeki bağlamanın güncel değerini alır. Sayıyı
değiştirmek için `reserveSeat()` işlevini çağırır. Sayfa modülünde
`remaining = 10` satırı çalışırsa `TypeError` oluşur. İçe aktaran
modül için bu ad salt okunurdur. Dışa aktarılan değer değiştirilebilir
bir nesneyse kaynak modül koruma sağlamadığı sürece nesnenin özellikleri
değiştirilebilir. Bu örnekte dışa aktarılan değer bir sayıdır ve
değişiklik işlev çağrısıyla yapılır.

Şimdi sayfa modülündeki `const openingCount = remaining` satırına bakın.
Sağ taraf o anda `2` değerini verir. İçeri aktarılan `remaining` daha
sonra `1` değerini gösterse bile `openingCount` değeri `2` kalır.
Atama, okuma anındaki sayıyı saklar. İçe aktarma ise adı kaynak
bağlamaya bağlar. Özet modülü de `remaining` adını içe aktarır ve
`readSeatSummary()` her çağrıldığında o anki değeri okur. Modül
atölyesindeki Şekil 4.30, bir yer ayrıldıktan sonra bu üç okumanın
sonuçlarını gösterir.

### Giriş modülünü çalıştırmadan önce bağımlılıkları izleyin

Tarayıcı önce `module-workshop.html` dosyasındaki betik öğesiyle
karşılaşır. Öğenin `src` adresi belgenin temel adresine göre çözülür.
Giriş modülünün içindeki `./seat-pool.js` yolu ise giriş modülünün
adresine göre çözülür. Betik `app/` klasöründe olsaydı aynı yol
`seat-pool.js` dosyasını o klasörde arardı. Tarayıcı özet modülünün
belirttiği bağımlılığı da izler. Bu sayfada iki modülün yolu da
aynı modül adresine çıkar.

Bu bağımlılık ağında çalışma ortamı kaynakları yükler ve ayrıştırır.
İstenen adları dışa aktarımlara bağlar. Ardından giriş modülünün üst
düzey kodundan önce bağımlılıkları yürütür. Yer sayacını tutan modül
bu ağda bir kez yürütüldüğü için sayfa ve özet aynı sayıyı okur.
Sayfayı yenilediğinizde atölye yeniden başlar ve sayı iki olur.
İki tarayıcı sekmesi ayrı sayaçlar tutar. Gerçek bir yer ayırma
sisteminde sınırı tüm kullanıcılar için sunucu uygular.

### Modül arayüzünü seçin ve bağlantı hatasını bulun

`import { remaining as seatsLeft } from "./seat-pool.js"` gibi
bir deyimle içe aktarılan ada yerel bir ad verebilirsiniz.
`as` sözcüğünün solundaki ad bir dışa aktarımla eşleşmelidir.
Sağdaki ad, içe aktaran dosyada kullanılır. Bir modül ayrıca
bir varsayılan dışa aktarım tanımlayabilir. Varsayılan içe
aktarımda süslü parantez kullanılmaz ve yerel adı içe aktaran
dosya seçer. `import * as pool from "./seat-pool.js"` deyimi
dışa aktarımları bir ad alanında toplar. `pool.remaining` güncel
değeri okur. Bu örnekte adlı dışa aktarımlar, sayfanın hangi
adlara bağlı olduğunu dosyanın başında gösterir.

Tarayıcı bir bağımlılığı bulamazsa geliştirici araçlarını açın,
**Network (Ağ)** panelini seçin ve sayfayı yenileyin. Başarısız
isteğin adresini, yolu yazan modüldeki içe aktarım deyimiyle
karşılaştırın. İstek başarılı olduğu hâlde **Console (Konsol)**
belirli bir adın dışa aktarılmadığını bildiriyorsa içe aktaran
deyimdeki ve kaynak dosyadaki adları karşılaştırın. Başarılı istek
dosyanın ulaştığını gösterir. Bağlama aşamasında her istenen
adın karşılığı bulunmalıdır. Hata **Bir yer ayır** düğmesine
bastıktan sonra ortaya çıkarsa sayfa olay işleyicisini kuracak
ölçüde çalışmıştır. İncelemeye işleyici ve çağırdığı işlevle başlayın.

Döngülü bir bağımlılık ağında modüllerden biri, ilgili modül henüz
başlangıç değerini vermeden bir bağlamayı okumaya çalışabilir.
Bu durumda `ReferenceError` oluşabilir. Yer sayacının yeniden
kullanılabilmesi için sayfa ve özet modülü sayacı içe aktarır.
Sayaç modülü bu iki tüketiciye bağımlı değildir. 7. bölüm, paket
belirteçleri ve derleme araçları için bu ilişkiyi ayrıntılandırır.

## 15.4 Modül döngüsünü izleyin ve değerin sahibini belirleyin

Campus Hub etkinlik planı, üç boş yer olduğunu gösterecek.
Plan, sekiz kişilik kapasiteyi tutuyor. Özet modülü bu
sayıdan beş kaydı çıkarıyor. Geliştirici özeti plana,
kapasiteyi de özete içe aktarıyor. Şekil 4.62'deki okları
izleyin. Plan özete, özet de plana bağımlıdır. Bir modülden
başlayıp bağımlılıkları izlediğinizde aynı modüle dönüyorsanız
bir **döngü** oluşmuştur.

### Erken okumayı bulun

Aşağıdaki dosyalar `labs/week-04-state/module-order/`
dizininde bulunur. Atölye önce `eager-plan.js` modülünü
içe aktarır.

```js
// eager-plan.js
import { remaining } from "./eager-summary.js";

export const capacity = 8;
export const plannedSeats = remaining;
```

```js
// eager-summary.js
import { capacity } from "./eager-plan.js";

export const remaining = capacity - 5;
```

Çalışma ortamı istenen iki dışa aktarımı bağlayabilir.
`capacity` ve `remaining` adlarını, ilk değerlerini
veren ifadeler çalışmadan önce bulur. Planın
değerlendirilmesi özet modülüne uğrar. Özet kendi içe
aktarımını izleyip plana döndüğünde plan zaten
değerlendirme yolundadır. Özet, `capacity - 5`
ifadesini çalıştırmaya başlar. Planda `capacity`
değerini veren satır henüz çalışmamıştır. Erken okuma
bu yüzden `ReferenceError` üretir. Bölüm 10.1'deki
geçici ölü bölge burada modül sınırının ötesinden görülür.

Hata iletisinin yazımı çalışma ortamına göre değişebilir.
Hatanın türüne ve kaynak satırına bakın. Ağ panelinde
iki dosyanın da başarılı bir yanıtla gelmesi, dosyaların
iletildiğini gösterir. Bu örnekte `ReferenceError`,
değerlendirme sırasında bir bağlamanın erken okunduğunu
bildirir. Bağımlılık oklarını izleyip yol üzerindeki
ilk üst düzey okumayı bulun.
[MDN JavaScript modülleri ve döngüler](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules/Module_graph#cyclic_imports) ·
[ECMAScript döngüsel modül kayıtları](https://tc39.es/ecma262/multipage/ecmascript-language-scripts-and-modules.html#sec-cyclic-module-records)

### Okumayı daha sonra yapılacak bir çağrıya taşıyın

İkinci dosya çiftinde karşılıklı bağımlılık aynı kalır.
`deferred-summary.js`, hesabı işlevin içine alır.
İşlev tanımlanırken gövdesi çalışmaz. Hesap çağrı
yapıldığında yürütülür.

```js
// deferred-summary.js
import { capacity } from "./deferred-plan.js";

export function readRemaining() {
  return capacity - 5;
}
```

```js
// deferred-plan.js
import { readRemaining } from "./deferred-summary.js";

export const capacity = 8;

export function buildPlan() {
  return readRemaining();
}
```

Atölye, plan başarıyla içe aktarıldıktan sonra
`buildPlan()` çağırır. O anda `capacity` değeri 8'dir.
`readRemaining()` 3 döndürür. Sonucu belirleyen
şey çağrının zamanıdır. `readRemaining()` özet
dosyasının üst düzeyinde çağrılsaydı ilk örnekteki gibi
henüz ilk değerini almamış bağlama okunurdu.

### Ortak değeri kendi modülüne taşıyın

Son örnekte `capacity.js` sayıyı tutar ve değeri
kullanan modüllerin hiçbirini içe aktarmaz.
`independent-summary.js` önce değerlendirmesi biten
bağımlılıktan bağlamayı okur. Böylece özet dışa
aktardığı değeri üst düzeyde hesaplayabilir.

```js
// capacity.js
export const capacity = 8;
```

```js
// independent-summary.js
import { capacity } from "./capacity.js";

export const remaining = capacity - 5;
```

İki modül aynı girdiye ihtiyaç duyduğunda bu değeri hangi
modülün tutacağını belirleyin. Plan ile özet, kapasiteyi
tutan küçük bir modülden içe aktarım yapabilir. Bağımlılık
yönü, kapasite değişirse hangi dosyaya bakılacağını
gösterir. Kapasite zaten çağıran modüldeyse hesaplama
işlevine bağımsız değişken olarak da verilebilir.

Tarayıcı atölyesi, her örneği gerektiğinde `import()`
ile kendi modül ağı üzerinden çalıştırır. İlk içe
aktarım değerlendirme hatasıyla reddedilir. Diğer
ikisi tamamlanıp sonuçlarını aynı sayfada gösterebilir.
Bölüm 6'da promise sonuçlarını, Bölüm 7'de ise dinamik
yüklemenin uygulama tasarımındaki yerini inceleyeceksiniz.
[MDN dinamik içe aktarım](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/import)

---

# 16. Dil temeli sonraki tarayıcı katmanlarını hazırlar

Bu bölümde bir metni doğruladınız, sayıya çevirdiniz, kararı hesapladınız,
kayıt listesini dönüştürdünüz ve sonucu sınadınız. 5. oturumda bu
sözleşmeleri canlı belge, olaylar ve formlarla bağlayacaksınız.
Altıncı oturumda sonucu daha sonra gelen işlemlerin zamanlamasını ve
hata sınırlarını ele alacaksınız. 7. oturumda modül bağımlılıkları, araçlar
ve TypeScript ile veri sözleşmeleri daha açık hâle gelecek.

İlerleme ölçütü olarak bir sonucun kaynağını gösterin. Girdi hangi
sınırdan geldi? Veri hangi yapıyla tutuldu? Hangi işlev kararı üretti?
Ekrana kim yazdı? Aynı sonucu yeniden doğrulamak için hangi sınama
çalıştırılabilir?

# Yönlendirmeli laboratuvar - Campus Hub etkinlik uygunluğunu modelleyin

## Amaç ve kanıt

Bu çalışmada `labs/week-04/events.js` içindeki model işlevleri, etkinlikleri doğrular ve boş yer sayısını, durumu ve başlığı üretir. Tamamlandığında terminaldeki sınamalar, tarayıcıdaki kartlar ve modelin kodu aynı sonucu göstermelidir.

## Adım 1 - Her giriş noktasını çalıştırın ve kanıtını adlandırın

Depo kökünde `node labs/starters/week-04/hello.js` komutunu çalıştırın. İki satırlık selamlama ve toplama sonucunu bekleyin. Kendi `labs/week-04/hello.js` dosyanızda ek kod varsa bu dosyanın çıktısını ayrıca okuyun. Ardından `npm run serve:week04` ile sunucuyu başlatın. Terminali açık tutun. Tarayıcıda yazdırılan adresin kökünü ve ardından `/hello-browser.html` yolunu açın. Network panelinde her belgenin istediği betiği bulun. Console panelindeki iletileri ve ekranda görünen başlığı ayrı ayrı kaydedin.

## Adım 2 - Başlangıç durumunu kaydedin

Depo kökünden `dir package.json` ve `npm test` komutlarını çalıştırın. Sunucu açıkken ikinci terminali sınamalar için kullanabilirsiniz. Gözleme hangi dosyanın ve hangi sürümün yol açtığını yazın.

## Adım 3 - Etkinlik yapısını ve dizinleri okuyun

`labs/week-04/events.js` dosyasında bir etkinliğin başlık, kategori, kapasite, kayıt ve öne çıkarma alanlarını bulun. Kapasite 80 ve kayıt sayısı 62 ise 18 boş yer beklenir. İlk ve son etkinliği `events[0]` ve `events[events.length - 1]` ile bulun. Konumlarının neden 0 ve 2 olduğunu açıklayın.

## Adım 4 - Dil kanıtı sayfasını izleyin

Açık sunucunun adresine `/language-evidence.html` yolunu ekleyin. Şekil 4.11'deki döngü, parametre, dönüş ve dizi bölümlerini `language-examples.js` dosyasındaki satırlarla eşleştirin. Depo kökünde `npm run test:week04` çalıştırıp test adlarına bakın.

## Adım 5 - Her defasında bir işlevi tamamlayın

Önce `seatsRemaining(event)` işlevini ekleyin ve sınayın. Sonra `eventStatus(event)` kararlarını yazın. Boş yer 0 olduğunda `full`, 1 ile 10 arasında `almost full`, daha büyükse `open` sonucunu bekleyin. Sınır değeri 10 için ayrı bir sınama kullanın.

## Adım 6 - Koleksiyonu dönüştürün

`filterEvents(allEvents, category)` seçilen kayıtları döndürür. `summarizeEvents(allEvents)` görünümün ihtiyaç duyduğu özetleri üretir. Kaynağın sırasını ve uzunluğunu çağrıdan önce ve sonra karşılaştırın. İki işlevin hangi türde öğeler döndürdüğünü not edin.

## Adım 7 - Veri sınırını doğrulayın

Eksik veya yanlış türde kapasite ve kayıt değeri için `TypeError` üreten bir deneme yapın. Hata yığınındaki ilk ilgili satırı okuyun. Sonra geçerli girdiyi geri koyup modelin beklenen değeri döndürdüğünü sınayın.

## Adım 8 - Anahtarlı kategori dizini kurun

`groupEventsByCategory(allEvents)`, anahtarları kategoriler, değerleri eşleşen kayıt dizileri olan bir Map döndürsün. Bir grup dizisine yerel bir öğe ekleyin ve kaynak dizinin uzunluğunu tekrar ölçün. Kayıt nesnelerinin paylaşılması ve dizi yapısının ayrı olması birlikte mümkündür.

## Adım 9 - Özel durum taşıyan kapanış kurun

`createEventRegistry(initialEvents)` içinde kayıtları özel bir Map'te tutun. `add(event)`, `findByTitle(title)` ve `list()` işlemlerini döndürün. `list()` yeni bir dış dizi vermelidir. Dönen diziden bir üyeyi kaldırıp kayıt defterinde aynı kaydın kaldığını doğrulayın.

## Adım 10 - Çıktıyı kodla karşılaştırın

Şekil 4.17'de sınanmış çözümün tarayıcı çıktısı görülür. Her başlığı, boş yer sayısını ve karar etiketini modelin döndürdüğü değerle eşleştirin. Tarayıcı ekranındaki İngilizce `open` ve `full` etiketleri açık ve dolu durumlarını gösterir. Console ve sınama çıktısına da bakın.

<!-- media:week-04-browser-output -->

## Adım 11 - Kanıtı depoya kaydedin

`git status` ve `git diff` ile dosyaları inceleyin. Modelin davranışını anlatan bir commit ile yalnızca amaçlanan laboratuvar değişikliklerini kaydedin. Tablo 4.14'teki her satır için bir gözlem notu hazırlayın.

**Tablo 4.14 - Laboratuvarı tamamlama kaydı**

| Denetim | Beklenen kanıt |
|---|---|
| Depo kökü ve giriş noktası | `package.json` görülür, terminal ve tarayıcı kanıtı ayrıdır |
| Model ve sınırlar | Olağan, sınır ve geçersiz veri durumlarında beklenen sonuç |
| Tarayıcı ve Console | Üç özet görünür, yakalanmamış hata yoktur |
| Koleksiyon ve kimlik | Kaynak sıra korunur, grup dizileri ayrıdır |
| Kapanış | İç kayıt defteri yalnızca dönen işlemlerle yönetilir |
| Git | Amaçlanan değişiklikler izlenebilir bir commit ile kayıtlıdır |

## Temeller laboratuvarı 4 - Eşitlik sınırını elle izleyin

[Temeller laboratuvarını](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall/tree/main/labs/foundations-clinic) açın. Bir etkinlikte iki boş yer varsa 2 eşiğinde etkinlik görünür. Eşiği 3 yaptığınızda aynı etkinlik filtre dışında kalır. İki geçerli deneme arasındaki farkın `>=` karşılaştırmasından kaynaklandığını açıklayın.

## Yer isteği atölyesi - Dönüştürün, doğrulayın ve karar verin

### Adım 1 - Kaynak, komut ve çıktıyı bulun

Depo kökünde aşağıdaki komutları çalıştırın.

```powershell
npm run test:seat-check
npm run serve:seat-check
```

Sunucu çalışırken terminalde yazdırılan adreste `/tr.html` yolunu açın. Tarayıcı ve testler aynı `seat-check.js` işlevini kullanır. Atölyenin [dosyalarını](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall/tree/main/labs/week-04-seat-check) düzenleyicide açıp `cases.js`, `seat-check.js` ve `render.js` dosyalarının görevlerini ayırın.

### Adım 2 - Tarayıcıdaki kararları okuyun

Şekil 4.18'de sekiz farklı metin girdisi vardır. Orta sütun `Number(raw)` sonucunu, son sütun ise karar işlevinin sonucunu gösterir. Boş metin ile `"0"` sayıya çevrilince sıfır verebilir. Kurallarda hangi nedenle reddedildiklerini karşılaştırın.

<!-- media:seat-check-workshop -->

### Adım 3 - İşlem sırasını tek tek izleyin

Boşlukları kaldırın. Boş metin, izin verilen yazım, güvenli tamsayı, izin verilen aralık ve boş yer denetimlerini sırayla izleyin. `" 003 "` biçimindeki istek üçe çevrilip tam üç yerle kabul edilir. `"4"` geçerli biçimde ve aralıktadır, ancak kalan yer sayısı dört kişilik isteği karşılamaz. `"9007199254740993"` sınırı aşar. Orta sütunda görülen sayının özgün rakamları korumadığını belirtin.

### Adım 4 - Bir girdiyi değiştirin ve sınırı sınayın

`cases.js` dosyasındaki `available` değerini geçici olarak 4 yapın. `"4"` denemesinin kararını tahmin edip sayfayı yenileyin. `"1e0"` için yazım kuralının değişmediğini doğrulayın. Deneyden sonra başlangıç verisini geri koyun ve `npm run test:seat-check` çalıştırın.

## Döngüyü izleyin ve bir arama dizini kurun

Programı çalıştırmadan önce toplamı tahmin edin. Her turun başında toplam, dizini `i` değerinden küçük olan sayıları içerir. Şekil 4.19, son başarısız koşulu da iz üzerinde gösterir. Programı `loop-trace.mjs` adlı ayrı bir dosyaya kaydedin. Dosyanın bulunduğu dizinde `node loop-trace.mjs` komutunu çalıştırın.

```js
const seats = [2, 0, 5];
let total = 0;
for (let i = 0; i < seats.length; i += 1) {
  total += seats[i];
  console.log(`i=${i} total=${total}`);
}
```

Terminal çıktısı 2 dizininden sonra biter.

```text
i=0 total=2
i=1 total=2
i=2 total=7
```

<!-- figure:javascript-loop-trace -->

Ardından aynı değerleri sabit etkinlik kimliklerine bağlayın. Şekil 4.20, bir kez kurulan dizinin nasıl tekrar tekrar kullanıldığını gösterir. Örneği ayrı bir `catalog.mjs` dosyasına kaydedip `node catalog.mjs` komutuyla çalıştırın.

```js
const events = [
  { id: "studio", seats: 2 },
  { id: "concert", seats: 0 },
  { id: "garden", seats: 5 },
];
const byId = new Map();
for (const event of events) {
  if (byId.has(event.id)) {
    throw new Error(`Duplicate ID: ${event.id}`);
  }
  byId.set(event.id, event);
}
console.log(byId.get("garden")?.seats ?? "missing");
console.log(byId.get("concert")?.seats ?? "missing");
console.log(byId.get("missing")?.seats ?? "missing");
```

Çıktıyı sorgu sırasıyla okuyun. Üçüncü satırdaki `missing`, aranan
anahtarın bulunmadığını bildirir. İkinci satırdaki 0, kaydın bulunduğunu
ve kullanılabilir boş yer sayısının sıfır olduğunu gösterir.

```text
5
0
missing
```

<!-- figure:javascript-index-workflow -->

Dizin kayıtların başvurularını tutar. Bir kaydın `seats` değeri değiştiğinde güncel değer her iki yoldan da okunur. Dizideki bir kaydı tümüyle değiştirirseniz dizindeki başvuruyu da güncelleyin. `studio` kimliğini yinelemeyi deneyin. Yinelenen kimlik denetimi herhangi bir arama sonucu yazdırılmadan önce hata vermelidir. Uygulamanızda dizini yeniden kurma, iki yapıyı birlikte güncelleme veya tek bir yetkili koleksiyon kullanma seçeneklerinin hangisinin uygun olduğuna karar verin.

0.6. bölümdeki selamlama sayfasını yeniden açın. Şekil 4.21,
`hello-browser.js` başlığı değiştirdikten sonra alınmış bir tarayıcı
görüntüsüdür. Ekrandaki “The first browser program is running” başlığı,
“İlk tarayıcı programı çalışıyor” anlamına gelir. Yukarıdaki iki terminal
örneği sonucu `console.log()` ile yazdırır. Bu betik ise belge
arayüzünden görünür metni değiştirir. Değişikliği görmek için açık
sayfanın başlığıyla kaydedilmiş HTML'deki başlığı karşılaştırın.

<!-- media:week-04-hello-browser -->

## Durum atölyesi - Ortak veriyi, yinelemeyi ve baytları izleyin

`package.json` dosyasını içeren depo klasöründe bir terminal açın.
Aşağıdaki komutları sırayla çalıştırın. İlk komut durum ve etkinlik
planı sınamalarının sonucunu bildirir. İkinci komut sunucuyu başlatır ve
atölyenin adresini yazar. Terminal açık kalırken o adresi tarayıcıda
açın. Adresin sonuna `?lang=tr` ekleyerek Türkçe görünümü açabilirsiniz.

```powershell
npm run test:state-workshop
npm run serve:state-workshop
```

Düzenleyicide `labs/week-04-state/state.js` dosyasını açın.
Yayımlanan kaydın oda adı başlangıçta `Lab A` olur. Sığ kopya oda
adını `Lab C` yaptığında dört satırda ne göreceğinizi yazın.
Şekil 4.22, iki satırın neden ortak oda değerini, diğerlerinin neden
ayrı oda değerlerini gösterdiğini açıklar. Yalnızca yol kopyasına
atanan odayı değiştirip hangi satırın etkileneceğini tahmin edin.
Sınamaları yeniden çalıştırmadan önce başlangıç verisini geri yükleyin.

<!-- figure:javascript-state-identity -->

İkinci panelde ilk `yield` işlemine kadar hangi etkinliklerin
denetlendiğini izleyin. Sonuç alındıktan sonra döngünün hangi kimlikleri
atlayabildiğini işaretleyin. Her iki izin sonunda da `closed`
yazıldığını görün. Üçüncü panelde kopyanın neden `[1, 2]`, kaynak
tamponun neden `[0, 2]` ve okunan değerin neden 2 olduğunu açıklayın.
Şekil 4.23, üç deneyin sonucunu birlikte gösteren gerçek tarayıcı
çıktısıdır.

<!-- media:week-04-state-workshop -->

İkinci denemede `render.js` dosyasını açıp ilk iki etkinliğin
boş yer değerlerini 0 yapın. Sayfayı yenilediğinizde her iki izin de
`hall` sonucunu üretmeden önce üç kaydı denetlemesi gerekir. Bir
tüketici sonucu alınca durur, diğeri üretici tamamlanana kadar
sıradaki öğeyi ister. İki izin de sonunda `closed` görünür.
Her değişiklikten önce tahmininizi yazın. Sonuç farklıysa ilk
beklenmeyen değeri kaydedin.

## Etkinlik planı atölyesi - Başlığı arayın ve etkinlik saatini gösterin

Bu sayfa durum atölyesiyle aynı yerel sunucuyu kullanır. Depo kökünde
`npm run test:state-workshop` ve ardından `npm run serve:state-workshop`
komutunu çalıştırın. Sunucu zaten açıksa yazdırdığı adresi kullanın.
Tarayıcıda `/schedule.html?lang=tr` yolunu açın. Hesaplar
`labs/week-04-state/schedule-model.js` dosyasındadır.
`schedule.js` ise örnek girdileri sağlar ve sonucu ekrana yazar.

Şekil 4.24, iki girdinin görünür sonuçlara dönüşmesindeki adımları
gösterir. Arama için anahtar hazırlanırken özgün başlığı bir kenara
yazın. Zaman damgası için gösterim saat dilimini seçmeden önce
saklanan anı yazın. Ardından sunum değiştiğinde bu değerlerden
hangilerinin korunduğunu belirleyin.

<!-- figure:javascript-schedule-flow -->

Tahminlerinizi Şekil 4.25 ile karşılaştırın. Sol panelde
`iletişim` sorgusu `İLETİŞİM Atölyesi` kaydını bulmalıdır.
`schedule.js` içinde sorguyu `ışık` yapın, kaydedin ve sayfayı
yenileyin. Sorgu Türkçe harf kuralıyla `Işık Laboratuvarı`
başlığını bulur. Sağ panelde önce yalnızca günü ve saati karşılaştırın.
İstanbul'daki gösterimde tarih 17 Aralık'a geçer. İki satır aynı anı
gösterir.

<!-- media:week-04-schedule-workshop -->

Sınama dosyasında 30 Şubat ve saat dilimi eksik olan girdileri bulun.
31 Nisan tarihini ve `+03:00` ile biten bir girdiyi de ekleyin.
İlk deneme takvim denetiminde, ikinci deneme bu atölyenin yazım
denetiminde durur. Sayfayı incelerken değiştirdiğiniz sorguyu geri
yükleyin ve sınamaları yeniden çalıştırın.

## İçe aktarma atölyesi - Etkinlik grubu doğrulama

Depo kökünde `npm run test:state-workshop` ve
`npm run serve:state-workshop` komutlarını çalıştırın. Sunucunun
yazdırdığı adreste `/import.html?lang=tr` yolunu açın. Şekil 4.26,
verinin içe aktarıcıdaki ilerleyişini gösterir. Aday listenin hangi
adımda güncel listenin yerini aldığını belirleyin.

<!-- figure:javascript-import-flow -->

Şekil 4.27'deki üç paneli soldan sağa okuyun. İlk grup
`0042` ve `garden` kimliklerini listeye alır. İkinci grup
ayrıştırma sırasında durur. Üçüncü grup geçerli JSON metni içerir,
ancak ikinci etkinliği geçersizdir. İlk kayıt olan `library`,
hata oluşana kadar kendi denetimlerinden geçmiştir. Başarısız
grubun altında hangi iki kimliğin gösterildiğini bulun ve
`library` kimliğinin neden görünmediğini açıklayın.

<!-- media:week-04-import-workshop -->

`labs/week-04-state/import.js` dosyasını açın. Son gruptaki
`seats: "4"` değerini `seats: 4` olarak değiştirin. Dosyayı
kaydedip sayfayı yenileyin. Çıktıya bakmadan önce yeni listeyi
tahmin edin. Ardından gruptaki iki etkinliğe aynı kimliği verin
ve hatanın hangi alanı gösterdiğini denetleyin. Gösterim girdilerini
geri yükleyip sınamaları yeniden çalıştırın.

## Derslik kodu atölyesi - Alanları yakalayın ve aramayı izleyin

Depo kökünde `npm run test:state-workshop` ve
`npm run serve:state-workshop` komutlarını çalıştırın. Sunucunun
yazdırdığı adreste `/rooms.html?lang=tr` yolunu açın. Şekil 4.28,
`EN-203` kodunun model içinde izlediği adımları gösterir. İlk
panelde kodu `EN-299` yapın. Ardından `Room EN-203` yazın ve
her iki örneğin hangi denetimde durduğunu açıklayın.

<!-- figure:javascript-room-pattern -->

Şekil 4.29, sayfanın ilk açılışını gösterir. Program notundaki
adayları kabul edilen dersliklerle karşılaştırın. `EN-299`
kodunun neden yalnızca aday listesinde göründüğünü bulun. Üçüncü
panelde her sınamanın öncesindeki ve sonrasındaki arama konumunu
yazın. `labs/week-04-state/room-model.js` dosyasını açın ve
`traceSearchPosition()` içindeki `g` bayrağı kaldırılırsa
sonucun ne olacağını tahmin edin.

<!-- media:week-04-room-workshop -->

Sınamaları yeniden çalıştırın ve üç arama konumunu denetleyen
örneği bulun. İzin verilen son numarayı içeren `SC-430` koduyla
bir örnek, `SC-431` koduyla da bir örnek ekleyin. Her iki girdi
derslik kodu desenine uyar. Sözleşmenin hangi kuralının bu iki
girdiyi ayırdığını açıklayın.

## Modül atölyesi - Güncel yer sayısını izleyin

Depo kökünde `npm run serve:state-workshop` komutunu çalıştırın.
Terminali açık bırakın. Terminalde yazan adresi tarayıcıda açıp
yolu `/module-workshop.html?lang=tr` olarak değiştirin. Canlı içe
aktarım ve başlangıç sayısı `2` gösterir. **Bir yer ayır** düğmesine
bir kez basın. Şekil 4.30, güncellenen bağlamanın iki okumasını ve
sayfa açılırken saklanan sayıyı gösterir.

<!-- figure:javascript-live-import -->

Şekil 4.31'de mavi panel `readSeatSummary()` ile
güncel sayıyı okur. Orta panelde `openingCount` değeri `2` kalır.

<!-- media:week-04-module-workshop -->

İkinci ve üçüncü tıklamanın sonucunu tahmin edin. İkinci tıklama
son yeri ayırır. Özet `remaining: 0` ve `full: true` değerlerini
gösterir. Üçüncü istek reddedilir ve sayı sıfırda kalır. Sayfayı
yenileyerek iki boş yere dönün. `labs/week-04-state/module-workshop.js`
dosyasında tıklama işlemini, `seat-pool.js` dosyasında kapasite
kuralını, `seat-summary.js` dosyasında ayrı okumayı bulun.
Depo kökünde açtığınız ikinci terminalde
`npm run test:state-workshop` komutunu çalıştırın. Atölye sınamaları
üç yer ayırma isteğini ve içe aktarılan ada atama hatasını denetler.

Bağlama hatasını görmek için giriş modülünün içe aktarımında
yalnızca `remaining` adını `available` yapın. Sayfayı yenileyip
Konsol'daki hatayı bulun. Kaynak modül `remaining` adını dışa
aktarır. Yükleyici `available` adını bağlayamadığı için giriş
modülü tıklama işleyicisini kuramaz. Değişikliği geri alın.
Çalışmanızı kaydetmeden önce sayfayı yenileyip başlangıç sayısını
doğrulayın.

## Program ağacı atölyesi - Çocukları ziyaret edin ve toplamları izleyin

Depo kökünde `npm run serve:state-workshop` komutunu çalıştırın.
Terminalde yazan adresi açın ve yolu `/tree-workshop.html?lang=tr`
olarak değiştirin. Toplamlara bakmadan önce Şekil 4.32'deki
ağacı izleyin. Önce her etkinliğin, sonra her grubun
döndürdüğü değeri yazın. Oklar gruptan, çağrının gittiği
çocuk düğümlere doğru ilerler.

<!-- figure:javascript-programme-tree -->

Hesabınızı Şekil 4.33'teki iki sonuçla karşılaştırın.
İki yöntem de beş yer bulur ve altı düğümün tamamını
ziyaret eder. Orkestranın boş yeri sıfırdır. Algoritma
etkinliğin kaydını okuyup bu sayıyı aldığı için orkestra
ziyaret sırasına girer.

<!-- media:week-04-tree-workshop -->

**Boş program** seçeneğini seçin. İki yöntem de yalnızca
Campus Hub düğümünü ziyaret eder ve toplamı sıfır gösterir.
`labs/week-04-state/programme-tree.js` dosyasını açıp Web
Atölyesi'nin `seats` değerini 2'den 4'e çıkarın. Yeni
toplamı tahmin edin. Dosyayı kaydedip sayfayı yenileyin
ve ziyaret sıralarını karşılaştırın. Yalnızca bir yaprak
düğümün katkısı değiştiği için iki toplam da 7 olur.
Çocuk dizilerinin sırası korunduğundan ziyaret sırası
aynı kalır. Değeri tekrar 2 yapın ve depo kökünde açtığınız
ikinci terminalde `npm run test:state-workshop` komutunu
çalıştırın. Sınamalardan biri 12.001 düğümlük bir zinciri
açık yığınla gezer.

## Bilet ücreti atölyesi - Okuyun, hesaplayın ve biçimlendirin

Depo kökünde `npm run serve:state-workshop` komutunu
çalıştırın. Terminalde yazan adresi açıp yolu
`/price-workshop.html?lang=tr` olarak değiştirin.
Şekil 4.34 tek biletin ücretini üç adımda izler. Tarayıcıdaki
toplamı okumadan önce liranın kuruşa dönüşümünü takip edin.

<!-- figure:javascript-price-flow -->

Şekil 4.35 sayfanın başlangıç değerlerini gösterir. İkili
kayan nokta örneğini, bilet hesabındaki tamsayı sonucunu
ve iki gösterim biçimini bulun. İkisi de aynı 5.985 kuruşu
gösterir.

<!-- media:week-04-price-workshop -->

Ücreti `0.1`, bilet sayısını `3` yapın. Birim ücret için
`10n`, toplam için `30n` bekleyin. Ücreti `0.01` yapıp
toplamın `3n` olduğunu doğrulayın. `19,95` veya `1.005`
girdiğinizde sayfa önceki sonucu temizler ve girdi hatası
verir. Gösterimde virgül kullanılsa da atölyede girişin
ondalık ayırıcısı noktadır. Ücreti `19.95` değerine
döndürün. Ayrı miktar kuralını görmek için bilet sayısını
`0` yapın. Sayıyı yeniden `3` olarak girin. Depo kökünde
açtığınız ikinci terminalde `npm run test:state-workshop`
komutunu çalıştırın. `labs/week-04-state/price-model.test.js`
dosyasındaki doğrulama ve biçimlendirme sınamalarını bulun.

## Kayıt defteri atölyesi - Yer ayırın ve kaydı inceleyin

Depo kökünde `npm run serve:state-workshop` komutunu
çalıştırın. Terminali açık bırakın. Terminalde yazan
adresi açın ve yolu `/ledger-workshop.html?lang=tr`
olarak değiştirin. Dört yerin biri doluyken, düğmeye
basmadan önce okuyucunun döndüreceği değeri tahmin edin.
Şekil 4.36'da açık yöntemi, özel alanları ve okuyucuyu
sırasıyla izleyin.

<!-- figure:javascript-ledger-flow -->

**İki yer ayır** düğmesine bir kez basın. Okuyucu artık
`1` döndürür. Şekil 4.37'de `Object.keys(ledger)`
sonucu boş listedir. Güncel veride üç, başlangıç
kaydında bir kayıt görünür. İki kaydı alan alan karşılaştırın.

<!-- media:week-04-ledger-workshop -->

**İki yer ayır** düğmesine yeniden basın. İstenen
miktar geçerlidir. Eldeki tek boş yer isteği
karşılayamadığı için istek reddedilir ve güncel
kayıt sayısı üçte kalır. **Bir yer ayır** düğmesine
basarak etkinliği doldurun. Okuyucu `0` döndürür.
Sayfayı yenilediğinizde bir başlangıç kaydı olan
yeni bir örnek oluşur.

`labs/week-04-state/registration-ledger.js` dosyasını
açın. Geçersiz miktarı ve geçerli olmasına rağmen
boş yer sayısını aşan isteği reddeden satırları bulun.
Depo kökünde açtığınız ikinci terminalde
`npm run test:state-workshop` komutunu çalıştırın.
Reddedilen istekten sonra kayıt sayısını denetleyen
sınamayı bulun. Yöntem boş yerleri denetlemeden önce
miktarı ekleseydi ne olacağını açıklayın.

## Etkinlik sıralama atölyesi - Boş yerlere göre sıralayın ve eşitliği çözün

Depo kökünde `npm run serve:state-workshop` komutunu
çalıştırın. Terminalde yazan adresi açın ve yolu
`/ranking-workshop.html?lang=tr` olarak değiştirin.
Etkinlik kimlikleri boş yer sayılarıyla birlikte görünür.
Son iki listeye bakmadan önce A ile B'nin her listede
nerede olacağını tahmin edin. Şekil 4.38, ikinci ölçütün
etkisini azalan boş yer sırasından ayrı görmek için
yalnızca eşit iki etkinliği gösterir.

<!-- figure:javascript-ranking-tie -->

Şekil 4.39 üç listenin tamamını gösterir. C, 10 boş
yerle iki sıralamada da baştadır. Boş yeri olmayan D
sondadır. Ortadaki iki konumu karşılaştırın.

<!-- media:week-04-ranking-workshop -->

**Girdi sırasını ters çevir** düğmesine basın. Soldaki
liste D, A, C, B olur. Artık kaynakta A, B'den önce
geldiği için ortadaki liste C, A, B, D sırasını alır.
Sağdaki liste A'yı zaten B'nin önüne koymuştur ve
C, A, B, D olarak kalır. İlk girdiye dönmek için
düğmeye tekrar basın. `labs/week-04-state/ranking-model.js`
dosyasını açın. Boş yerler farklıysa kimlik karşılaştırmasına
geçilmesini engelleyen erken dönüşü bulun. Depo kökünde
açtığınız ikinci terminalde `npm run test:state-workshop`
komutunu çalıştırın. Karşılaştırıcı sınamalarının tüm
sıralı listeye bakmadan önce neyi denetlediğini açıklayın.

## Eğitim listesi atölyesi - Kayıtları eşleştirin ve sırayı seçin

Depo kökünde `npm run serve:state-workshop` komutunu
çalıştırın. Terminalde yazan adresi açıp yolu
`/roster-workshop.html?lang=tr` olarak değiştirin.
Çıktıyı okumadan önce Şekil 4.40'ta katılabilecek
iki kişiyi ve iki fark işleminin sonuçlarını bulun.

<!-- figure:javascript-roster-overlap -->

Şekil 4.41, beş kayıt satırından oluşan girdiyi ve dört
üyeli kayıt kümesini gösterir. Orta paneldeki kesişimin
sırasıyla sağdaki katılım sırasını karşılaştırın.
İkisi de aynı iki kimliği içerir.

<!-- media:week-04-roster-workshop -->

**S-02 için eğitimi kaydet** düğmesine basın. Eğitimini
bekleyenler arasında yalnızca `S-05` kalır ve
`S-02` katılım listesine eklenir. Kaydı olmayan
eğitim katılımcısı `S-04` olarak kalır. Düğmeye
bastıktan sonra girdi kümeleri eşit büyüklüktedir
ve kesişim kayıt kümesinin sırasını izler. Katılım
listesi de kayıt sırasını kendi açık kuralıyla
belirler. İlk verilere dönmek için sayfayı yenileyin.
Depo kökünde açtığınız ikinci terminalde
`npm run test:state-workshop` komutunu çalıştırın.
`labs/week-04-state/roster-model.test.js` dosyasında
eğitimini bekleyen bir katılımcının listeye geçişini
denetleyen sınamayı ve eğitim listesi boşken çalışan
sınamayı bulun.

## Önizleme hatası atölyesi - Nedeni izleyin ve temizlemeyi doğrulayın

Depo kökünde `npm run serve:state-workshop` komutunu
çalıştırın. Terminalde yazan adresi açıp yolu
`/preview-workshop.html?lang=tr` olarak değiştirin.
Başlangıç durumu üç boş yerle başarıya ulaşır.
**Geçersiz kapasite (0)** seçeneğini seçip
**Önizleme oluştur** düğmesine basın. Şekil 4.42, iki
hata nesnesini ve işlem sonunda yapılan temizlemeyi izler.

<!-- figure:javascript-preview-cause -->

Şekil 4.43, başarısız isteğin sonucunu gösterir.
`PreviewError` ve asıl neden olan `RangeError`
adlarını bulun. Meşgul durumunun izini okuyup
önizleme düğmesine yeniden basılabildiğini doğrulayın.

<!-- media:week-04-preview-workshop -->

**Geçerli kapasite (4)** seçeneğini seçip önizlemeyi
tekrar çalıştırın. Sonuç yeniden üç boş yer gösterir
ve hata alanları temizlenir. Meşgul durumu her iki
çalıştırmada da `true → false` biçimindedir.
`labs/week-04-state/preview-model.js` dosyasını
açıp iki `catch` bloğunu izleyin. Depo kökünde
açtığınız ikinci terminalde `npm run test:state-workshop`
komutunu çalıştırın. `null` gönderen sınamayı bulun.
Argümanın yapısından kaynaklanan hata sınamaya
kadar iletilir ve iz kaydı temizlemeyi gösterir.

## Son kayıt sınırı atölyesi - Eşitlik hatasını yakalayın

Depo kökünde `npm run serve:state-workshop` komutunu
çalıştırın. Terminalde yazan adresi açıp yolu
`/deadline-workshop.html?lang=tr` olarak değiştirin.
Şekil 4.44'teki zaman doğrultusunu izleyin ve ilan
edilen kapanış kuralına göre üç kararı tahmin edin.
Tarayıcı ilk açılışta üç durumun da geçtiğini gösterir.

<!-- figure:javascript-deadline-boundary -->

**Hatalı kural (<=)** seçeneğini seçin. Şekil 4.45
hangi satırın kaldığını gösterir. Beklenen ve gözlenen
hücreleri okuyun. İki komşu satırın geçmeye devam ettiğini
doğrulayın.

<!-- media:week-04-deadline-workshop -->

Doğru karşılaştırmaya dönmek için **Bitiş anında kapanır (<)**
seçeneğini seçin. Depo kökünde açtığınız ikinci terminalde
`node --test labs/week-04-state/deadline-model.test.js`
komutunu çalıştırın. Çalıştırıcı üç adlandırılmış sınır
durumunu ve geçersiz zaman damgası sınamasını bildirir.
Sınama dosyasını açıp her satırın zaman damgasının
nerede hesaplandığını bulun. Bitiş anı sabit olduğu için
sınamalar yarın da aynı yanıtları üretir.

## Geri çağırım bağlaması atölyesi - Listeyi değiştirip aynı işlevi çalıştırın

Depo kökünde `npm run serve:state-workshop` komutunu
çalıştırın. Terminalde yazan adresi açıp yolu
`/handler-workshop.html?lang=tr` olarak değiştirin.
Geri çağırımlar oluşturulurken ilk etkinlik
Robotik Gecesi'ydi. Şekil 4.46'da kurulum döngüleri
bittikten sonra üç geri çağırımın eriştiği
bağlamaları izleyin.

<!-- figure:javascript-loop-closure -->

Başlangıçta `var` paneli 3 değerini okur ve etkinlik
bulamaz. Hem `let` paneli hem kimlik paneli Robotik
Gecesi'ni gösterir. **Etkinlik dizisini ters çevir**
düğmesine basın. Şekil 4.47, liste değiştikten sonra
aynı işlevlerin sonucunu gösterir. 0 dizinini
okuyan işlev Kampüs Orkestrası'nı bulur. `robotics`
kimliğini arayan işlev Robotik Gecesi'ni göstermeye
devam eder.

<!-- media:week-04-handler-workshop -->

**Her panelde ilk geri çağırımı çalıştır** düğmesine
bir kez daha basın. İşlevlerin yeniden çalışmasının
bağlamaları yeniden oluşturmadığını doğrulayın.
İlk sırayı geri almak için diziyi bir kez daha ters
çevirin. Depo kökünde açtığınız ikinci terminalde
`node --test labs/week-04-state/handler-model.test.js`
komutunu çalıştırın. Kimliği saklanan etkinliği
silen sınamayı bulun. Geri çağırım kimliği döndürdüğü
hâlde eşleşen kaydı bulamadığında sayfanın ne
göstereceğine karar verin.

## Boş yer önbelleği atölyesi - İkinci okumada hangi değerin kullanıldığını izleyin

Depo kökünde `npm run serve:state-workshop` komutunu çalıştırın ve
terminali açık bırakın. Terminalde yazan adresi tarayıcıda açıp yolu
`/cache-workshop.html?lang=tr` olarak değiştirin. Şekil 4.48'i
inceleyerek mevcut nesne değiştiğinde ve yerine yeni bir nesne
geldiğinde okuyucunun vereceği sonucu tahmin edin.

<!-- figure:javascript-seat-cache -->

1. Panellerin ilk durumuna bakın. Nesne 1'de sekiz yerin beşi doludur.
   İki panel de 3 boş yer gösterir. Okuyucu hesabı bir kez yapmıştır.
   **Yeniden oku** düğmesine basın. Hesaplama sayısı 1'de kalır.
2. **Aynı nesneye kayıt ekle** düğmesine basın. Kayıtlı kişi sayısı
   altıya çıkar, nesnenin kimliği değişmez. Şekil 4.49'da önbellekten
   okunan eski 3 değeri güncel 2 değerinin yanındadır. Okuyucu sayacı
   hâlâ 1'dir.
3. **Yeni nesneyle kayıt ekle** düğmesine basın. Nesne 2, yedi
   kayıt içerir. Bu nesnenin ilk okumasında önbellekte girdi bulunmaz.
   İki panel de 1 gösterir ve hesaplama sayısı 2 olur. Etkinlik kimliği
   yine `"robotics"` metnidir.
4. Bir kez daha **Aynı nesneye kayıt ekle** düğmesine basın. Etkinlik
   dolmuştur ama önbellekte 1 değeri durur. **Girdiyi sil ve yeniden oku**
   düğmesine basınca okuyucu 0 sonucunu hesaplar ve sayaç 3 olur.
   **Yeniden oku** düğmesine basın. Sonucun yine 0, sayacın yine 3
   olduğunu doğrulayın.
5. Depo kökünde açık ikinci bir terminalde
   `node --test labs/week-04-state/cache-model.test.js` komutunu çalıştırın.
   Üç sınama sıfırın yeniden kullanılmasını, farklı nesnelerin ayrı
   girdilere sahip olmasını ve değişiklikten sonra girdi silmeyi denetler.
   Sınama dosyasını açın. Okuyucu girdi varlığını okumadan dönen değerin
   doğru veya yanlış sayılmasına göre belirleseydi hangi doğrulamanın
   başarısız olacağını bulun.

<!-- media:week-04-cache-workshop -->

İlk sınamada, okuyucu önbellekteki değeri bir koşul olarak sınasa
bile iki okuma da 0 döndürür. Yalnızca dönen değerleri denetlemek
hatayı yakalamaya yetmez. Hesap iki kez yapıldığı için
`assert.equal(reader.computations, 1)` doğrulaması başarısız olur.

## Salon gruplama atölyesi - Adı, nesneyi ve kodu karşılaştırın

Depo kökünde `npm run serve:state-workshop` komutunu çalıştırın
ve sunucunun çalıştığı terminali açık bırakın. Terminalde yazan
adresi tarayıcıda açıp yolu `/grouping-workshop.html?lang=tr`
olarak değiştirin. Şekil 4.50, Web Atölyesi'ne salon nesnesinin
kopyası verildikten sonraki üç gruplamayı gösterir. Önce kopyalama
öncesinde kaç grup olacağını tahmin edin.

<!-- figure:javascript-room-grouping -->

1. Üç paneli okuyun. Salon adına göre **1**, salon nesnesine ve
   salon koduna göre **2** grup vardır. Son iki panelde Robotik
   Gecesi ile Web Atölyesi'ni `ENG-101` grubunda bulun.
2. **Web Atölyesi'nin salon nesnesini kopyala** düğmesine basın.
   Salon nesnesi panelinde `ENG-101 · kopya` adlı üçüncü bir grup
   oluşur. Şekil 4.51'de kod panelinin iki mühendislik etkinliğini
   birlikte göstermeyi sürdürdüğünü görün. Ad panelinde üç etkinlik
   de Lab 1 altında kalır.
3. **Ortak salon nesnesine dön** düğmesine basın. Ortadaki panel
   tekrar iki grup gösterir. Depo kökünde açık ikinci bir terminalde
   `node --test labs/week-04-state/grouping-model.test.js` çalıştırın.
   Beş sınama geçmelidir. Salon kopyasını sınayan bölümde, aynı alanlara
   sahip yeni bir nesnenin özgün `Map` grubunu neden bulamadığını
   gösteren doğrulamayı bulun.

<!-- media:week-04-grouping-workshop -->

Doğrulama, `byReference.get({ ...engineering })` çağrısının
`undefined` döndürmesini bekler. Her yayma ifadesi yeni bir nesne
üretir. Burada üretilen nesne ne özgün salonla ne de ikinci
mühendislik grubunda kullanılan kopyayla aynı kimliği taşır.
İki salon nesnesinin kodu aynı olduğu için `byCode["ENG-101"]`,
iki etkinliği de içeren grubu döndürür.

## Salon eşleme atölyesi - İki listede kodları eşleştirin

Depo kökünde `npm run serve:state-workshop` komutunu çalıştırın.
Sunucuyu açık bırakıp terminalde yazan adresi tarayıcıda açın.
Adresteki yolu `/lookup-workshop.html?lang=tr` olarak değiştirin.
Şekil 4.52'de her etkinlik için incelenen salon kayıtlarını sayın.
Salonu bulunamayan son etkinliği de sonuçta tutun.

<!-- figure:javascript-room-lookup -->

1. Başlangıçta Tasarım Atölyesi dahil dört satırı inceleyin.
   Şekil 4.53'te altı tarama karşılaştırması, iki `Map` girdisi
   ve dört dizin araması görülüyor. Robotik Gecesi ile Web
   Atölyesi aynı `ENG-101` salonuna bağlanır.
2. **ART-201'i ekle** düğmesine basın. Tasarım Atölyesi'nin
   salonu bulunur. Salon girdisi sayısı üç, karşılaştırma sayısı
   yedi olur. Etkinlik sayısı dört kaldığı için yine dört arama yapılır.
3. **Yinelenen salon kodunu dene** düğmesine basın. Sayaçların
   altındaki iletiye bakın. Yinelenen kod reddedilir ve dört
   satır da korunur. Şekil 4.53'teki duruma dönmek için
   **Salon listesini başa al** düğmesine basın.
4. Depo kökünde açık ikinci bir terminalde
   `node --test labs/week-04-state/lookup-model.test.js`
   komutunu çalıştırın. Beş sınama geçmelidir. Son salon eklenince
   dört etkinlik için de arama yeniden yapılır. Buna rağmen
   karşılaştırma sayısının neden yalnızca bir arttığını açıklayın.

<!-- media:week-04-lookup-workshop -->

Yalnızca `ART-201` araması daha ileri gider. Diğer üç arama önceki
eşleşmelerde durur ve sırasıyla bir, iki ve bir salonu inceler.
Son arama iki yerine üç salonu inceler. Toplam sayı
`1 + 2 + 1 + 3 = 7` olur.

## Saat değişimi atölyesi - Yerel saat ile geçen süreyi karşılaştırın

Depo kökünde `npm run serve:state-workshop` komutunu
çalıştırın. Sunucuyu açık bırakıp terminalde yazan adresi
tarayıcıda açın. Adresin yolunu `/transition-workshop.html?lang=tr`
olarak değiştirin. Şekil 4.54, yerel gösterimleri UTC zaman
çizelgesine bağlar. Hangi geçişte saatin atlandığını,
hangisinde tekrarlandığını belirleyin.

<!-- figure:javascript-clock-transition -->

1. Örnek listesindeki **Sonbaharda tekrarlanan saat** seçeneğine
   bakın. Şekil 4.55, UTC'de 05.30 ve 06.30'u gösterir.
   İki yerel okuma da 01.30'dur. UTC farkları `-04:00` ve
   `-05:00`, geçen süre 60 dakikadır.
2. **İlkbaharda atlanan saat** seçeneğini açın. Yerel saat
   01.59'dan 03.00'a geçerken bir dakika geçer. Aradaki
   herhangi bir anın New York'ta 02.30 olarak gösterilip
   gösterilemeyeceğini düşünün.
3. **İki takvim gününde saat 09.00** seçeneğini açın.
   Ardışık iki tarihte saat 09.00 görünür. Ekrandaki 1.380
   dakikayı 60'a bölerek 23 saati bulun.
4. Depo kökünde açık ikinci bir terminalde
   `node --test labs/week-04-state/transition-model.test.js`
   komutunu çalıştırın. Beş sınama geçmelidir. Aynı iki zaman
   anını iki farklı dilimde gösteren sınamayı bulun. Hangi
   sonucun aynı kaldığını açıklayın.

<!-- media:week-04-transition-workshop -->

İlkbahar geçişinde New York saati 02.30'u atlar. İki saat
dilimini karşılaştıran sınamada yerel gösterimler değişir,
geçen süre 60 dakika olarak kalır. Hesap kayıtlardaki
zaman anlarına dayanır.

## Etkinlik düzenleme atölyesi - Alanı koruyun, kaldırın veya değiştirin

Depo kökünde `npm run serve:state-workshop` komutunu
çalıştırıp sunucuyu açık bırakın. Terminalde yazan adresi
tarayıcıda açın ve yolu `/edit-workshop.html?lang=tr` olarak
değiştirin. Düzenleme göndermeden önce Şekil 4.56'ya bakın.
Önerilen her not değerinin mevcut metni nasıl etkileyeceğini
tahmin edin.

<!-- figure:javascript-event-edit -->

1. **İki alanı da gönderme** seçiliyken **Düzenlemeyi uygula**
   düğmesine basın. JSON metni `{}` olur. Etkinlikte hâlâ
   üç boş yer ve dizüstü bilgisayar notu görünür.
2. **Notu kaldır ve boş yeri sıfırla** seçeneğini açıp
   uygulayın. Şekil 4.57, eski kayıtla yeni kaydı yan yana
   gösterir. Güncel not `null`, boş yer sayısı 0'dır.
3. **Notu boş metin yap** seçeneğini açıp uygulayın. Not
   artık `""` görünür. Girdide `seats` anahtarı olmadığı
   için boş yer sayısı 0'da kalır.
4. **Etkinliği başa al** düğmesiyle notu ve üç boş yeri
   geri getirin. Ardından **Boş yer sayısını metin olarak gönder**
   seçeneğini açıp uygulayın. Sayfa boş yer hatasını gösterir.
   Önerilen not `null` olsa da dizüstü bilgisayar notu kalır.
5. Depo kökünde açık ikinci bir terminalde
   `node --test labs/week-04-state/edit-model.test.js`
   komutunu çalıştırın. Beş sınama geçmelidir. Geçerli bir
   not kaldırma talimatının, bir düzenlemenin parçası olarak
   neden reddedilebileceğini açıklayın.

<!-- media:week-04-edit-workshop -->

İşlev, yeni etkinliği döndürmeden önce iki aday değeri de
doğrular. Boş yer değeri geçersizse yeni etkinlik dönmez.
Sayfa güncel kaydı koruyup hatanın nedenini gösterir.
Düzenleyici önerdiği değişiklikleri düzelttikten sonra
yeniden deneyebilir.

## Başlık uzunluğu atölyesi - Karakter sınırlarını sayıp metni kesin

Depo kökünde `npm run serve:state-workshop` komutunu
çalıştırın. Sunucuyu açık bırakıp terminalde yazan adresi
tarayıcıda açın. Adresin yolunu `/length-workshop.html?lang=tr`
olarak değiştirin. Tarayıcıdaki sonucu okumadan önce
Şekil 4.58'den yararlanıp dört ölçümü tahmin edin.

<!-- figure:javascript-title-length -->

1. **Önizleme sınırı** 3 iken özgün başlığı inceleyin.
   Şekil 4.59'da 19 UTF-8 baytı, 10 UTF-16 kod birimi,
   7 kod noktası ve 4 grafem kümesi görünür. Grafem
   önizlemesi üç simgeyi bütün olarak korur. JSON gösteriminde
   kod birimi kesiminin bıraktığı yarım kod noktası görünür.
2. **Önizleme sınırı** kaydırıcısını 0'a getirin. İki
   önizleme de boşalır. Dört sayaç hâlâ özgün başlığı ölçer.
3. **Ayrışık café örneğini dene** düğmesine basın. Sınır
   4 olur. Grafem önizlemesinde aksan kalır, kod birimi
   kesiminin JSON karşılığı ise `"Cafe"` olur.
4. Metni tek kod noktalı é içeren `Café` ile değiştirin.
   Sınırı aynı tutun. Grafem sayısı 4 kalır. Son harfin
   gösterimi değiştiği için UTF-8 uzunluğu altı bayttan
   beş bayta iner.
5. Depo kökünde açık ikinci bir terminalde
   `node --test labs/week-04-state/length-model.test.js`
   komutunu çalıştırın. Beş sınama geçmelidir. Kesilen
   dizgenin, bir çiftin tek kalan kod birimini içerip
   içermediğini denetleyen doğrulamayı bulun.

<!-- media:week-04-length-workshop -->

Sınama iki önizleme için de `isWellFormed()` çağırır.
İlk üç kod birimiyle kesilen metin, bir vekil çiftinin
yalnızca ilk birimini içerdiği için sonuç `false` olur.
Grafem sınırından kesilen metinde sonuç `true` olur.

## Metin değiştirme atölyesi - Eşleşmeyi ve eklenen metni izleyin

Depo kökünde `npm run serve:state-workshop` komutunu
çalıştırıp terminali açık bırakın. Terminalde yazan
adresi tarayıcıda açın ve yolu
`/replacement-workshop.html?lang=tr` olarak değiştirin.
Panelleri okumadan önce Şekil 4.60'tan yararlanarak hangi
sonuçlarda `$&` yerine eşleşen metnin yazılacağını tahmin edin.

<!-- figure:javascript-text-replacement -->

1. Özgün tabelaya ve başlangıçtaki `[$&]` değerine bakın.
   Şekil 4.61, sırasıyla ilk `A.1` etiketini köşeli ayraçta,
   iki `A.1` etiketini köşeli ayraçta ve iki kez aynen
   yazılan `[$&]` metnini gösterir. Eşleşmelerin
   başlangıç konumlarını okuyun. İki değer 0 ve 6'dır.
2. **Yeni metin** alanına `West` yazın. Üç sonuç da
   aynı yeni etiketi kullanır. İlk sonuç yalnızca bir
   eşleşmeyi değiştirir.
3. **Aranan metin** alanını temizleyin. Üç sonuçta da
   özgün tabela görünür. Şimdi `AB1` yazın. Yalnızca
   son etiket değişir. Panellerin üstündeki özgün
   tabela aynı kalır.
4. Sağ paneldeki salon örneğini inceleyin. `SC-114`
   kodunun yakalama gruplarını yazın. `EN / 2 / 03`
   çıktısının son parçasında sıfırın neden kaldığını
   açıklayın. Depo kökünde açık ikinci bir terminalde
   `node --test labs/week-04-state/replacement-model.test.js`
   komutunu çalıştırın. Beş sınama geçmelidir.

<!-- media:week-04-replacement-workshop -->

`SC-114` için gruplar `SC`, `1` ve `14` olur.
`EN-203` için üçüncü grup `"03"` dizgesidir.
Geri çağırım bu dizgeyi olduğu gibi ekler. Sayıya
dönüşüm yapılmadığı için sıfır korunur.

## Modül sırası atölyesi - Erken çalışan okumayı bulun

Depo kökünde `npm run serve:state-workshop` komutunu
çalıştırın. Terminali açık bırakıp yazan adresi
tarayıcıda açın. Adresin yolunu
`/module-order-workshop.html?lang=tr` olarak
değiştirin. Şekil 4.62'de her oku içe aktaran
modülden bağımlılığına doğru izleyin.

<!-- figure:javascript-module-order -->

1. Hangi örneklerin boş yer sayısını göstereceğini
   tahmin edin. **Üç modül örneğini çalıştır** düğmesine
   basın. Şekil 4.63'te ilk panelde `ReferenceError`,
   diğer iki panelde 3 boş yer görünür.
2. `labs/week-04-state/module-order/` dizininde
   `eager-plan.js` ile `eager-summary.js` dosyalarını
   açın. Plan ilk değerini vermeden `capacity` okuyan
   ifadeyi bulun. `deferred-summary.js` dosyasındaki
   işlev gövdesiyle karşılaştırın.
3. `independent-summary.js` ve `capacity.js`
   dosyalarını açın. Tek bağımlılık okunu izleyip üst
   düzeydeki çıkarma işleminin neden çalıştığını açıklayın.
4. Depo kökünde açık ikinci bir terminalde
   `node --test labs/week-04-state/module-order.test.js`
   komutunu çalıştırın. Üç sınama geçmelidir. Beklenen
   çalışma zamanı hatasını boş yer sayısından ayıran
   doğrulamayı bulun.

<!-- media:week-04-module-order-workshop -->

İlk sınama, planın içe aktarımının `ReferenceError`
ile reddedildiğini denetler. İkinci sınama,
`buildPlan()` çağrısından önce değerlendirmenin
bitmesini bekler. Son sınama hesaplanmış dışa aktarımı
doğrudan okur. Çünkü kapasiteyi tutan dosya özetten
önce değerlendirilebilir.

# Alıştırmalar

## Temeller

### Alıştırma 1 - Değerlerin türleri

`typeof 42`, `typeof "42"`, `typeof null`, `Array.isArray([])` ve `typeof (() => 1)` sonuçlarını türleriyle yazın.

### Alıştırma 2 - Bağlama ve özellik

`const event = { capacity: 80 }` sonrasında `event.capacity = 90` ve `event = { capacity: 100 }` işlemlerini karşılaştırın.

### Alıştırma 3 - Karşılaştırma ve varsayılan

`0 === false`, `0 == false`, `"" || "Untitled"` ve `"" ?? "Untitled"` sonuçlarını açıklayın.

### Alıştırma 4 - Bir kararın izini sürme

0, 8 ve 18 boş yerde `eventStatus` sonucunu bulun.

## Uygulama

### Alıştırma 5 - Yüzde işlevi

Geçerli kayıt için yuvarlanmış doluluk yüzdesini döndüren `occupancyPercent(event)` yazın. Kapasite sıfırsa ne olur?

### Alıştırma 6 - Dizi işlem zinciri

15'ten fazla boş yeri olan öne çıkarılmış etkinliklerin başlıklarını kaynak diziyi değiştirmeden üretin.

### Alıştırma 7 - Kapsam hatası

İşlev içindeki `const remaining` dışarıda neden okunamaz?

### Alıştırma 8 - Paylaşılan nesne

İki ad aynı etkinliğe başvuruyor. Bir adla yapılan özelliğin değişimi diğerinden neden görünür?

## İleri düzey

### Alıştırma 9 - Sınır tablosu

Açık, tam 10, bir, sıfır, kapasiteyi aşan kayıt ve geçersiz sayı durumlarını sınayın.

### Alıştırma 10 - İki sayı neden birleşti?

Formdan gelen değerler toplandığında Console `"8062"` gösteriyor. Nasıl düzeltirsiniz?

### Alıştırma 11 - Döngü ile yöntem seçimi

Başlıkları yazdırma, teknoloji etkinliklerini seçme, özetler üretme ve ilk dolu kaydı bulma işlemleri için yöntem seçin.

### Alıştırma 12 - Sınama kapsamı

Tek olağan `seatsRemaining` sınamasını güçlendirin.

### Alıştırma 13 - Çalışma ortamını kanıtlama

Depo kökü dışında `dir package.json` dosya bulamıyor ve npm `ENOENT` veriyor. İlk üç adımınız nedir?

### Alıştırma 14 - Kaynak, komut ve çıktı

`console.log(2 + 3)`, `node labs/week-04/hello.js` ve `5` satırlarını sınıflandırın.

### Alıştırma 15 - Tarayıcı yüklemesi

HTML 200 ile geliyor, `hello-brower.js` ise 404 veriyor. Onarımı kanıtla açıklayın.

### Alıştırma 16 - Kapanış izi

`createRegistrationCounter(5)` iki kez çağrılıp `first` ve `second` elde ediliyor. `first()`, `first()` ve `second()` sonuçları nedir?

### Alıştırma 17 - Geçici ölü bölge

`console.log(category); const category = "arts";` neden hata verir?

### Alıştırma 18 - Yöntem alıcısı

`this.title` kullanan yöntemi değişkene alıp çağırınca hata oluyor. İki onarım verin.

### Alıştırma 19 - Prototip araması

`describe`, yalnızca prototipte varsa ne olur? Sonra nesneye aynı adı ekleyin.

### Alıştırma 20 - Koleksiyon seçimi

Sıralı takvim, tek kayıt, nesne kimliğiyle arama ve benzersiz kategori için yapı seçin.

### Alıştırma 21 - JSON sınırı

`JSON.parse('{"capacity":"80"}')` başarılı. Sonra hangi adımları denetlersiniz?

### Alıştırma 22 - Unicode uzunluğu

Kod birimi sayısı, kod noktası ve grafem kümesi hangi amaçlarla kullanılır?

### Alıştırma 23 - Modül grafiği

`index.js` ve `events.test.js` aynı `events.js` dosyasını içe aktarıyor. Okları çizin.

### Alıştırma 24 - Sıralama sırasında mutasyon

`events.sort(compare)` sonraki sınamada giriş sırasını değiştiriyor. Onarın.

### Alıştırma 25 - Konuyu doğru bölüme yerleştirme

Kapanış, `querySelector`, `fetch`, prototip, `addEventListener`, npm paketi seçimi, promise reddi ve TypeScript daraltmayı 4–7. oturumlara yerleştirin.

### Alıştırma 26 - Dört dosya

`hello.js`, `hello-browser.html`, `hello-browser.js` ve `index.html` için ortamı, başlatıcıyı ve çıktıyı verin.

### Alıştırma 27 - Dizinleri izleme

`[12, 18, 25]` için uzunluk, ilk dizin, son geçerli dizin ve `values[1]`, `values[3]` sonuçlarını verin.

### Alıştırma 28 - Sıralı kopya

Kaynak sıra korunurken başlığa göre görünümü nasıl sıralarsınız?

### Alıştırma 29 - Boş dizin veya undefined

`["a", , "c"]` ve `["a", undefined, "c"]` için 1 dizinini, `1 in array` ve `map` davranışını karşılaştırın.

### Alıştırma 30 - Dizi veri akışı

Üç etkinliğin ikisi öne çıkarılmışsa `filter` ve `map` aşamalarını izleyin.

### Alıştırma 31 - Döngü biçimleri

Değerleri dolaşma, dizinle yazdırma, koşul yanlışken deneme ve ilk denemeyi zorunlu kılma için bir biçim seçin.

### Alıştırma 32 - İki döngü hatası

`for (let index = 0; index <= events.length; index -= 1)` başlığını onarın.

### Alıştırma 33 - var kapsamı ve zamanlama

İşlev içinde bir if bloğunda bildirilen var status adını bloktan önce ve sonra okursanız ne olur?

### Alıştırma 34 - Giriş ve dönüş sözleşmesi

`eventMetrics(event, precision = 0)` bir nesnede boş yeri ve doluluk yüzdesini döndürsün.

### Alıştırma 35 - Çağrı biçimlerini sınıflandırma

`fn(x)`, `obj.fn(x)`, `new Model(x)`, `items.map(fn)`, `fn.call(obj, x)`, `fn.bind(obj)`, kendi içinden çağrılan `walk()` ve `(function () {})()` işlemlerini sınıflandırın.

### Alıştırma 36 - Dizi kimliği ve işlemleri

`["technology", "arts", "community"]` içinde arts değerini yerinde ve kopyada değiştirin. Sona ekleyip çıkarın, community değerini bulun ve sıralı kopya üretin.

### Alıştırma 37 - Yer isteği adımları

Üç yer varken boş metin, 0, boşluklu 003 ve 4 girdilerini dönüştürme ve karar sütunlarında izleyin.

### Alıştırma 38 - Kesinliği kaybolmuş tamsayı

`Number("9007199254740993")` sonrasında BigInt'e çevirmek neden veriyi geri getirmez?

### Alıştırma 39 - Farklı yazım kuralı

003 reddedilecek, 3 kabul edilecek. Hangi denetim ve sınamalar değişir?

### Alıştırma 40 - Döngü değişmezi

`[2, 0, 5]` dizisinde her turun başında toplamın neyi ifade ettiğini ve son başarısız denetimi yazın.

### Alıştırma 41 - Dizin güncellemesi

Bir etkinlik kaydını dizide yeni nesneyle değiştirdiniz. Önceki Map hangi değeri tutar?

### Alıştırma 42 - Karşılaştırıcıda eşitlik

İki etkinliğin kalan yeri eşitse sayısal karşılaştırıcı neden 0 döndürür? Sonucu girdiden bağımsız kılmanın yolu nedir?

### Alıştırma 43 - Sınama onarımı

Eşik 2, giriş 3 olan tek sınama `>=` yerine `>` yazıldığında geçmeye devam ediyor. Hangi girdiyi eklemelisiniz?

### Alıştırma 44 - Oda önerisini yayımlanan kayıttan ayırma

İki kişi aynı etkinliği düzenlemeye başlıyor. Biri diğer alanları
koruyarak oda adını değiştirecek. Hangi nesnelerin yeni olması gerekir?
Yayımlanan oda adının değişmediğini nasıl sınarsınız?

### Alıştırma 45 - Özellik tanımlayıcısını yorumlama

Denemede önce `true 2`, sonra `id` yazdırılır. `revision` kendi
özelliği olduğu hâlde listede neden görünmez? `Reflect.ownKeys(record)`
sonucunu tahmin edin.

### Alıştırma 46 - İsteğe bağlı yürütme ve kapanışı izleme

Üreteç atölyesinde üç etkinliğin de boş yerini sıfırlayın.
İki taramanın sonucunu ve izini tahmin edin. Ardından ilk değerlere
dönüp ilk sonuca ait izin neden `hall` kaydını atladığını, buna rağmen
neden `closed` ile bittiğini açıklayın.

### Alıştırma 47 - Aynı baytları iki sırada okuma

`[1, 2]` baytlarının büyük ve küçük uçlu düzende işaretsiz 16 bitlik
değerlerini bulun. `bytes.subarray(0, 1)` üzerinden sıfır yazıldığında
neyin değiştiğini ve önceki kopyanın neden etkilenmediğini açıklayın.

### Alıştırma 48 - Türkçe başlığı yazımını değiştirmeden bulma

Atölye kayıtlarında `ışık` arandığında sonucu tahmin edin.
`tr-TR` ile küçük harfe çevirmenin neden önemli olduğunu ve
dönen başlığın neden büyük harfle başladığını açıklayın.

### Alıştırma 49 - Zaman damgasının biçimini takvimden ayırma

`2026-04-31T10:00:00Z` ve `2026-04-30T13:00:00+03:00`
girdilerini atölyenin kabul kurallarına göre sınıflandırın.
Her girdinin hangi denetimde durduğunu ve nedenini belirtin.

### Alıştırma 50 - Bir anı iki saat üzerinden karşılaştırma

`2026-12-16T22:30:00Z` için UTC ve İstanbul'daki gün, saat ve
dakikayı tahmin edin. İki etkinliği zaman sırasına koymak için
hangi değeri kullanırsınız?

### Alıştırma 51 - Hatanın aşamasını belirleme

`{"version":1,"events":[}` ile `{"version":1,"events":{}}`
girdilerini karşılaştırın. Her girdi hangi denetimde durur ve
atölye hangi yolu gösterir?

### Alıştırma 52 - Başarısız aktarma sonrasında listeyi tahmin etme

Güncel listede `0042` ve `garden` vardır. Sonraki grupta
`library` kimlikli ilk etkinlik geçerlidir. İkincisi aynı kimliği
tekrar kullanır. Hatanın konumunu ve denemeden sonra görünen listeyi
belirtin.

### Alıştırma 53 - Dışa aktarmada anlamı koruma

`{ id: "0042", seats: 0, note: undefined }` nesnesinin JSON
metnini tahmin edin. Alıcı uygulama kimliği neden dizge olarak
saklamalıdır?

### Alıştırma 54 - Adlandırılan alanları okuyup etiketi koruma

`SC-105` için üç yakalama grubunun adlarını ve değerlerini
tahmin edin. Hangi değer ekranda dizge olarak kalmalıdır? Neden?

### Alıştırma 55 - Bir adayı kabul edilen derslikle karşılaştırma

Notta `EN-203 / XY-105 / SC-299` metni geçiyor. Hangi öğeler
arama sonucunda görünür? Kampüs kuralları uygulandığında
hangileri kabul edilir?

### Alıştırma 56 - Genel aramayı üç kez izleme

Aynı `/EN-203/g` nesnesi `"EN-203"` girdisinde üç kez
`test()` ile kullanılıyor. Her çağrının mantıksal sonucunu ve
sonraki `lastIndex` değerini tahmin edin.

### Alıştırma 57 - Saklanan değerle canlı içe aktarımı karşılaştırma

Modül atölyesini yeni bir sayfada açın. Bir yer ayrıldıktan sonra
canlı sayıyı, başlangıç sayısını ve özet nesnesini tahmin edin.
Hangi ifade bir kez değerlendirilir? Hangi ad başka bir modüldeki
değişiklikleri izler?

### Alıştırma 58 - Eksik adlı dışa aktarımı düzeltme

Tarayıcı `seat-pool.js` dosyasını alıyor, ancak Konsol dosyanın
`available` adlı dışa aktarımı sağlamadığını bildiriyor. Giriş
modülü yerel ad olarak `available` kullanacak biçimde içe aktarımı
düzeltin. Hata hangi aşamada oluştu? Dosya yolunun çalıştığını
hangi kanıt gösteriyor?

### Alıştırma 59 - Çağrı yığınını izleme

Kampüs programında Web Atölyesi ziyaret edilirken hangi
`countSeats` çağrıları etkindir? Web Atölyesi dönmeden önce
ve Mühendislik bu sonucu ekledikten sonra Mühendislik'in
ara toplamlarını yazın.

### Alıştırma 60 - Açık yığındaki sırayı değiştirme

Döngülü işlevin 0 dizininden başlayıp çocukları artan
dizin sırasıyla yığına eklediğini düşünün. Kökün hangi
çocuğu önce ziyaret edilir? Neden? Atölye ağacında toplam
yine beş olur mu?

### Alıştırma 61 - Derin bir girdi için gezinme yöntemi seçme

Geçerli bir program binlerce iç içe grup içerebilir.
Hangi uygulamayı seçersiniz? Gruplar başka gruplara geri
bağlanabiliyorsa girdinin hangi özelliğini ayrıca
denetlemeniz gerekir?

### Alıştırma 62 - Birimleri izleme

Tanesi `"2.5"` lira olan dört bilet için birim ücreti
ve toplamı kuruş cinsinden hesaplayın. Ayrıştırıcının
kesir kısmını hangi yönde tamamladığını ve iki rakamın
neyi temsil ettiğini açıklayın.

### Alıştırma 63 - Kalanı paylaştırma

100 kuruşu üç kişiye bölün. `BigInt` ile bölümü ve
kalanı tahmin edin. 100 kuruşun tamamını paylaştıran,
sonucu önceden belirlenebilir bir kural yazın.

### Alıştırma 64 - Ücreti programlar arasında iletme

Türk lirası cinsinden 5.985 kuruşluk teklif için bir
JSON kaydı verin. Alıcının kesin tamsayıyı nasıl elde
ettiğini ve tutarı hangi biçimden hareketle gösterdiğini
açıklayın.

### Alıştırma 65 - Değişmezi izleme

Bir defter dört kişilik kapasite ve bir kayıtla
başlıyor. Sırasıyla 2, 2 ve 1 kişilik isteklerin
sonucunu ve her birinden sonra kalan yer sayısını
tahmin edin. Hangi isteğin durumu neden değiştirmediğini
açıklayın.

### Alıştırma 66 - Alıcısından ayrılan yöntemi düzeltme

`const reserve = ledger.reserve` atamasından sonra
geri çağırım çalışıyor. `reserve(1)` çağrısı hata
üretiyor. Nedenini açıklayın. Geri çağırıma işlem
verirken alıcıyı koruyacak iki yol gösterin.

### Alıştırma 67 - Sınıf örneğinden veri aktarma

`Object.keys(ledger)` sonucu `[]` olur. Serileştirilecek
düz kaydı üreten ifadeyi yazın. Kaydın `registered`
özelliğine atama yapmak defteri değiştirir mi?

### Alıştırma 68 - İki sıralamayı tahmin etme

B, C, A, D girdisinde boş yer sayıları 2, 10, 2 ve 0'dır.
Boş yerlere göre azalan sıralamanın sonucunu yazın.
Kimlik ikinci ölçüt olduğunda elde edilen sonucu da
yazıp ortadaki iki konumu açıklayın.

### Alıştırma 69 - Hatalı karşılaştırıcıyı bulma

Bir çalışma arkadaşınız `toSorted()` yöntemine
`(a, b) => a.remaining > b.remaining` işlevini veriyor.
C, B ikilisi ve B, C ikilisi için işlev ne döndürür?
Hangi karşılaştırma kuralının bozulduğunu açıklayın.
Çok boş yeri olanı öne alan sayısal karşılaştırıcıyı yazın.

### Alıştırma 70 - Başka bir görünümün kaynak sırasını koruma

İki görünüm `const source = events` dizisini paylaşıyor.
İlki sıralı liste, ikincisi geliş sırasını gösterecek.
İlk görünüm için `sort()` veya `toSorted()` yöntemini
seçin. Sıralı görünüm daha sonra dönen dizideki bir
etkinlik nesnesini değiştirirse iki görünümün bundan
nasıl etkileneceğini açıklayın.

### Alıştırma 71 - Farkı iki yönde hesaplama

Kayıtlar `S-02, S-01, S-02, S-03`, eğitimi
tamamlayanlar `S-01, S-04` olsun. Benzersiz kayıt
kümesini, iki farkı ve kesişimi yazın. Eğitim
hatırlatması hangi listedeki kişilere gönderilmeli?

### Alıştırma 72 - Ekranda kayıt sırasını koruma

Kayıtlar kümeye `S-03, S-01, S-02`, eğitim
kayıtları `S-01, S-03` sırasıyla ekleniyor.
Kesişimin yinelenme sırasını tahmin edin. Kesişimin
üyelerini kayıt sırasıyla döndüren JavaScript
ifadesini yazın.

### Alıştırma 73 - Doğru üyelik anahtarını seçme

İki satırın nesne değerleri `{ id: "S-02" }` ve
`{ id: "S-02" }` olsun. Her yazım ayrı bir nesne
oluşturur. İki nesneyi içeren kümenin büyüklüğü nedir?
Benzersiz katılımcıları nasıl sayarsınız?

### Alıştırma 74 - İki hata adını açıklama

Önizleme kapasite değerini 0 olarak alıyor. Kayıt
defteri hangi hatayı, `preparePreview()` hangi
hatayı fırlatır? Çağıran kod ilk hata iletisini
nasıl bulabilir?

### Alıştırma 75 - Beklenmeyen hatayı izleme

`attemptPreview(null, setBusy)` çağrısının sonucunu
tahmin edin. `ok: false` içeren bir kayıt döner mi?
Geri çağırım hangi sırayla çalışır?

### Alıştırma 76 - Bekleyen sonucu koruma

Bir çalışma arkadaşınız `finally` bloğunda
`setBusy(false)` satırının altına `return false`
ekliyor. Önizleme başarıyla oluşturulduktan sonra
çağıran kod ne alır? Nedenini açıklayın ve başarı
sonucunu koruyan sürümü yazın.

### Alıştırma 77 - Üç zaman değerini sınıflandırma

İlan edilen kurala göre bitiş anında kayıt kapanmıştır.
`now = deadline - 1`, `now = deadline` ve
`now = deadline + 1` için sonuçları tahmin edin.
Hatalı bir `<=` karşılaştırmasını hangi durum yakalar?

### Alıştırma 78 - Zamana bağlı sınamayı sabitleme

Bir sınama `canRegisterAt(Date.now(), deadline)`
çağrısını yapıp `true` bekliyor. Sabah geçiyor,
kayıt kapandıktan sonra kalıyor. Bilgisayarın saatine
bağlanmadan açık olan tarafı sınayacak çağrıyı yazın.

### Alıştırma 79 - Reddedilen isteği geçersiz girdiden ayırma

`false` döndüren bir argüman çifti ve `RangeError`
üreten başka bir çift seçin. Arayüzde bu iki
sonuca neden farklı yanıtlar verilmesi gerektiğini
açıklayın.

### Alıştırma 80 - Paylaşılan döngü bağlamasını izleme

Bir işlev `for (var index = 0; index < 3; index += 1)`
döngüsünü kullanıyor ve her yinelemede
`() => index` işlevini saklıyor. Döngü bittikten
sonra üç işlevin de çağrıldığını düşünün.
Sonuçları tahmin edin ve kaç bağlama okuduklarını açıklayın.

### Alıştırma 81 - Konumla kimliği ayırma

İlk etkinlik `robotics`, son etkinlik `music` olsun.
Sayfa bir geri çağırımda 0 dizinini, bir diğerinde
`robotics` kimliğini saklıyor. Dizi yerinde ters
çevrilince her biri hangi etkinliği seçer?
Robotik Gecesi silinirse kimlik geri çağırımı
ne döndürür?

### Alıştırma 82 - Davranışı belirleyen bildirimi bulma

`for (let i = 0; i < 3; i += 1)` ile
`let i; for (i = 0; i < 3; i += 1)` yazımlarını
karşılaştırın. İki döngü gövdesi de `() => i`
işlevini saklıyor. Döngülerden sonra sonuçları
yazıp farkın nedenini açıklayın.

### Alıştırma 83 - Okumaları ve hesaplamaları sayın

Yeni bir okuyucu ve `const event = { capacity: 8, registered: 5 }`
ile başlayın. Nesneyi iki kez okuyun, `event.registered = 6` atamasını
yapın ve bir kez daha okuyun. Önbellekteki girdiyi silip nesneyi iki
kez daha okuyun. Beş sonucu sırayla yazın. Her okumanın ardından
`reader.computations` değerini ve önbellekte girdi bulunup
bulunmadığını belirtin.

### Alıştırma 84 - Güncelleme sırasında nesne kimliğini izleyin

Kapasitesi sekiz ve kayıtlı kişi sayısı beş olan `event` nesnesini
bir kez okuyun. `const next = { ...event, registered: 6 }` ile
yeni bir kayıt oluşturup `next` nesnesini iki kez okuyun. Her çağrıda
hangi değer döner? `event` nesnesini yeniden okuyun. İlk nesnenin
anahtarı hangi sonucu verir? Bir geri çağırım hangi durumda bu
sonucu göstermeyi sürdürür?

### Alıştırma 85 - Hesabın bütün girdilerini anahtara yansıtın

`countSeats(event, includeReserved)` işlevi, ayrılan koltukların
sayıma katılıp katılmayacağını bir mantıksal değerle belirliyor.
Geliştirici önbellekte yalnızca etkinlik nesnesini anahtar olarak kullanıyor.
Hatayı ortaya çıkaracak bir çağrı sırası yazın ve önbelleği yeniden
tasarlayın. Kayıt alanları yerinde değiştirilirse hangi güncellemelerde
girdilerin silinmesi gerektiğini açıklayın.

### Alıştırma 86 - Dönüşümden sonra hangi anahtarların kaldığını bulun

`[1, "1", 2]` dizisini, her öğeyi olduğu gibi döndüren bir
işlevle gruplayın. `Object.groupBy()` ve `Map.groupBy()`
sonuçlarındaki grupları yazın. İki sonuçta da toplam öğe sayısının
neden aynı olduğunu açıklayın.

### Alıştırma 87 - Etkinlik taşındığında grupları yeniden oluşturun

Atölyedeki üç etkinliği salon koduna göre gruplayın. Ardından
Web Atölyesi'nin `room` özelliğini yerinde güncelleyip fen
binasındaki salona bağlayın. Eski mühendislik grubunda hangi
nesneler kalır? Gruplamayı yeniden yaptığınızda iki salonda
hangi etkinlikler hangi sırayla görünür?

### Alıştırma 88 - Gruplardan özet çıkarın

Atölyedeki etkinliklerin `registered` değerleri girdi
sırasıyla 5, 7 ve 4 olsun. Salon koduna göre gruplayın. Her salon
için kodu, etkinlik sayısını ve toplam kayıt sayısını içeren bir
kayıt döndüren işlev yazın. İki çıktı kaydını ve boş çizelge
için işlevin ne döndüreceğini belirtin.

### Alıştırma 89 - Etkinliklerin girdi sırasını koruyun

Etkinlik kodları sırasıyla `ENG-101`, `SCI-101`, `ENG-101` ve
`ART-201`. Salon listesinde yalnızca `ENG-101` ve `SCI-101`
var. Her etkinliğin hangi salonla eşleşeceğini ve yalnızca
salonu kesinleşmiş etkinlikler tutulursa hangi satırların kalacağını yazın.

### Alıştırma 90 - İki tür tekrarı ayırt edin

İki etkinlik `ENG-101` salonunu kullanıyor. Salon listesinde de
aynı kodu taşıyan iki farklı kayıt var. Hangi tekrar geçerli?
`find()` çağrısının hangi kaydı döndürdüğünü ve koşulsuz
`set()` ile oluşturulan `Map`'in hangisini sakladığını açıklayın.
Güvenilir bir dizin için kural belirleyin.

### Alıştırma 91 - Ölçmeden önce işlem sayısını hesaplayın

30 etkinliğin tamamı, 12 farklı salonun yer aldığı listede
bulunmayan bir koda başvuruyor. Tarama karşılaştırmalarını,
`Map` girdilerini ve aramalarını sayın. İşlem sayılarının
tek başına hangi yaklaşımın daha hızlı olduğunu neden
göstermediğini açıklayın.

### Alıştırma 92 - Aynı görünen iki saati ayırt edin

New York'ta 1 Kasım 2026 günü bir varış `05:30Z`, ikincisi
`06:30Z` olarak kaydediliyor. İki yerel saat de 01.30.
Her varışın UTC farkını bulun, hangisinin önce geldiğini
belirleyin ve aradaki süreyi dakika olarak hesaplayın.

### Alıştırma 93 - Yarının ne anlama geldiğini belirleyin

Bir etkinlik 7 Mart 2026 günü New York'ta saat 09.00'da
başlıyor. 8 Mart'ta aynı yerel saatin UTC karşılığını bulun.
Bir iş ilk etkinlikten tam 24 saat sonra çalışacaksa
yerel saat kaç olur?

### Alıştırma 94 - Atlanan bir saat için form kuralı belirleyin

Bir öğrenci New York'taki etkinlik için 8 Mart 2026 günü
02.30'u giriyor. Form mevcut olmayan saatleri reddederse
sonucu açıklayın. Randevuyu boşluğun uzunluğu kadar ileri
alan kuralla karşılaştırın. Her kuraldan sonra formun
ne göstermesi gerektiğini belirtin.

### Alıştırma 95 - Üç düzenlemenin sonucunu sırayla bulun

Üç boş yer ve `"Dizüstü bilgisayar getirin."` notuyla
başlayın. Sırasıyla `{"seats":0}`, `{"note":null}` ve
`{"note":""}` düzenlemelerini uygulayın. Her adımdan
sonra iki alanın değerini yazın. Son iki adımda boş yer
sayısının neden sıfır kaldığını açıklayın.

### Alıştırma 96 - Varsayılan değer işlemlerindeki iki hatayı bulun

Geliştirici `edit.seats || current.seats` ve
`edit.note ?? current.note` ifadelerini kullanıyor.
Mevcut kayıtta üç boş yer ve dizüstü bilgisayar notu var.
`{"seats":0,"note":null}` girdisiyle iki ifade hangi
sonucu üretir? Gönderilen alanları değerleriyle birlikte
koruyacak biçimde iki seçimi yeniden yazın.

### Alıştırma 97 - Gönderilen metindeki değeri izleyin

`JSON.stringify({note: undefined, seats: 0})` ve
`JSON.stringify({note: null, seats: 0})` ifadelerini
çalıştırın. İki metni ve özgün kayda etkilerini yazın.
Alıcı koda doğrudan `{"note":undefined}` metni
verilirse ne olacağını açıklayın.

### Alıştırma 98 - Aksanın uzunluğunu hesaplayın

`"Caf\u00E9"` ile `"Cafe\u0301"` dizgelerini
karşılaştırın. İkisinin de UTF-8 bayt, UTF-16 kod
birimi, Unicode kod noktası ve grafem kümesi sayısını
yazın. Sayılar farklı olsa da metinlerin neden aynı
görünebildiğini açıklayın.

### Alıştırma 99 - Üçüncü kod birimini bulun

Atölyedeki başlığın ilk üç UTF-16 kod birimi nedir?
`slice(0, 3)` neden bir çiftin yalnızca ilk birimini
bırakır? Üç grafemlik kesimin aldığı grafemleri yazın.

### Alıştırma 100 - Tek başlığa iki ayrı sınır koyun

Kart üç grafemlik bir önizleme kullanıyor. Depolama hizmeti
başlık alanında en fazla 12 UTF-8 baytı kabul ediyor.
Atölyedeki ilk üç grafem, önizleme ayrı bir alana kaydedilirse
bu bayt sınırına sığar mı? Her iki kuralı nasıl denetleyeceğinizi
açıklayın.

### Alıştırma 101 - İlk, tüm ve aynen değiştirme sonuçlarını bulun

`"A.1 | A.1 | AB1"` ile başlayın. `"A.1"` değerini
arayın ve yeni metin olarak `"[$&]"` kullanın. Metin
alan `replace()`, metin alan `replaceAll()` ve
bu değeri döndüren bir geri çağırımla `replaceAll()`
sonuçlarını yazın. `AB1` etiketinin neden değişmediğini
açıklayın.

### Alıştırma 102 - Geri çağırımın aldığı başlangıç konumunu izleyin

`"AB1 | A.1 | A.1".replaceAll("A.1", callback)`
çağrısında geri çağırım her eşleşmenin konumunu bir
dizge olarak döndürüyor. İki konumu ve son metni
tahmin edin. İlk değiştirme, ikinci eşleşme için
işleve verilen konumu etkiler mi?

### Alıştırma 103 - Biçimlendirme sırasında oda değerini koruyun

`formatRoomLabels("EN-203 then SC-114")` çıktısını
yazın. Geri çağırımda `Number(room)` kullanmak ilk
oda çıktısını neden değiştirir? Aynı desenden `g`
bayrağı çıkarılıp `replaceAll()` kullanılırsa ne olur?

### Alıştırma 104 - İlk geçersiz okumayı bulun

`eager-plan.js` ile başlayın. İzlenen içe aktarımı
ve bağımlı dosyanın okumaya çalıştığı bağlamayı
yazın. Dışa aktarımın bağlama aşamasında bulunmasına
karşın değerlendirme hatasının neden oluşabildiğini açıklayın.

### Alıştırma 105 - Ertelenen hesabın ne zaman çalıştığını inceleyin

Sayfa içe aktarımdan sonra `buildPlan()` çağırdığında
ikinci örnek 3 döndürür. `deferred-summary.js`
dosyasının üst düzeyine
`export const early = readRemaining();` eklenirse
planın içe aktarımı nasıl sonuçlanır? Çağrının ne
zaman çalıştığını açıklayın.

### Alıştırma 106 - Değerin sahibine giden okları çizin

Sayfa ve özeti kapasiteye ihtiyaç duyuyor. Değeri
`capacity.js` dosyası tuttuğunda iki modülün
içe aktarım oklarını çizin. Ardından özetin
kapasiteyi işlev bağımsız değişkeni olarak aldığı
bir düzeni tarif edin.

# Gerekçeli yanıtlar

## Yanıt 1

Sırayla `"number"`, `"string"`, `"object"`, `true` ve `"function"` elde edilir. `typeof` dizge sonucu verir. `Array.isArray` sonucu bir Boole değeridir. `null` değerindeki tarihsel etiket için açık eşitlik gerekir.

## Yanıt 2

İlk atama aynı nesnenin özelliğini değiştirir. İkincisi `const` bağlamasına başka bir nesne yazmaya çalıştığı için hata oluşturur.

## Yanıt 3

Sonuçlar sırasıyla `false`, `true`, `"Untitled"` ve `""` olur. Gevşek eşitlik karşılaştırma sırasında dönüştürür. `||` boş dizgeyi yanlış kabul eder. `??` boş dizgeyi korur.

## Yanıt 4

0 için ilk dal `full` döndürür. 8, 1–10 aralığındadır ve `almost full` döner. 18 için `open` döner.

## Yanıt 5

Nesne ve alan türlerini doğrulayın. Kapasite pozitif tamsayı, kayıt sayısı negatif olmayan tamsayı olmalıdır. Sonuç `Math.round(event.registered / event.capacity * 100)` olur. Kapasitenin 0 olması bu hesap sözleşmesinde geçersiz aralıktır. Yanlış tür için `TypeError`, sayısal aralık ihlali için `RangeError` seçilebilir.

## Yanıt 6

`events.filter(e => e.featured && seatsRemaining(e) > 15).map(e => e.title)` önce kayıtları seçer, sonra başlıkları döndürür. Deneme verisinde Robotics night ve Sustainable gardens kalır. Kaynak dizinin sırası ve üyeliği değişmez.

## Yanıt 7

Ad yerel kapsamdadır. İşlevden `return remaining` ile değeri döndürüp çağrının sonucunu dışarıda ayrı bir ada bağlayın.

## Yanıt 8

Her iki bağlama aynı nesneyi gösterir. `const updated = { ...event, capacity: 90 }` yeni bir dış nesne üretir. İçteki nesneler ayrıca kopyalanmadığı sürece paylaşılır.

## Yanıt 9

18 açık, 10 ve 1 dolmak üzere, 0 dolu olur. Kapasiteyi aşan geçerli sayılar için kalan sayı 0'a sınırlandırılır. Geçersiz bir sayısal değer hata üretmelidir.

## Yanıt 10

`"80"` ve `"62"` dizgedir. `+` bu değerleri birleştirmiştir. Metinlerin boş veya hatalı olup olmadığını denetleyip sayıya çevirin. Kalanı hesaplayacaksanız doğrulanan sayılardan kayıt sayısını çıkarın. 18 beklenir.

## Yanıt 11

Sırayla `for...of`, `filter`, `map`, `find` uygundur. Yazdırma yan etki, filtre bir alt koleksiyon, dönüşüm her öğeye karşılık gelen yeni değer, arama ise ilk eşleşme ister.

## Yanıt 12

Olağan bir kayıtla birlikte tam kapasite, kapasiteyi aşma, eksik alan ve geçersiz sayı verin. Sonuçları ve hata türlerini ayrı beklentilerle denetleyin.

## Yanıt 13

Doğru depo klasörünü bulun. Terminalde `cd` ile o klasöre gidip `dir package.json` çalıştırın. Sonra `npm run serve:week04` komutunu yeniden verin. İlk kanıt npm'in bildirime ulaşamadığını gösterir.

## Yanıt 14

İlk satır JavaScript kaynağı, ikinci satır kabuk komutu, üçüncü satır hesap çıktısıdır. Kabukta tek başına `5` yazmak önceki programı yeniden çalıştırmaz.

## Yanıt 15

Network panelindeki betik adında yazım hatası vardır. Belgenin `src` yolunu `hello-browser.js` ile eşleştirin. Yenilemeden sonra betik isteğinin başarılı olduğunu, Console iletisinin ve görünür sonucun oluştuğunu doğrulayın.

## Yanıt 16

6, 7 ve 6. İlk iki çağrı ilk üreticinin aynı bağlamasını artırır. İkinci işlev kendi ayrı başlangıç değeri olan 5'i saklar.

## Yanıt 17

Bağlama o kapsamda bulunur ama henüz başlatılmamıştır. Okuma `ReferenceError` oluşturur. `var` bağlaması erken aşamada `undefined` ile hazırlanabilir.

## Yanıt 18

Doğrudan çağrı eski alıcıyı taşımaz. `const read = event.read.bind(event)` alıcıyı korur. Alternatif olarak `readTitle(event)` işlevine kaydı açıkça verin.

## Yanıt 19

Doğrudan anahtar bulunmayınca prototipte aranır. Nesneye bir `describe` özelliği eklediğinizde ilk eşleşme bu özellik olur. Nesnenin kendi özelliği prototipteki aynı adı gölgeler.

## Yanıt 20

Sırayla Array, Object, Map, Set. Array sırayı, nesne alan adlarını, Map nesne anahtarıyla eşleştirmeyi, Set üyelik ve tekilliği sağlar.

## Yanıt 21

Metnin sözdizimi geçerlidir. `capacity` dizgedir. Beklenen nesnenin ve kendi alanlarının bulunduğunu, kapasitenin uygun sayısal tür ve aralıkta olduğunu denetleyin. Sözleşme izin veriyorsa dönüştürmeyi açık yapın.

## Yanıt 22

`.length` JavaScript'in UTF-16 birimlerini sayar. Dizgeyi yinelemek kod noktalarını verir. Kullanıcının tek karakter olarak gördüğü birleşimleri ayırmak için grafem bölümleme kullanılır.

## Yanıt 23

Her girişten `events.js` dosyasına bir bağımlılık oku çıkar. Böylece saf model hem arayüzden hem sınama dosyasından bağımsız kalır ve ikisi aynı kuralları kullanır.

## Yanıt 24

`const ordered = events.toSorted(compare)` yeni dış dizi verir. `sort` kaynak diziyi sıralar ve aynı diziyi döndürür. `toSorted` kaynak yapıyı korur, öğe nesnelerini paylaşabilir.

## Yanıt 25

Kapanış ve prototip 4. oturumda. Seçici ve dinleyici 5. oturumda. `fetch` ve promise reddi 6. oturumda. Paket seçimi ve tür daraltma 7. oturumda işlenir. Dil kuralları bu üst katmanların önkoşuludur.

## Yanıt 26

`hello.js` Node.js komutuyla terminalde çalışır. `hello-browser.html` gezinmeyle açılır ve tarayıcı betiğini yükler. `hello-browser.js` selamlama metnini değiştirir. `index.html` Campus Hub girişidir ve etkinlik modelini kullanan akışı gösterir.

## Yanıt 27

Uzunluk 3, ilk dizin 0, son dizin 2. Sonuçlar 18 ve `undefined`. `i < values.length` koşuluyla tam üç öğeye ulaşırsınız. `<=` ile geçersiz bir dördüncü okuma oluşur.

## Yanıt 28

`events.toSorted((a, b) => a.title.localeCompare(b.title))` ile yeni dizi üretin. Gözlemciler kaynak diziyi önceki sırada görür. Olay nesneleri ayrı ayrı kopyalanmamıştır.

## Yanıt 29

Her iki okuma da `undefined` verebilir. Olağan dizilerde ilkinde üyelik yanlış, ikincisinde doğrudur. `map` boşluğu atlar, açık değer için geri çağrıyı yürütür.

## Yanıt 30

`filter` en çok üç kayıt döndürebilir ve bu girdide iki kayıt verir. `map` iki başlık dizgesi verir. İki yöntem kaynak dizinin yapısını korur. `map` aynı nesneleri döndürürse onların başvuruları paylaşılır.

## Yanıt 31

Sırasıyla `for...of`, sayaçlı `for`, `while` ve `do...while`. Her tur değer, dizin ya da deneme durumunu ilerletir. Tekrarlanan denemeler için başarıya veya deneme sınırına ulaşınca çıkın.

## Yanıt 32

`index < events.length` ve `index += 1` kullanın. Ters yöndeki ilerleme koşulu sona erdirmeyebilir. Yalnızca ilerleme düzeltilseydi `events[events.length]` ilk geçersiz okuma olurdu.

## Yanıt 33

Başlatma atamasından önce `undefined` elde edilebilir. İşlev içinde blok bittikten sonra ad hâlâ erişilebilir. `let` ve `const` blok kapsamlıdır ve aynı kapsamda başlatmadan önce hata verir. Kod satırının taşındığını varsaymak yerine bağlamanın hazırlanmasını ve atamanın gerçekleştiği anı ayrı izleyin.

## Yanıt 34

Etkinliği, pozitif kapasiteyi ve desteklenen ondalık basamak aralığını doğrulayın. `remaining` değerini ve yuvarlanan `percentFull` değerini tek nesneyle döndürün. `const { remaining, percentFull } = eventMetrics(event, 1)` ile alın. Bir çağrıda ilk `return` yürütmeyi bitirir.

## Yanıt 35

Sırayla doğrudan, yöntem, kurucu, geri çağrılı, dolaylı, bağlı işlev oluşturma, özyinelemeli ve hemen çağrılan işlev. Yöntem alıcıyı noktadan önceki nesneden alır. `call` alıcıyı açık verir. `bind` yeni bir işlev üretir.

## Yanıt 36

`categories[1] = "culture"` kaynak nesneyi değiştirir. `categories.with(1, "culture")` yeni dizi döndürür. `push` yeni uzunluğu, `pop` çıkarılan değeri verir. `find` eşleşen değeri verir. `toSorted` yeni sıralı dizi döndürür.

## Yanıt 37

Dönüşüm 0, 0, 3 ve 4 verir. Boş metin ilk denetimde, 0 aralıkta reddedilir. 3 kabul edilir. 4 için boş yer yetmez. Çağıran önce `kind` alanından `not-enough` kararını okur, ardından `shortBy` alanının 1 olduğunu görür.

## Yanıt 38

İlk dönüşüm yuvarlanmış değeri üretmiştir. Sonraki dönüşüm o değeri kullanır. Kimliği hem programda hem JSON metninde dizge olarak taşıyın. Aritmetik gerekiyorsa doğrulanan dizgeden doğrudan BigInt oluşturun.

## Yanıt 39

Biçim denetiminde baştaki sıfır kuralını değiştirin. 003'ün artık biçim hatası verdiğini, 3'ün kabul edildiğini, geçerli 4 isteğinin hâlâ yer yetersizliğine ulaştığını sınayın. Boş yer hesabı aynı anlama gelir.

## Yanıt 40

Toplam, `i` değerinden önceki öğeleri içerir. İlk başta 0'dır. Tur sonlarında 2, 2 ve 7 olur. `i === 3` iken koşul yanlıştır, bu yüzden dördüncü öğe okunmaz.

## Yanıt 41

Map eski nesnenin başvurusunu tutar. Yeni kaydı aynı kimlikle dizine yazın ya da dizini yeniden kurun. Aynı kimliğin iki farklı kayda verilmesini hata olarak ele alın.

## Yanıt 42

0 karşılaştırıcının değerleri eşdeğer gördüğünü belirtir. Kararlı sıralama girdi sırasını korur. Girdiden bağımsız düzen için kimlik gibi sabit bir ikinci ölçüt ekleyip sınayın.

## Yanıt 43

Kalan yer tam 2 iken sonucun kabul olması gerekir. 1 için ret ve 3 için kabul ile birlikte 2 için kabulü sınayın. Eşitlik sınaması yanlış işleci yakalar.

## Yanıt 44

Yeni bir dış kayıt ve yeni bir oda nesnesi oluşturun. Dış ifadede
yayımlanan kaydın diğer alanlarını kopyalayıp oda alanına yeni nesneyi
verin. Düzenlenen kaydın ve odanın yayımlananlardan ayrı kimliğe sahip
olduğunu sınayın. Sonra taslak odanın adını yazın ve özgün adı ayrıca
doğrulayın. Yalnızca taslağı denetleyen sınama, kaynak da değişse geçer.

## Yanıt 45

`revision` varsayılan olarak `enumerable: false` ile tanımlanır.
Özellik kayda aittir ve doğrudan okunduğunda 2 verir. `Object.keys()`
nesnenin kendi sayılabilir dizge anahtarlarını döndürür.
`Reflect.ownKeys(record)`, sayılabilir olmayan kendi anahtarını da
gösterir. Bu örnekte sonuç `["id", "revision"]` olur.

## Yanıt 46

Tüm etkinlikler doluysa iki tüketici de `studio`, `garden` ve
`hall` kimliklerini bu sırayla denetler. İkisi de değer almaz.
Üreteç döngüsünü tamamladığı için iki iz de `closed` ile biter.
Özgün sayılara döndüğünüzde ilk tüketici `garden` değerini alır ve
`break` çalıştırır. Döngü yineleyiciyi kapatır ve başka bir etkinlik
denetlenmeden üretecin `finally` bloğu çalışır.

## Yanıt 47

Büyük uçlu sonuç `1 × 256 + 2 = 258` olur. Küçük uçlu sonuç
`2 × 256 + 1 = 513` olur. Alt dizi aynı belleğin görünümüdür.
Sıfır yazınca kaynak baytlar `[0, 2]` olur. Büyük uçlu bir okuma
artık 2 verir. Daha önce `slice()` ile bağımsız tampona kopyalanan
ilk bayt ise 1 olarak kalır.

## Yanıt 48

`Işık Laboratuvarı` bulunur. Türkçe küçük harf dönüşümü baştaki
`I` harfini `ı` yapar. Anahtarlar sorgudan ve başlıktan
türetilir. Filtre özgün kaydı döndürdüğü için kullanıcının gördüğü
başlık büyük harfle başlar.

## Yanıt 49

31 Nisan istenen biçime uyar, ancak takvim denetiminde durur.
Ayrıştırıcı tarihi Mayıs ayına aktarırsa `toISOString()` ile
geri dönüşüm farklı bir tarih üretir. İkinci girdi geçerli bir
saat farkı içerir ve bu gösterimi kabul eden bir sözleşmeyle
ayrıştırılabilir. Bu atölyede gerekli son ek `Z` olduğu için
biçim denetiminden geçmez.

## Yanıt 50

UTC gösterimi 16 Aralık saat 22.30'dur. İstanbul'da bu anda üç
saat eklenince gece yarısı geçilir. Yerel gösterim 17 Aralık
saat 01.30 olur. Etkinliklerin anlarını sayısal zaman damgaları
üzerinden karşılaştırın. Yerel ayar ve saat dilimi gösterimde kullanılır.

## Yanıt 51

İlk girdi ayrıştırılamaz çünkü dizi yanlış ayraçla kapanır. Atölye
kökü gösteren `$` yolunda bir sözdizimi hatası bildirir. İkinci
girdi başarılı biçimde ayrıştırılır ve `events` değeri bir nesne
olur. Sözleşme burada bir dizi beklediğinden bildirilen yol
`events` olur.

## Yanıt 52

Hata yolu `events[1].id` olur. Denetim, ikinci kayda geldiğinde
kimliğin yinelendiğini saptar. Aday listede o sırada bir etkinlik
vardır, ancak içe aktarıcı aday liste yerine hata bilgisi döndürür.
Çağıran kod `0042` ve `garden` kimliklerini göstermeyi sürdürür.

## Yanıt 53

Metin `{"id":"0042","seats":0}` olur. Kimlik dizgesi, baştaki
sıfırlar da dâhil olmak üzere kimliğin yazımını korur ve boş yer sayısı
sayısal 0 olarak kalır. `note` özelliği `undefined` değerine sahip
olduğu için yazılmaz.

## Yanıt 54

Yakalanan alanlar `building: "SC"`, `floor: "1"` ve
`room: "05"` olur. Kat değeri aralık denetimi için 1 sayısına
çevrilebilir. Yazılan kodun her iki rakamı da korunacaksa
derslik etiketi `05` dizgesi olarak kalmalıdır.

## Yanıt 55

Üç yazım da iki büyük harf, bir kısa çizgi ve üç rakam içerdiği
için taramada bulunur. Kampüs kurallarını yalnızca `EN-203`
karşılar. `XY` bina kümesinde yoktur ve `99` derslik numarası
30 sınırını aşar.

## Yanıt 56

İlk çağrı `true` döndürür ve `lastIndex` 6'ya ilerler.
İkinci çağrı 6. konumdan başlar, `false` döndürür ve konumu
0'a sıfırlar. Üçüncü çağrı 0. konumdan başlar, `true` döndürür
ve konum yeniden 6 olur. Bu sıra aynı desen nesnesinin yeniden
kullanılmasıyla oluşur.

## Yanıt 57

Sayfa `remaining` değerini `1`, `openingCount` değerini `2`
olarak okur. `readSeatSummary()` çağrısı
`{ remaining: 1, full: false }` döndürür. `reserveSeat()` yer
sayacının bağlamasını değiştirir ve iki içe aktarım da aynı
bağlamayı okur. `openingCount` ilk değerini bir kez alıp `2`
sayısını saklamıştır.

## Yanıt 58

Dosya yolu çözülmüş ve dosya tarayıcıya ulaşmıştır. Hata bağlama
aşamasındadır. Süslü parantezler adlı bir dışa aktarım ister.
Giriş modülü `available` adını kullanacaksa `import { available }`
yerine `import { remaining as available }` yazın. Kaynak
modüle dokunmadan giriş modülünde `available` adını kullanın.
Sayfayı yenileyin. Bir yer ayırmadan önce başlangıç sayısını,
ayırdıktan sonra güncellenen sayıyı doğrulayın.

## Yanıt 59

Etkin çağrılar yığının altından üstüne doğru Campus Hub,
Mühendislik ve Web Atölyesi'dir. Robotik Gecesi çağrısı
dönmüş ve Mühendislik 3 değerini toplamına eklemiştir.
Web Atölyesi 2 döndürünce Mühendislik'in toplamı 5 olur.
Campus Hub bu ara toplamı Mühendislik çağrısı tamamlandığında alır.

## Yanıt 60

Önce Mühendislik, sonra Sanat eklenir. `pop()` son
öğeyi çıkardığı için önce Sanat ziyaret edilir. Gezinme
yine her düğümü bir kez ziyaret eder. Tamsayı yer toplamı
`0 + 2 + 3 = 5` olarak kalır. Toplam aynı olsa da ziyaret
sırası değişir.

## Yanıt 61

Her iç içe düzeyde ek bir JavaScript çağrı çerçevesi
kullanmamak için açık yığını seçin. Bağlantılar üst
düğümlerden birine geri dönebiliyorsa girdide çevrim
olabilir. Açık yığın kullanıldığında bile çevrim döngünün
sürmesine yol açabilir. Önce ağaç sözleşmesini doğrulayın
veya ziyaret edilen düğümleri işaretleyen, ortak
etkinliklerin nasıl sayılacağını belirleyen graf kuralları
tanımlayın.

## Yanıt 62

`"5"` kesir kısmı sağdan sıfırla tamamlanır ve
`"50"`, yani 50 kuruş olur. Bilet başına hesap
`2n * 100n + 50n = 250n`, toplam ise
`250n * 4n = 1000n`, yani 10,00 liradır. Sıfırı
sola eklemek kesri beş kuruş olarak yorumlar ve
tutarı değiştirir.

## Yanıt 63

`100n / 3n` işlemi `33n`, `100n % 3n` işlemi
`1n` verir. Rezervasyon sırası gibi sabit bir
sıra kullanın. İlk kişiye 34 kuruş, sonraki iki
kişiye 33'er kuruş verin. Toplam 100 kuruştur.
Kalan da aynı para biriminde bir kuruştur.

## Yanıt 64

Bir veri sözleşmesi `{"currency":"TRY","totalMinor":"5985"}`
kaydını kullanabilir. Alıcı para birimini, alanın onluk
tamsayı yazımını ve aralığını doğrular. Sonra
`BigInt("5985")` çağrısını yapar. Yerel ayara göre
biçimlendirmek için lira cinsinden `"59.85"` dizgesini
oluşturur. Para birimi kodu tamsayının anlamını belirler.
Biçimlendirilmiş metin, kullanıcıya gösterilirken üretilir.

## Yanıt 65

İlk istek başarılıdır ve bir yer kalır. İkinci istek
`false` döndürür ve yine bir yer kalır. İstek boş
yer sayısını aştığında yöntem toplama yapmadan döner.
Son istek kabul edilir ve boş yer sıfıra düşer.
Kayıt sayısı 1'den 3'e çıkar, 3'te kalır ve 4'e ulaşır.

## Yanıt 66

Özellik okuması işlev değerini verir. Noktanın solundaki
nesne işlevle birlikte saklanmaz. Düz çağrıda, katı kipteki
bu yöntemin `this` değeri `undefined` olur.
`const reserve = ledger.reserve.bind(ledger)` yazıp
daha sonra `reserve(1)` çağrısını yapabilirsiniz.
Diğer yol `() => ledger.reserve(1)` ifadesini işlem
olarak iletmektir. Bağlanmış işlev alıcıyı sağlar.
Ok işlevi ise çağrıldığında normal bir yöntem çağrısı yapar.

## Yanıt 67

`const record = ledger.toRecord()` yazın ve kaydı
`JSON.stringify(record)` ile serileştirin. Yöntem
yeni bir nesne oluşturur ve sayıları o nesneye
kopyalar. `record.registered` ataması yalnızca
kaydın özelliğini değiştirir. Özel alanı, defterin
kendi yöntemleri günceller.

## Yanıt 68

Yalnızca boş yere göre sıra C, B, A, D olur. C'nin
10, D'nin 0 boş yeri vardır. B ile A'nın 2'şer yeri
olduğu için kararlılık B'yi A'dan önce bırakır.
İki ölçütle sıra C, A, B, D olur. Boş yer karşılaştırıcısı
eşit ikili için sıfır döndürür ve kimlik karşılaştırması
A'yı B'nin önüne alır.

## Yanıt 69

C, B için sonuç `true`, yani 1 olur. B, C için
sonuç `false`, yani 0 olur. Argümanların sırası
değiştiğinde işaretin tersine dönmesi gerekir.
Burada ikinci sonuç eşitlik bildirir.
`(a, b) => b.remaining - a.remaining` işlevini
kullanın. C, B için -8, B, C için 8 döndürür.
İki sonuç da C'yi B'nin önüne yerleştirir.

## Yanıt 70

İlk görünüm için `source.toSorted(compareBySeats)`
kullanın. Sonucun dizi sırası ayrıdır. Diğer görünüm
kayıtları geliş sırasıyla görmeye devam eder. İki
dizideki nesneler kendi kimliklerini korur. Sıralı dizide
bir etkinliği yerinde düzenlerseniz diğer görünüm de
güncel etkinliği gösterebilir. Değişiklik bir görünüme
özelse o görünüm için yeni bir kayıt oluşturun.

## Yanıt 71

Benzersiz kayıt kümesi `S-02, S-01, S-03` üyelerini
içerir. Kesişim `S-01` üyesinden oluşur. Kayıt
kümesinden eğitimi tamamlayanlar çıkarılınca
hatırlatma listesindeki `S-02, S-03` kalır.
Ters yöndeki farkta kaydı denetlenmesi gereken
`S-04` bulunur. İki satırda görülen `S-02`
kayıt kümesinde bir üyedir.

## Yanıt 72

İki üyeli eğitim kümesi küçük olduğundan kesişim
`S-01, S-03` sırasıyla yinelenir. Kesişim `eligible`
değişkenindeyse `[...registered].filter(id => eligible.has(id))`
ifadesi `["S-03", "S-01"]` döndürür. Filtre kayıt
sırasını izler ve her kimlik için üyeliğe bakar.

## Yanıt 73

Kümenin büyüklüğü ikidir. Küme, birbirinden ayrı iki
nesne referansı tutar. Kimlikleri doğruladıktan sonra
`new Set(rows.map(row => row.id))` yazın. İki satır
da aynı dizgeyi verdiği için yeni kümenin büyüklüğü birdir.

## Yanıt 74

Kapasite pozitif ve güvenli bir tamsayı olmalıdır.
Kayıt defteri bu koşul bozulduğunda `RangeError`
fırlatır. `preparePreview()` hatayı yakalar ve
asıl hatayı neden olarak taşıyan bir `PreviewError`
fırlatır. Önizleme hatasını yakalayan katman,
doğrulama iletisini `error.cause.message`,
işlemin bağlamını ise `error.message` ile okur.

## Yanıt 75

Önce `setBusy(true)` çalışır. `null` üzerinde
özellikleri ayrıştırma, içteki yapıcı denetiminden
önce `TypeError` üretir. Dıştaki `catch`, hatayı
`PreviewError` olarak tanımadığı için yeniden fırlatır.
Hata çağırana ulaşmadan önce `finally` bloğu
`setBusy(false)` çağrısını yapar. Çağırana bir
sonuç kaydı dönmez.

## Yanıt 76

Çağıran kod `false` alır. `finally` içindeki
dönüş, daha önce hazırlanmış dönüşün yerini alır.
Bloğu `finally { setBusy(false); }` olarak yazın.
Temizleme normal biçimde tamamlandığında çağıran
kod, `try` içinde hazırlanan başarı kaydını alır.

## Yanıt 77

Sonuçlar sırasıyla `true`, `false` ve `false`
olur. `<=` eşitliği kabul ettiği için yalnızca
ortadaki durum değişir. Komşu durumlar da kuralın
daha erken anı kabul edip daha geç anı reddettiğini
doğrular.

## Yanıt 78

`assert.equal(canRegisterAt(deadline - 1, deadline), true)`
yazın. Geçerli ve sabit bir bitiş anı seçin, sonra
ondan bir milisaniye önceki anı verin. Her çalıştırmada
girdi ile sınır arasındaki ilişki aynı kalır.

## Yanıt 79

Geçerli bir bitiş anıyla `canRegisterAt(deadline, deadline)`
çağrısı `false` döndürür. Kayıt o anda kapanmıştır.
`canRegisterAt(NaN, deadline)` çağrısı ise ilk argüman
kullanılamadığı için `RangeError` fırlatır. Sayfa ilk
durumda kaydın kapandığını bildirebilir. İkinci durumda
isteği gerçekten geç gelmiş gibi ele almak yerine
geçersiz zaman damgasının kaynağını araştırın.

## Yanıt 80

Sonuçlar 3, 3 ve 3'tür. İşlevlerin tamamı işlev
kapsamındaki aynı bağlamayı okur. Son artırma
değeri 3 yapınca döngüden çıkılır. Her işlev
çağrıldığında bağlamanın o anki değeri 3'tür.

## Yanıt 81

Dizi ters çevrildikten sonra dizin geri çağırımı
0 konumundaki güncel etkinliği, yani `music`
kaydını bulur. Kimlik geri çağırımı `robotics`
değerini arar ve aynı etkinliği yeni konumunda bulur.
Etkinlik silinmişse aramanın sonucu `undefined`
olur. Geri çağırımın döndürdüğü sonuç, aranan
kimliği taşımaya devam eder.

## Yanıt 82

İlk döngüde `let` başlıkta bildirilir ve her
yineleme ayrı bir bağlama alır. Saklanan işlevler
0, 1 ve 2 değerlerini okur. İkinci döngüden
önce tek bir `i` bildirilir. Döngü bu bağlamaya
atama yaptığı için döngü bittiğinde üç işlev
de 3 okur.

## Yanıt 83

İlk okumada girdi bulunmaz ve `8 - 5 = 3` hesaplanır. İkinci okuma
saklanan 3 değerini döndürür. `registered` alanı değişse de nesne
kimliği korunduğu için üçüncü okuma aynı girdiyi bulur ve yine 3 döndürür.
Girdi silindikten sonra dördüncü okuma `8 - 6 = 2` hesabını yapar.
Beşinci okuma önbellekten 2 alır. Sonuçlar `3, 3, 3, 2, 2`,
okumaların ardından sayaç değerleri `1, 1, 1, 2, 2` olur. Silme işlemi
bir boş yer hesabı yapmaz.

## Yanıt 84

`event` nesnesinin ilk okuması 3 döndürür. `next` nesnesinin ilk
okumasında girdi bulunamaz ve 2 hesaplanır. İkinci okuma önbellekten
2 alır. İlk nesnede hâlâ beş kayıt, önbellek girdisinde ise 3 değeri
vardır. Eski nesneye kapanış üzerinden erişen bir geri çağırım,
sayfadaki listeye yeni nesne yerleştirildikten sonra da eski girdiyi
okuyabilir. Geri çağırımın güncel değeri göstermesi gerekiyorsa
okuyucuyu çağırmadan önce etkinlik kimliğiyle güncel nesneyi bulun.

## Yanıt 85

Ayrılan yerler sayıma katılınca 5, dışarıda bırakılınca 3 sonucunu
veren bir etkinlik düşünün. Önce `true`, sonra `false` ile okuyun.
Yalnızca nesneyi anahtar yapan önbellek iki okumada da 5 döndürür.
Dışta `WeakMap` kullanarak her etkinlik nesnesini bir iç `Map` ile
eşleyin. İç koleksiyonda `true` anahtarına 5, `false` anahtarına 3
yazın. Kayıtlı kişi sayısı ya da ayrılan koltukların sayısı mevcut
nesnede değiştirilirse bir sonraki okumadan önce dış girdiyi silin.
Böylece iki sonuç da tek işlemle kaldırılır. Kurallar için ayrı
okuyucu kullanırsanız her iki okuyucudaki girdiyi silmeniz gerekir.

## Yanıt 86

Nesne sonucu `"1" → [1, "1"]` ve `"2" → [2]` gruplarını
içerir. İlk iki öğe aynı metin anahtarına dönüştürülür.
`Map` sonucu `1 → [1]`, `"1" → ["1"]` ve `2 → [2]`
gruplarını içerir. Anahtarların tür farkını korur. Her öğe
tek bir grubun sonuna eklendiği için iki sonuçta da üç öğe
bulunur.

## Yanıt 87

Eski mühendislik dizisi Robotik Gecesi ile Web Atölyesi'ni
içermeye devam eder. Dizi özgün etkinlik nesnesine başvurduğu
için Web Atölyesi'nin `room` alanı artık fen binasındaki salonu
gösterir. İlk gruplama güncellemeden önce yapılmıştır ve kendiliğinden
tekrarlanmaz. Yeniden grupladığınızda `ENG-101` grubunda Robotik
Gecesi kalır. `SCI-101` grubunda girdi sırası gereği önce Web
Atölyesi, ardından Optik Gösterimi yer alır.

## Yanıt 88

Her grubun dizi uzunluğu etkinlik sayısını verir. Kayıt sayısı
için `registered` alanlarını sıfırdan başlayarak toplayın.
Kod, sayısal alanların önceden doğrulandığını varsayar.
Boş çizelgede grup oluşmadığı için sonuç boş dizidir.

```js
export function summarizeRooms(events) {
  const groups = Object.groupBy(events, event => event.room.code);
  return Object.entries(groups).map(([code, group]) => ({
    code,
    eventCount: group.length,
    registrations: group.reduce((total, event) => total + event.registered, 0),
  }));
}
```

`ENG-101` için sonuç `{ code: "ENG-101", eventCount: 2, registrations: 12 }`
olur. `SCI-101` için `{ code: "SCI-101", eventCount: 1, registrations: 4 }`
döner. Şekil 4.51'de salon kodu paneli, gruplardaki etkinliklerin
yanında kayıt toplamlarını da gösterir. Kayıt sayısı katılım
kayıtlarını sayar. İki etkinliğe kaydolan bir kişi toplama iki
kez girer.

## Yanıt 89

Etkinlik sırasına göre sonuç Mühendislik Laboratuvarı, Fen
Laboratuvarı, Mühendislik Laboratuvarı ve `null` olur.
Salonların listedeki sırası çıktı sırasını belirlemez. Çıktı
etkinlik listesini izler. `room` alanı `null` olmayan satırlar
süzülürse ilk üç satır aynı sırayla kalır. Tasarım Atölyesi bu
raporda görünmez. Raporun kapsamına karar verirken salonu
belirsiz etkinliklerin gösterilip gösterilmeyeceğini belirleyin.

## Yanıt 90

Bir salonu birkaç etkinlik kullanabilir. Salon listesi her kod
için tek bir kayıt sunmalıdır. Aynı kodla iki kayıt oluşturmak bu
kuralı bozar. `find()` ilk eşleşen kaydı döndürür. Koşulsuz
`set()` son kaydı anahtarın altında bırakır. İki sonuç da salon
listesinin sırasına bağlıdır. `set()` öncesinde `has()` ile
kodu denetleyip tekrar varsa kaydı reddedin. Geçerli listede
iki yöntem aynı kaydı bulur.

## Yanıt 91

Aranan her kod eksik olduğundan tarama her seferinde 12
adayı inceler. Toplam `30 × 12 = 360` karşılaştırma yapılır.
Dizin 12 girdi içerir ve çizelgeyi üretmek için 30 kez
`get()` çağrılır. Dizin kurarken yinelenen kodları ayırt
etmek için 12 kez de `has()` çalışır. Kod karşılaştırması,
dizine girdi ekleme ve dizinde arama farklı işlemlerdir.
Süreyi hedef çalışma ortamında ölçün. Karşılaştırmada
dizinin sonraki isteklerde yeniden kullanılıp kullanılamayacağını
da hesaba katın.

## Yanıt 92

UTC'de 05.30, `-04:00` farkıyla yerel saatte 01.30'dur.
UTC'de 06.30 da `-05:00` farkıyla 01.30'u gösterir.
İlk varış bir saat öncedir. Aradaki süre 60 dakikadır.
İki satıra UTC farkını eklemek, okuyucunun onları ayırt
etmesini sağlar.

## Yanıt 93

7 Mart günü 09.00'da fark `-05:00` olduğu için UTC'de
14.00'tür. Ertesi gün 09.00'da fark `-04:00` olur ve saat
UTC'de 13.00'e karşılık gelir. Tam 24 saatlik bekleme ise
UTC'de 14.00'te sona erer. Bu an New York'ta 8 Mart günü
10.00 olarak görünür.

## Yanıt 94

Reddetme kuralı randevuyu tamamlamaz. Form, New York
saatinin o gün 02.30'u atladığını açıklar. Öğrencinin
geçerli bir saat seçebilmesi için girdi ekranda kalır.
İleri alma kuralında yerel saate bir saat eklenir.
Sonuç `-04:00` farkıyla 03.30'dur. UTC karşılığı
07.30'dur. Form onaydan önce 03.30'u, New York saat
dilimini ve bir saatlik düzeltmeyi gösterir.

## Yanıt 95

İlk düzenleme sonunda 0 boş yer ve dizüstü bilgisayar
notu bulunur. İkinci düzenleme 0 boş yeri korur ve notu
`null` yapar. Üçüncü düzenleme 0 boş yeri korur ve notu
`""` yapar. Yalnızca ilk metin `seats` anahtarını içerir.
Anahtar gönderilmediğinde en son değer olan sıfır korunur.

## Yanıt 96

Mantıksal VEYA, sıfırı yanlış saydığı için boş yer
ifadesi 3 üretir. `??` işleci, sol taraf `null`
olduğunda sağ değeri aldığı için not ifadesi dizüstü
bilgisayar notunu korur. Değerleri anahtarın varlığına
göre seçin.

```js
const seats = Object.hasOwn(edit, "seats") ? edit.seats : current.seats;
const note = Object.hasOwn(edit, "note") ? edit.note : current.note;
```

Aday değerleri uygulamadan önce doğrulayın. Şekil 4.57,
sonucu sıfır boş yer ve kaldırılmış notla gösterir.

## Yanıt 97

İlk metin `{"seats":0}` olur. Serileştirme `undefined`
alanını yazmadığı için alıcı işlev dizüstü bilgisayar notunu
korur. İkinci metin `{"note":null,"seats":0}` olur.
`null` değeri alıcıya notu kaldırma talimatı verir.
Kabul edilen iki düzenlemede de boş yer sıfırlanır.
`{"note":undefined}` metni ise geçersiz JSON sözdizimi
içerir. Alanlar değişmeden ayrıştırma başarısız olur.

## Yanıt 98

Birleşik biçim 5 UTF-8 baytı, 4 UTF-16 kod birimi,
4 kod noktası ve 4 grafem kümesi kullanır. İlk üç
harf birer bayt, tek parçalı é iki bayt kullanır.
Ayrışık biçimde 6 bayt, 5 kod birimi, 5 kod noktası
ve 4 küme vardır. İlk dört harf dört bayt, birleştirici
aksan iki bayt kullanır. Ayrışık biçimde e ve aksan
iki kod noktasıdır, fakat tek grafem oluşturur.

## Yanıt 99

İlk üç kod birimi `0x0041` (A), `0x0301`
(birleştirici akut aksan) ve `0xD83D` (kadın kod
noktasının ilk birimi) olur. Kesim, son kod noktasının
ikinci biriminden önce biter. İlk üç grafem ise
aksanlı A, teknoloji uzmanı emojisi ve bilettir.
Şekil 4.59'da iki önizleme yan yana görünür.

## Yanıt 100

İlk üç küme `3 + 11 + 4 = 18` bayt kullanır.
Önizleme üç grafemlik gösterim kuralına uyar ve
12 baytlık depolama sınırını aşar. Kart için grafemleri
ayırıp ilk üçünü alın. Hizmetin gerçekten saklayacağı
alanı kodlayıp bayt sayısını denetleyin. Hizmet özgün
başlığı saklarsa 19 baytlık değer de sınırı aşar.

## Yanıt 101

`replace()`, `"[A.1] | A.1 | AB1"` döndürür.
Metin alan `replaceAll()`,
`"[A.1] | [A.1] | AB1"` döndürür. Geri çağırımla
sonuç `"[$&] | [$&] | AB1"` olur. Aranan değer
yazıldığı gibi eşleşir. Nokta aynı konumda olmalıdır,
bu nedenle `AB1` değişmez. Üç sonuç Şekil 4.61'de
görünür.

## Yanıt 102

İlk eşleşme 6, ikincisi 12 konumunda başlar.
Sonuç `"AB1 | 6 | 12"` olur. Geri çağırım
her eşleşme için özgün dizgedeki konumu alır.
`"6"`, `"A.1"` değerinden kısa olsa da ilk
değiştirme ikinci eşleşmeye verilen konumu etkilemez.

## Yanıt 103

Sonuç `"EN / 2 / 03 then SC / 1 / 14"` olur.
`Number("03")` değeri 3'tür. Bu sayıyı metne
çevirince baştaki sıfır kaybolur. Oda bölümü bir
kimlik parçasıdır. Yakalanan değeri metin olarak
tutmak özgün yazımı korur. `g` bayrağı olmayan
bir düzenli ifade `replaceAll()` yöntemine
verilirse değiştirme yapılmadan `TypeError` oluşur.

## Yanıt 104

Plan, `remaining` adını `eager-summary.js`
dosyasından içe aktarır. Özet de `capacity`
adını plandan alır. `remaining` değerini hesaplayan
ifade, plandaki `export const capacity = 8`
satırı çalışmadan o bağlamayı okumaya çalışır.
Bağlama aşaması adın hangi dışa aktarıma karşılık
geldiğini belirler. İlk değer, değerlendirme
sırasında atanır ve okuma anında bu adım henüz gerçekleşmemiştir.

## Yanıt 105

Değerlendirme özetteki üst düzey satıra ulaştığı
anda işlev çağrılır. `readRemaining()`, plan
`capacity` değerini vermeden okumaya çalışır.
İçe aktarım `ReferenceError` ile reddedilir.
Daha sonraki bir çağrı ancak modüllerin değerlendirilmesi
önce tamamlanırsa çalışır.

## Yanıt 106

`page.js → capacity.js` ve
`summary.js → capacity.js` oklarını çizin. Her
ok `capacity` içe aktarımını gösterir. Kapasite
modülü iki tüketiciyi de içe aktarmaz. Diğer
düzende sayfa kapasiteyi içe aktarır ve özetteki
`remainingSeats(capacity, registered)` gibi
bir işleve verir. Özet hesabı aldığı değerlerle
yapar. Bu durumda sayfadan özet modülüne bir
içe aktarım oku vardır. Özetten sayfaya ok yoktur.

# Hata ayıklama kliniği

## Belirti 1 - remaining adı tanımlı değil

`ReferenceError` çıktısında ilk ilgili kaynak satırını bulun. İşlev içinde oluşturulan adı dışarıdan okuyorsanız değeri döndürün. Bir modülden gelmesi gereken adı kullanıyorsanız dışa aktarımın adıyla içe aktarımı eşleştirin.

## Belirti 2 - undefined değerinden özellik okunuyor

Önce dizinin uzunluğunu ve seçilen dizini kontrol edin. `find()` bir eşleşme bulamazsa `undefined` döndürür. Bu durum olağansa kullanıcıya anlamlı bir boş sonuç verin. Zorunlu bir kayıt eksikse hatayı ilk veri sınırında bulun.

## Belirti 3 - Hesap rakamları birleştiriyor

Console panelinde iki değerin türünü tek tek okuyun. Tam girdi denetiminden sonra sayıya dönüştürün ve aralığı doğrulayın. Aynı metin girdisini içeren sınamayı yeniden çalıştırın.

## Belirti 4 - Bir sınama diğerinin verisini değiştirdi

Karşılaştırmadan önce kaynak dizinin ve nesnelerin kime ait olduğunu belirleyin. Yerinde sıralama yapıldıysa kopyalayan bir işlem kullanın. İç nesneler değişmişse yeni deneme verisi oluşturun veya değiştirdiğiniz iç yolu da kopyalayın.

# Kısa sınav

1. ECMAScript ile tarayıcı arayüzü arasındaki fark nedir?
2. İfade ne üretir?
3. Ne zaman let seçersiniz?
4. const nesnenin özelliği neden değişebilir?
5. typeof null neden tek başına yeterli değildir?
6. === ve == arasındaki fark nedir?
7. ?? hangi durumda uygundur?
8. Döngünün bitmesi için ne değişmelidir?
9. Dönüş yazılmayan bir çağrı ne verir?
10. Parametre hangi kapsamda bulunur?
11. map neden derin kopya sağlamaz?
12. Nokta ve köşeli ayraç nasıl ayrılır?
13. İki ad aynı değişikliği nasıl görür?
14. İşlev ne zaman hata atmalıdır?
15. Olağan, sınır ve geçersiz girdi sınamaları ne sağlar?
16. Node.js'nin terminalden kullanılabildiğini nasıl kanıtlarsınız?
17. npm komutundan önce package.json neden bulunmalıdır?
18. Kaydetmek ve çalıştırmak nasıl ayrılır?
19. Betik yüklenmezken HTML neden görünebilir?
20. Betik isteğinin 200 ya da 404 sonucunu hangi panel verir?
21. Çağrı yığını neyi kaydeder?
22. Kapanış nedir?
23. Ok işlevi her normal işlevin görevini üstlenebilir mi?
24. Prototip araması nerede biter?
25. Map ne zaman daha açık bir seçimdir?
26. sort ve toSorted arasındaki fark nedir?
27. JSON.parse başarısı neyi kanıtlar?
28. .length görünen karakterleri neden farklı sayabilir?
29. import modül grafiğine ne ekler?
30. Belge, eşzamansızlık ve araç zinciri hangi sırada gelir?
31. İki hello betiği neden vardır?
32. Dört öğeli dizinin ilk ve son dizini nedir?
33. Eşleşme yoksa find ve filter ne verir?
34. Kopyalanmış dizi neden iç bir etkinlik değişikliğini görebilir?
35. Boş dizinle undefined öğesi nasıl ayrılır?
36. var neden if bloğunun dışında okunabilir?
37. Hangi döngü gövdeyi en az bir kez çalıştırır?
38. Az veya çok argüman verildiğinde ne olur?
39. Bir çağrı birden çok adlı sonucu nasıl verir?
40. Hangi dizi işlemleri kaynak diziyi korur?
41. Sayı geçerli olduğunda istek her zaman kabul edilir mi?
42. Dizindeki kaydı ne zaman yenilersiniz?
43. Etkinlik kimliği ile dizin neden ayrı tutulur?
44. Tam eşik sınaması neyi yakalar?
45. Sığ yayma işlemi içteki oda için neyi korur?
46. Tüketen `for...of` döngüsü kırılınca üreteci hangi işlem kapatır?
47. Hangi türlendirilmiş dizi işlemi kaynak tamponu paylaşan görünüm üretir?
48. İkili veri okuyan kodun bayt sırasını bilmesi neden gerekir?
49. Türkçede `I` harfinin küçüğü nedir?
50. Takvimde bulunmayan bir tarih biçim denetiminden neden geçebilir?
51. Biçimlendiriciye verilen saat dilimi neyi değiştirir?
52. Başarılı bir `JSON.parse()` çağrısı etkinlik verisi hakkında neyi kanıtlar?
53. `events[1].seats` hangi alanı gösterir?
54. İçe aktarma atölyesinde çağıran kod aday listeyi ne zaman yayımlar?
55. `exec()` eşleşme bulamazsa ne döndürür?
56. Hangi bayrak başlangıç ve bitiş işaretlerinin satır sınırlarını da tanımasını sağlar?
57. `EN-299` desenle eşleştiği hâlde neden kabul edilmez?
58. Dışa aktarılan `remaining` bağlamasına hangi modül atama yapabilir?
59. İki içe aktarım aynı sayıyı okurken ikinci sekme neden iki boş yerle başlar?
60. `seats: 0` değerini taşıyan etkinlik neden temel duruma girer?
61. Açık yığın neden son çocuğu önce ekler?
62. Bir ağaçta aynı anda etkin olan özyinelemeli çağrıların en yüksek sayısını ne belirler?
63. Ayrıştırıcı `0.1` girdisini neden kabul edip `10n` döndürür?
64. `1995n` değeri `3` sayısıyla çarpılırsa ne olur?
65. Türkçe gösterimdeki virgül, saklanan teklif tamsayısını değiştirir mi?
66. Kayıt defteri `remaining` değerini neden okuyucuyla hesaplar?
67. Geçerli bir istek neden `false` döndürebilir?
68. `Object.keys(ledger)` özel alanları gösterir mi?
69. Negatif karşılaştırıcı sonucu argümanların sırası hakkında ne söyler?
70. Kararlı sıralamada eşit sayılan kayıtların birbirine göre sırasını ne belirler?
71. `toSorted()` sonucunda düzenlenen kayıt neden kaynak listede de değişebilir?
72. Hem kayıt hem eğitim listesinde bulunan kimlikleri hangi işlem bulur?
73. `completed.difference(registered)` eğitim hatırlatması için neden uygun değildir?
74. Atölyedeki ilk kesişimin sırasını hangi girdi belirler?
75. `PreviewError` nesnesindeki `cause` özelliği neyi korur?
76. `try` bloğundaki bir dönüşe göre temizleme ne zaman çalışır?
77. Dıştaki `catch` tanımadığı hatayı neden yeniden fırlatır?
78. Kapanış anının kabul edilen aralığın dışında kalması, o andaki istek için ne anlama gelir?
79. Sınama neden `Date.now()` çağırmak yerine bir zaman damgası verir?
80. `<` yerine `<=` yazıldığında hangi sınır satırı değişir?
81. Üç yinelemeli bir `var` döngüsünde oluşturulan üç geri çağırım, döngü bitince neden 3 okur?
82. `let` döngü dizinini hatırlamak hangi durumda yanlış kaydı seçebilir?
83. Saklanan etkinlik kimliği bulunamazsa `find()` ne döndürür?
84. Bir etkinlik nesnesi için önbellekte 0 saklanıyor. `cache.has(event)`
    hangi değeri döndürür?
85. Yeni bir etkinlik nesnesinin alanları, önbellekteki bir nesneyle aynı.
    Yeni nesnenin ilk okuması eski girdiyi bulur mu?
86. Ulaşılabilir durumdaki bir `Map`, sayfanın değiştirdiği eski etkinlik
    nesnelerini anahtar olarak kullanırsa bellek tüketimi neden artabilir?
87. `groupBy()` yöntemine verilen geri çağırım her öğe için ne döndürür?
88. Bir `Map.groupBy()` anahtarı nesneyse yeni oluşturulan kopyası
    özgün grubu bulabilir mi?
89. Gruplanmış etkinliğin salon kodu yerinde değişirse önceki gruplama
    etkinliği kendiliğinden yeni gruba taşır mı?
90. Dört etkinlikten ikisinin salon kodu eşleşmezse
    `attachRooms()` kaç satır üretir?
91. Bir salonu dizine eklemeden önce neden `has()` çağırırız?
92. Salon listesinde bir salon nesnesi yenisiyle değiştirilirse
    hangi sonuçları yeniden oluşturmak gerekir?
93. Aynı yerel saat, aynı saat diliminde iki farklı ana karşılık gelebilir mi?
94. Atölye geçen süreyi bulmak için hangi değerleri birbirinden çıkarır?
95. Tam 24 saat eklemek her zaman ertesi gün aynı yerel saati verir mi?
96. `Object.hasOwn({note: null}, "note")` hangi değeri döndürür?
97. Düzenleme metni bir anahtarı içermezse mevcut alanın değeri ne olur?
98. Atölye `{"note":null,"seats":"0"}` girdisini alırsa not ne olur?
99. JavaScript'te bir dizgenin `.length` özelliği neyi sayar?
100. İki dizgenin grafem sayısı aynı, bayt sayısı nasıl farklı olabilir?
101. İlk üç grafemin bütün olarak kalacağı bir önizleme nasıl oluşturulur?
102. Aranan değer bir dizgeyse `replace()` kaç eşleşmeyi değiştirir?
103. Yeni metindeki `$&` dizisi ne ekler?
104. Atölye `$&` karakterlerini olduğu gibi nasıl ekleyebilir?
105. İçe aktarımlar sorunsuz bağlandıktan sonra değerlendirme yine de hata verebilir mi?
106. Atölyedeki ertelenmiş okumanın başarılı olmasını ne sağlar?
107. Şekil 4.62'de oklar hangi yöne bakar?

## Yanıtlar ve gerekçeleri

1. ECMAScript dilin davranışını belirtir. Tarayıcı kendi belge ve ağ arayüzlerini sağlar.
2. Bir değer üretir. Hesaplanan değer bir çağrıya verilebilir veya bir ada bağlanabilir.
3. Aynı adı kasıtlı olarak yeni bir değere bağlayacaksanız.
4. Bağlamanın yeniden atanması engellenir. Nesne üzerindeki mutasyon ayrıca yönetilir.
5. Tarihsel olarak `"object"` sonucu verir. `value === null` ile sınayın.
6. Katı eşitlik farklı türleri dönüşümle eşitlemez. Gevşek eşitlik bazı türleri dönüştürür.
7. Yalnızca `null` ve `undefined` için varsayılan değer isteniyorsa, örneğin 0 geçerli bir değerse.
8. Koşulu etkileyen durum sona doğru ilerlemelidir.
9. `undefined` döndürür.
10. İlgili işlev çağrısının yerel kapsamındadır.
11. Dış diziyi yeniden kurar. Geri çağrının döndürdüğü nesne başvuruları ortaktır.
12. Nokta kaynakta yazılan adı kullanır. Köşeli ayraç anahtar ifadesini değerlendirir.
13. Aynı nesne kimliğini gösteriyor olabilirler.
14. Girdi belgelenen sözleşmeyi ihlal ediyorsa ve çağırana anlamlı sonuç verilemiyorsa.
15. Beklenen davranışı, kararın değiştiği eşiği ve geçersiz girdiye verilen tepkiyi ayrı ayrı denetler.
16. `node --version` beklenen sürümü o terminalde yazdırmalıdır.
17. npm adlandırılmış betikleri ve proje ayarını bu dosyadan okur.
18. Biri içeriği diske yazar, diğeri çalışma ortamına kaynağı yürüttürür.
19. Belge ve betik ayrı isteklerdir.
20. Network paneli HTTP durumunu ve istek adresini gösterir.
21. Etkin çağrıları ve yürütmenin hangi çağrı yolundan geldiğini gösterir.
22. Bir işlev ve tanımlandığı sözcüksel çevredeki bağlamalara süren erişimidir.
23. Ok işlevi çevredeki `this` değerini kullanır. Kurucu olarak çağrılamaz.
24. İlk eşleşmede veya `null` prototipte biter.
25. Dinamik eşleştirme, dizge dışı anahtarlar veya sık üyelik denetimi gerektiğinde.
26. `sort` kaynak diziyi değiştirir. `toSorted` yeni sıralı dizi oluşturur.
27. Metnin JSON sözdizimine uygunluğunu gösterir. Alanların türü ve aralığı ayrıca doğrulanır.
28. UTF-16 kod birimlerini sayar. Görünen karakter birkaç birimden oluşabilir.
29. İçe aktaran modülden dışa aktaran modüle yönlü bağımlılık ekler.
30. Dil sözleşmeleri kurulduktan sonra belge davranışı, daha sonra gelen sonuçlar ve proje araçları öğretilir.
31. Biri Node.js ve terminal çalıştırmasını, diğeri HTML isteğinden sonraki tarayıcı çalıştırmasını gösterir.
32. 0 ve 3. Son geçerli dizin `length - 1` olur.
33. `find` sonuç olarak `undefined`, `filter` boş bir dizi verir.
34. Dış dizi farklı, iç nesneye giden başvuru ortak olabilir.
35. Birinde o dizinde özellik yoktur. Diğerinde özellik vardır ve değeri `undefined` olur.
36. Olağan blok yerine onu kapsayan işlev veya betik düzeyindeki kapsama bağlıdır.
37. `do...while`, çünkü ilk koşul denetimi gövdenin ardından gelir.
38. Eksik parametre varsayılana veya `undefined` değerine erişir. Ek argümanlar kalan parametreyle veya uygun işlevde `arguments` ile okunabilir.
39. Bir nesneyle sonuçları gruplar ve o nesneyi döndürür. Çağıran alanları ayrı adlara parçalayabilir.
40. `with`, `toSorted`, `slice`, yayma ve diğer kopyalama işlemleri yeni dış dizi verir.
41. Hayır. Sayı dönüşümden geçse bile güvenli tamsayı, izin verilen aralık ve boş yer kuralı denetlenir.
42. Kimlik korunurken kaynakta yeni nesneye geçildiğinde dizinin başvurusunu güncelleyin.
43. Sıra değişse bile kimlik aynı etkinliği tanımlar. Dizin yalnızca o görünümdeki konumu belirtir.
44. `>=` yanlışlıkla `>` olduğunda tam sınırdaki geçerli durum reddedilir.
45. Odaya giden başvuruyu korur. Taslağın bağımsız odası olmalıysa o yolu kopyalayın.
46. Varsa yineleyicinin `return()` yöntemi çağrılır. Atölyedeki üretecin `finally` bloğu çalışır.
47. `subarray()` bir görünüm verir. `slice()` öğeleri yeni belleğe kopyalar.
48. Aynı konumdaki baytlar farklı basamak ağırlığı taşıyabilir. Veri biçiminde belirtilen sıra okunan sayıyı belirler.
49. Noktasız `ı` harfidir. Noktalı `İ` ise `i` olur.
50. Biçim denetimi rakamların ve ayraçların konumuna bakar. Bu parçaların gerçek bir tarih oluşturup oluşturmadığını takvim denetimi belirler.
51. Kaydedilen anda o saat dilimindeki saatin ne gösterdiğini belirler. Zaman damgası aynı kalır.
52. Girdinin geçerli JSON olduğunu kanıtlar. Yapı ve alanlar etkinlik sözleşmesine göre ayrıca denetlenir.
53. İkinci etkinliğin `seats` alanını gösterir.
54. Yinelenen kimlik denetimi de dâhil olmak üzere tüm kayıtlar denetimden geçince listeyi yayımlar.
55. `null` döndürür. Yakalama grubunu okumadan önce sonucu denetleyin.
56. Çok satırlı arama bayrağı `m`, `^` ve `$` işaretlerinin davranışını değiştirir.
57. Kodun yazımı geçerlidir. Kampüs kuralı son iki rakamın 01 ile 30 arasında olmasını ister.
58. Bağlamayı `seat-pool.js` tanımlar ve değiştirebilir. Çağıran modül `reserveSeat()` ile değişiklik ister. İçe aktardığı ad salt okunurdur.
59. Aynı sekmedeki iki modülün yolu yer sayacının tek örneğine çıkar. İkinci sekme kendi belgesini ve modül ağını yükler. `remaining = 2` ifadesi o ağda yeniden çalışır.
60. Sınama `seats` alanının varlığına bakar. Sıfır da bir etkinliğin geçerli boş yer sayısıdır ve toplama sıfır katar.
61. Son eklenen öğe ilk çıkar. Son çocuktan başlayarak eklemek ilk çocuğu yığının tepesinde bırakır ve özyinelemeli ziyaret sırasını korur.
62. Kökten yaprağa uzanan en uzun yoldaki düğüm sayısı, aynı anda etkin olan gezinme çağrılarının en yüksek sayısını belirler. Kardeş düğümler art arda ziyaret edilir.
63. Tek kesir rakamı liranın onda birini gösterir. Sağa sıfır eklemek yüzde bir lira biriminde `"10"`, yani on kuruş verir.
64. `BigInt` ve `Number` karıştığı için ifade `TypeError` üretir. Doğrulamadan sonra `3n` ile çarpınca `5985n` elde edilir.
65. Ayırıcı yerelleştirilmiş metnin parçasıdır. İki gösterim de kuruş cinsinden aynı `BigInt` değerinden üretilir.
66. Fark, kapasiteden ve o anki kayıt sayısından türetilir. Okuma sırasında hesaplanması, her kabul edilen rezervasyondan sonra sonucun tutarlı olmasını sağlar.
67. Pozitif güvenli tamsayı girdi sözleşmesine uyar. Miktar yine de boş yer sayısına sığmalıdır. Fazla yer isteyen geçerli bir istek kayıt sayısını değiştirmez.
68. Özel alanlar sıradan özellik listelemesinde görünmez. Sınıf bu değerleri veri olarak sunacaksa `toRecord()` gibi açık bir yöntem kullanın.
69. İlk argüman ikinci argümandan önce yerleştirilir. Sonucun işareti önemlidir.
70. Karşılaştırıcının eşit saydığı kayıtların sırasını girdi belirler. Uygulama başka bir kural gerektiriyorsa ikinci bir ölçüt ekleyin.
71. Yeni dizi aynı kayıt nesnelerinin referanslarını içerir. Bir kaydın durumu ayrı tutulacaksa o kaydı kopyalayın veya yeni bir kayıtla değiştirin.
72. `registered.intersection(completed)` her iki kümeye de ait üyeleri tutar.
73. Bu ifade eğitimi tamamlayan ama kayıt olmayanları bulur. Hatırlatma için `registered.difference(completed)` kullanılır.
74. Başlangıçta daha küçük olan eğitim kümesi kesişimin sırasını belirler. Katılım ekranı, kayıt sırasını izleyip kesişimdeki kimlikleri filtreler.
75. Kayıt defterindeki ilk `RangeError` nesnesini, doğrulama iletisiyle birlikte korur.
76. Dönüş değeri hazırlandıktan sonra ve değer çağırana verilmeden önce temizleme çalışır.
77. Dış katman `PreviewError` hatasını nasıl bildireceğini bilir. Başka hataları yeniden fırlatmak tanı bilgilerini korur ve onları geçersiz kapasite olarak sınıflandırmayı önler.
78. İstek, açık kayıt aralığının dışında kalır. Karar `false` olur.
79. Sabit girdi sonucu tekrarlanabilir kılar ve sınamanın beklemeden tam sınır anına ulaşmasını sağlar.
80. `now` ile `deadline` eşit olduğu satır değişir. `<=` eşitliği kapsadığı için kapalı kararını açığa çevirir.
81. İşlev kapsamındaki aynı bağlamayı okurlar. Son artırma bu bağlamaya 3 değerini verir.
82. Dizin bir konumu gösterir. Dizi yeniden sıralandığında aynı konuma farklı bir kayıt gelebilir.
83. `undefined` döndürür. Arayüz, etkinliğin artık bulunmadığını gösterebilir.
84. `true` döndürür. `has()` anahtar için bir girdi olup olmadığına
    bakar. Sıfır geçerli bir sonuçtur ve sonraki okumada kullanılabilir.
85. İlk okuma değeri hesaplayıp yeni anahtara kaydeder. Alanlar aynı
    olsa bile iki nesnenin bellek kimliği ayrıdır.
86. `Map`, anahtarlarına ve değerlerine erişimi sürdürür. Sayfa eski
    kaydı bıraktığında bile koleksiyondaki girdiden bu kayda ulaşılabilir.
    Girdi artık kullanılmayacaksa silin. Yalnızca nesne anahtarıyla
    okumak yeterliyse ve girdinin anahtarla birlikte kaybolması kabul
    edilebiliyorsa zayıf ilişki kullanabilirsiniz.
87. Öğenin hangi gruba gireceğini belirleyen anahtarı döndürür.
    Yöntem özgün öğeyi o anahtarın altındaki dizinin sonuna ekler.
88. Kopya özgün grubu bulamaz. `Map`, nesne anahtarlarını bellek
    kimliklerine göre karşılaştırır. Özgün nesneyi kullanın veya
    salon kodu gibi sabit bir alanı anahtar seçin.
89. Gruplar yeniden oluşturulana ya da açıkça güncellenene kadar
    etkinlik eski dizide kalır. Dizi aynı nesneye başvurduğu için
    etkinliğin alanı okunduğunda yeni değer görülebilir.
90. Dört satır. İşlev her etkinliği bir kez işler ve eşleşmeyenleri
    `room: null` ile tutar. Bu satırlar daha sonra süzülerek çıkarılabilir.
91. Salon listesi her koda bir kayıt bağlar. `has()` denetimi,
    sonraki ekleme önceki değeri değiştirmeden yinelenen kaydı yakalar.
92. Güncel salon listesinden dizini kurun ve etkinlikleri yeniden
    eşleyin. Önceki dizin ve sonuçlar eski nesneye başvurur.
93. Evet. Sonbaharda tekrarlanan 01.30, iki ayrı UTC farkıyla
    görülür. Her fark ayrı bir UTC zaman damgasına karşılık gelir.
94. Bitiş anının milisaniye değerinden başlangıcın milisaniye
    değerini çıkarır. Dakikayı bulmak için farkı 60.000'e böler.
95. Saat diliminin UTC farkı değişirse yerel saat de değişebilir.
    Takvimdeki bir randevuyu belirlerken yerel tarihi ve saat dilimini
    kullanın.
96. `true` döndürür. Değeri `null` olsa da anahtar nesnenin
    kendi özelliğidir.
97. Mevcut değer korunur. Anahtarın gönderilmemesi değişiklik
    talimatı olmadığı anlamına gelir.
98. Mevcut not kalır. Boş yer türü doğrulamadan geçmez ve
    sayfa kaydı değiştirmeden düzenlemenin tamamını reddeder.
99. UTF-16 kod birimlerini sayar. Bir kod noktası bir çift
    kod birimiyle, bir grafem de birden çok kod noktasıyla temsil edilebilir.
100. Grafemler kod noktalarını görünür karakterler halinde birleştirir.
     Bir harfin birleşik ve ayrışık biçimi aynı sayıda grafem
     oluşturabilir. Kodlamalarının kapladığı bayt sayısı farklı olabilir.
101. Metni grafemlere ayırın, ilk üç parçanın dizgesini alın
     ve araya ayırıcı koymadan birleştirin.
102. Varsa ilk eşleşmeyi değiştirir. Eşleşme yoksa
     özgün metinle aynı değeri döndürür.
103. Eşleşen alt dizgenin tamamını bulunduğu konuma ekler.
104. `"$&"` döndüren bir geri çağırım verin. Dönen
     metin aynen eklenir.
105. Evet. Bağlama adların karşılığını bulur. Değerlendirme
     sırasında henüz ilk değeri verilmemiş bir bağlama okunabilir.
106. Sayfa işlevi iki modül de değerlendirildikten sonra
     çağırır. O anda kapasite bağlaması 8 değerini taşır.
107. İçe aktaran modülden içe aktardığı bağımlılığa doğru
     bakar. Aynı iki modül arasındaki karşılıklı oklar bir
     döngü gösterir.

# Oturum özeti

JavaScript'te değerler işlemlere girer, ifadeler sonuç üretir, bağlamalar bu değerleri adlandırır. Kontrol akışı karar ve tekrarları, işlevler hesaplamanın giriş ve çıkışını görünür kılar. Bir dizinin konumu ile kaydın kimliği farklı bilgilerdir. Bir model, geçersiz girdiyi erken tanır ve kullanıcı arayüzünün kullanabileceği açık sonuçlar üretir. Sınamalar ve tarayıcı gözlemleri model ile görünümün birbirine nasıl bağlandığını denetlemeyi sağlar.

## Sözlük

Tablo 4.15'teki terimleri bir Campus Hub örneğinde işaretleyin. Bir bağlama adı, bir model değeri, bir dizi dizini ve bir geri çağrı bulun.

**Tablo 4.15 - Oturum 4 sözlüğü**

| Terim | Anlamı |
|---|---|
| Çalışma ortamı | JavaScript motoruna belge veya dosya sistemi gibi olanaklar sağlayan ortam |
| ECMAScript | JavaScript'in dil kurallarını tanımlayan standart |
| İfade | Değere dönüşen kod |
| Deyim | Yürütmede bir iş veya kontrol adımı belirten yapı |
| Bağlama | Bir adın bir değere erişmesini sağlayan ilişki |
| Kapsam | Adın çözümlenebildiği metinsel bölge |
| Parametre | İşlevin bildirdiği girdi adı |
| Argüman | Çağrının verdiği girdi değeri |
| Dönüş değeri | Çağırana verilen değer |
| Geri çağrı | Başka bir koda sonradan çağrılmak üzere verilen işlev |
| Kapanış | İşlevin tanımlandığı sözcüksel çevreye erişiminin sürmesi |
| Çağrı yığını | Etkin işlev çağrılarının sıralı çerçeveleri |
| Döngü değişmezi | Her turun başında geçerliliği süren ilişki |
| Dizin | Sıralı koleksiyonda konum |
| Nesne kimliği | İki başvurunun aynı nesneyi gösterip göstermediği |
| Mutasyon | Mevcut bir nesne veya koleksiyondaki değişiklik |
| Sığ kopya | Dış yapısı yeni, iç nesneleri paylaşabilen kopya |
| Prototip | Özellik aramasının sürdüğü ilişkili nesne |
| Yinelenebilir | Bir yineleyici sağlayan değer |
| Geçici ölü bölge | Bir bağlamanın bulunduğu ama henüz başlatılmadığı aralık |
| Kod birimi | JavaScript dizgesinin uzunluğunda sayılan UTF-16 birimi |
| Grafem kümesi | Kullanıcının bir karakter olarak algılayabileceği metin parçası |
| Modül | Açık içe ve dışa aktarım sınırı olan kaynak birimi |
| Veri sınırı | Dışarıdan gelen değerlerin çevrilip doğrulandığı yer |
| Değişmez | Veri üzerinde korunması gereken kural |

## Temel kaynaklar ve ileri okuma

- [ECMAScript dili belirtimi](https://tc39.es/ecma262/). Dilin kesin kurallarını, özellikle karşılaştırma, modül ve koleksiyon davranışını denetlemek için kullanın.
- [MDN JavaScript Rehberi](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide). Bildirimleri, kontrol akışını, işlevleri, dizileri ve nesneleri kısa örneklerle tekrar edin.
- [MDN diziler](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array) ve [MDN işlevleri](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions). Bir yöntemin sonucu, değişiklik davranışı ve çağrı kuralları için başvurun.
- [Stanford CS142 JavaScript Basics](https://web.stanford.edu/class/cs142/lectures/JavaScriptBasics.pdf). İşleç, işlev ve nesne sıralamasını hızlıca gözden geçirin. Güncel sözdizimi için ECMAScript ve MDN'yi kullanın.
- [University of Washington CSE 154 JavaScript'e giriş](https://courses.cs.washington.edu/courses/cse154/20su/lectures/lec05-intro-js/index.html). Tarayıcıda ilk betiğin çalışma sırasını karşılaştırın.
- [Harvard CS50, HTML, CSS, JavaScript](https://cs50.harvard.edu/college/2026/fall/weeks/html/). Dil örneklerinin tarayıcı olaylarına bağlanışını gözlemleyin.
- [University of Helsinki Full Stack Open, JavaScript](https://fullstackopen.com/en/part1/java_script/). İşlevler ve koleksiyonlar için ek alıştırmalar çözün.
- [Eloquent JavaScript, 4. baskı](https://eloquentjavascript.net/) ve [Exploring JavaScript](https://exploringjs.com/js/). İşlevler, veri yapıları ve prototipler için ek okuma ve alıştırma.
- [Node.js test çalıştırıcısı](https://nodejs.org/docs/latest-v26.x/api/test.html). Komut satırı sınamalarının sonuçlarını ve yaşam döngüsünü inceleyin.
- [Yapılandırılmış kopyalama algoritması](https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API/Structured_clone_algorithm) ve [Object.defineProperty()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/defineProperty). Bir anlık kopyanın neyi koruduğunu ve özelliğin hangi kurallara sahip olduğunu denetleyin.
- [Exploring JavaScript, eşzamanlı yineleme](https://exploringjs.com/js/book/ch_sync-iteration.html) ve [MDN türlendirilmiş diziler rehberi](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Typed_arrays). Yineleyiciyi adım adım izleyin ve aynı tamponu okuyan görünümleri karşılaştırın.
- [Unicode normalleştirme biçimleri](https://www.unicode.org/reports/tr15/) ve [yerel ayara duyarlı küçük harf dönüşümü](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/toLocaleLowerCase). Karakter dizilerinin eşdeğerliğini ve harf dönüşümünü ayrı inceleyin.
- [Tarih ve saat dizgesi biçimi](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date#date_time_string_format) ve [formatToParts()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DateTimeFormat/formatToParts). Girdide kabul edilen biçimlerle gösterilen çıktıyı karşılaştırın.
- [JSON veri değişimi biçimi](https://www.rfc-editor.org/rfc/rfc8259) ve [JSON.stringify()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON/stringify). Aktarım biçiminin temsil ettiği değerlerle JavaScript'in yazdığı değerleri karşılaştırın.
- [Adlandırılmış yakalama grupları](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Named_capturing_group), [matchAll()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/matchAll) ve [lastIndex](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/lastIndex). Tek eşleşmeden alan çıkarmayı arka arkaya yapılan aramalarla karşılaştırın.
- [The Modern JavaScript Tutorial](https://javascript.info/) ve [GeeksforGeeks JavaScript kılavuzu](https://www.geeksforgeeks.org/javascript/javascript-tutorial/). Ek örneklerle pratik yapın. Kesin yürütme kurallarını dil standardından denetleyin.
- [MDN JavaScript modülleri rehberi](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules) ve [ECMAScript betik ve modül kuralları](https://tc39.es/ecma262/multipage/ecmascript-language-scripts-and-modules.html). Tarayıcıda yüklemeyi ve içe aktarım sözdizimini dilin bağlama ve yürütme kurallarıyla karşılaştırın.
- [Harvard CS50 algoritma notları](https://cs50.harvard.edu/x/notes/3/#recursion), [Eloquent JavaScript işlevler bölümü](https://eloquentjavascript.net/03_functions.html) ve [MDN çağrı yığını hata başvurusu](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Too_much_recursion). Temel durumları ve özyinelemeli ilerlemeyi karşılaştırın. Ardından aşırı çağrı derinliğinin ürettiği hataları inceleyin.
- [MDN Number.EPSILON](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/EPSILON), [BigInt](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/BigInt) ve [Intl.NumberFormat.format()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat/format). İkili sayı kesinliğini, tamsayı hesabını ve yerel ayara göre gösterimi karşılaştırın.
- [MDN özel sınıf öğeleri](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Classes/Private_elements) ve [okuyucular](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions/get). Özel alanları sıradan nesne işlemleriyle bulunabilen özelliklerle karşılaştırın.
- [Harvard CS50 algoritma notları](https://cs50.harvard.edu/x/notes/3/), [MDN sort()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/sort) ve [MDN toSorted()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/toSorted). Sıralama problemini JavaScript'in karşılaştırıcı ve dönüş değeri kurallarıyla birlikte inceleyin.
- [MDN Set](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Set) ve [ECMAScript anahtarlı koleksiyon kuralları](https://tc39.es/ecma262/multipage/keyed-collections.html#sec-set-objects). Küme üyeliğini, farkın yönünü ve kesişimin yineleme sırasını inceleyin.
- [MDN hata nedenleri](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/cause), [MDN try, catch ve finally](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/try...catch) ve [Eloquent JavaScript, Bugs and Errors](https://eloquentjavascript.net/08_error.html). Bir hatanın ele alınmasını, yeniden fırlatılmasını ve işlem sonundaki temizlemeyi izleyin.
- [MIT Software Construction sınama ders notu](https://web.mit.edu/6.031/www/sp21/classes/03-testing/) ve [Node.js sınama çalıştırıcısı](https://nodejs.org/api/test.html). Girdi gruplarını ve sınır değerlerini inceleyip sözleşmeyi adlandırılmış durumlarla sınayın.
- [MDN JavaScript kapanışları](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Closures), [MDN for deyimi](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/for) ve [Cornell ortam modeli notları](https://courses.cs.cornell.edu/cs3110/2021sp/textbook/interp/lambda_env_model.html). Önce kapanışın tanımlandığı ortamı, sonra JavaScript döngülerinde her yinelemenin bağlamasını inceleyin.

## Sık değişen bilgiler

Teknik gözden geçirme 16 Aralık 2026'da yapıldı. Kurulum, Node.js sürümü, tarayıcı desteği ve yeni yerleşik yöntemler sürüme bağlıdır. Kursun sabitlediği sürüm için depo kökündeki `.nvmrc` değerini kullanın. Yerel saat işlemleri için yeni arayüzler gerektiğinde güncel uyumluluğu kontrol edin.

## Öğretim elemanı rehberi

### Önerilen on iki ile on dört saatlik sıra

İlk iki saatte çalışma ortamı, dosyalar, Node.js ve tarayıcı çıktısını ele alın. Sonraki üç saatte değerler, bağlamalar, kararlar ve döngü izleri üzerinde çalışın. Ardından işlev çağrıları, diziler, nesne kimliği ve dönüşümlere üç saat ayırın. Hatalar, sınamalar, kapanışlar, prototipler ve veri sınırlarını iki ile üç saatte uygulayın. Kalan sürede Campus Hub modelini tamamlatın ve öğrencilerden kanıtlarını açıklamalarını isteyin.

### Yanılgıları görünür kılan gösterimler

Öğrencilerden tam eşik sonucunu çalıştırmadan önce tahmin etmelerini isteyin. Dizin uzunluğa ulaştığında döngünün hangi satırda durduğunu birlikte izleyin. Sonra bir nesneyi yerinde değiştirip iki bağlamadan okuyun. En sonda aynı kimliği taşıyan yeni bir nesnenin eski arama dizinini kendiliğinden değiştirmediğini gösterin.

### Değerlendirme ve erişilebilirlik

Çalıştırma kanıtı, veri izi ve sözleşme açıklamasını birlikte değerlendirin. Görmeyen veya düşük görüşle çalışan öğrenciler için şeklin altındaki metinsel izi ve terminal çıktısını erişilebilir kaynak dosyasıyla paylaşın. Bir çift öğrenciden aynı durumu farklı diziler ve seçimlerle yeniden üretmesini isteyin. Başarı yalnızca görünen kartlara bağlı değildir. Uç durumlar ve beklenmedik girdiler model testlerinde de gösterilmelidir.
