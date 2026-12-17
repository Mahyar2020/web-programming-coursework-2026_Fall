# Oturum 7 - Modüller, Geliştirme Araçları ve TypeScript

Campus Hub artık tek dosyada tutulduğunda önemli sınırları gizleyecek kadar
büyüdü. Etkinlik verisinin bir yapısı vardır; ağdan gelen veri ise belirsizdir.
Çizim yalnızca doğrulanmış alan nesneleriyle çalışmalıdır. Testlerin tarayıcıyı
başlatmadan saf işlevlere erişebilmesi, üretim sürümünün de yeniden üretilebilir
dosyalardan oluşması gerekir.

Bu bölüm programı açık bir mühendislik sistemine dönüştürür. Önce yerel
ECMAScript modüllerini öğreniriz; böylece derleme aracı bir sihir kutusuna
dönüşmez. Ardından paket üst verisini, npm komut satırı istemcisini ve bağımlılık
güvenini inceleriz. Bu temelden sonra Vite, statik çözümleme, biçimleme, kaynak
haritaları ve TypeScript devreye girer. Hafta 7 laboratuvarı, Bölüm 6'da öğrenilen
çalışma zamanı doğrulamasını koruyarak Campus Hub'ı katı TypeScript'e taşır.

## Oturum haritası

**Tablo 7.1 - Bölüm sırası ve incelenebilir kanıtlar**

| Aşama | Temel soru | Kanıt |
|---|---|---|
| modül grafiği | Hangi dosya hangi dışa aktarılan ada bağlıdır? | import, export ve Network paneli |
| paket projesi | Komutları ve üçüncü taraf kodunu ne kaydeder? | `package.json`, kilit dosyası, kurulu ağaç |
| araç zinciri | Hangi araç dönüştürür, denetler, biçimler, test eder veya derler? | ayrı komut sonuçları |
| TypeScript | Hangi geçersiz birleşimler çalışmadan önce reddedilebilir? | düzenleyici ve `tsc` tanıları |
| çalışma zamanı sınırı | Bilinmeyen JSON'un güvenli olduğu nasıl kanıtlanır? | tür koruyucusu ve olumsuz test |
| üretim derlemesi | Gerçekte hangi dosyalar yayımlanacaktır? | `dist/` varlıkları ve önizleme |

## Ön koşullar ve öğrenme çıktıları

Başlamadan önce JavaScript modülü içe aktarabilmeli; nesne, dizi, işlev ve
promise kullanabilmeli; Belge Nesne Modeli (Document Object Model - DOM) öğesi
çizebilmeli; `fetch` kullanabilmeli ve npm komutunu depo kökünde çalıştırabilmelisiniz.

Bu oturumdan sonra yerel modül grafiğini izleyebilecek; adlandırılmış, varsayılan,
namespace, dinamik ve yalnız tür importlarını ayırabilecek; `package.json` ile
`package-lock.json` dosyalarını okuyabilecek; Semantik Sürümleme (Semantic
Versioning - SemVer) aralıklarını yorumlayabilecek; bağımlılık riskini
değerlendirebilecek; geliştirme sunucusu ile üretim derlemesini ayırabilecek;
TypeScript çıkarımı, union, literal, interface, generic ve daraltmayı kullanacak;
`unknown` dış veriyi çalışma zamanında doğrulayacak ve Campus Hub'ın tür güvenli
modül grafiğini sınayabileceksiniz.

---

# 1. Modül, sınırı görünür kılar

Modül, kendi kapsamı ve açık bir genel arayüzü olan kaynak dosyadır. `export`, bir
binding'i başka modüllere açar. `import`, dışa aktarılan binding'e bağımlılığı
bildirir. Böylece okuyucu bir değerin nereden geldiğini bütün global adlar içinde
aramadan görebilir.

Şekil 7.1'de ok, içe aktaran modülden bağımlı olduğu modüle yönelir. `main.ts`
tarayıcı girişidir; DOM ve ağı koordine ederken doğrulama ile alan hesaplarını
başka modüllere bırakır.

<!-- figure:module-graph-resolution -->

Şekil 7.1'deki dosyalar alternatif değildir; tek program olarak birlikte
çalışırlar. Tarayıcı veya derleme aracı girişten başlayıp import kenarlarını izler.

## 1.1 Adlandırılmış ve varsayılan dışa aktarma

```js
// model.js
export function seatsRemaining(event) {
  return Math.max(0, event.capacity - event.registered);
}
```

```js
// main.js
import { seatsRemaining } from "./model.js";
```

Süslü parantez, adlandırılmış dışa aktarımı ister. Yerel adın farklı olması
gerekiyorsa `import { seatsRemaining as remaining } ...` yazılır. Varsayılan
dışa aktarım `export default` ile yapılır ve çağıran herhangi bir yerel ad
seçebilir. Bu serbestlik aramayı ve yeniden adlandırmayı zorlaştırabildiği için bu
kitap, ilişkili alan işlemlerinde adlandırılmış exportları tercih eder.

`import * as model from "./model.js"`, namespace nesnesi üretir ve çağrı
`model.seatsRemaining(event)` olur. Birden fazla dosyayı yeniden dışa aktaran
“barrel” modülü kararlı paket sınırında yararlı olabilir; her klasörde otomatik
kullanılırsa döngüsel bağımlılıkları gizleyebilir.

## 1.2 Modül scripti ile klasik script aynı değildir

```html
<script type="module" src="./main.js"></script>
```

**Tablo 7.2 - Klasik script ve modül scripti**

| Özellik | Klasik script | Modül scripti |
|---|---|---|
| üst düzey kapsam | global özellik oluşturabilir | modüle özeldir |
| dil kipi | ayrıca istenmezse non-strict | kendiliğinden strict |
| yükleme | konuma ve özniteliklere bağlı | varsayılan olarak ertelenir |
| bağımlılık | global adlarda gizlenebilir | import ile bildirilir |
| tekrar | yeniden çalışabilir | çözümlenmiş URL başına bir modül örneği |

`index.html` dosyasına çift tıklamak, ders ortamıyla aynı değildir. `file:` URL'si
kararlı origin ve HTTP davranışı sağlamaz. Projeyi sunun, gösterilen
`http://127.0.0.1:8000/` adresini açın ve Network panelinde modül isteklerini görün.

## 1.3 Modül belirticisi çözümlenir

`./model.js`, içe aktaran modülün URL'sine göre çözümlenen göreli URL'dir.
`/src/model.js` origin köküne görelidir; tam URL mutlaktır. `date-fns` gibi yalın
ad, import map veya paket çözümleyen araç ister. Tarayıcı, yalnızca `node_modules`
klasörü bulunduğu için bu klasörü aramaz.

<!-- figure:module-specifier-resolution -->

Şekil 7.2, yazım ile anlamı veren çözümleyiciyi ayırır. Yerel tarayıcı importunda
dosya uzantısını yazın; araç kabul ediyor diye yerel tarayıcının bilmediği kurala
bağımlı olmayın.

## 1.4 Canlı binding, tek değerlendirme ve yan etki

Import, kopya değil dışa aktarılan binding'in canlı ve salt okunur görünümüdür.
Exporter bir `let` değerini değiştirirse importer güncel değeri görür; importer
import adına atama yapamaz. Çözümlenen modül bir grafik içinde bir kez
değerlendirilir. Bu nedenle üst düzey kod ortak yan etkidir. İşlevleri ve veriyi
dışa aktarın; dinleyici, ağ isteği ve ilk çizimi giriş modülü başlatsın.

İki modül birbirini içe aktarırsa döngü oluşur. Dil bunu desteklese de bir binding
başlatılmadan gözlenebilir. Ortak tür ve saf işlevleri üçüncü, daha alt düzey bir
modüle taşımak çoğu zaman daha açıktır.

Statik import değerlendirmeden önce bulunur. `import("./details.js")` ise promise
döndüren çalışma zamanı ifadesidir; gerçekten isteğe bağlı kod için kullanılır.
Modül üst düzeyindeki `await`, ona bağlı bütün dalın değerlendirilmesini
geciktirebilir. Kullanıcı ilerleme görmeliyse girişte açık yükleme durumu kurun.

## 1.5 Yükleme tek işlem değil, bir işlem hattıdır

Tarayıcı modül girişini gördüğünde yalnızca bir dosyayı indirmez. Giriş URL'sini
çözümler, modül getirme kurallarıyla kaynağı alır, sözdizimini parse eder, statik
bağımlılıkları bulur, bu modülleri de çözüp getirir, içe aktarılan adları dışa
aktarılan binding'lere bağlar ve grafiği bağımlılık sırasına göre değerlendirir.
Bu aşamalar çoğu derste **yükle, bağla ve değerlendir** diye özetlenir. Özet
yararlıdır; fakat yüklemenin çözümleme, ağdan alma ve parse etmeyi de kapsadığı,
bağlamanın ise normal üst düzey ifadeler çalışmadan önce adları birleştirdiği
unutulmamalıdır.

- `404 Not Found`, yanlış JavaScript medya türü veya Cross-Origin Resource
  Sharing (CORS - Kaynaklar Arası Kaynak Paylaşımı) reddi, değerlendirme
  başlamadan grafiği durdurabilir.
- Bir bağımlılıktaki sözdizimi hatası, giriş dosyası doğru olsa bile girişi
  çalıştırmayabilir.
- Eksik named export, bağlama hatasıdır: dosya gelmiş, fakat istenen ad
  bağlanamamıştır.
- Üst düzey kodun fırlattığı exception değerlendirme hatasıdır; Network satırının
  yeşil olması bu aşamanın geçtiğini kanıtlamaz.

İlk başarısız ağ isteğiyle ilk Console tanısını birlikte okuyun. `200` durum
kodu, yalnızca baytların geldiğini kanıtlar; parse, bağlama ve değerlendirmeyi
kanıtlamaz.

9.1 numaralı bölümde bu aşamaları doğrudan tarayıcıda çalışan
bir modül grafiğinde deneyebilir ve seçilen modülün hangi
noktada çalışmaya başladığını görebilirsiniz.

## 1.6 Import map, tarayıcı bağımlılığına bilinçli ad verir

Yerel tarayıcı importları normalde URL benzeri belirtici ister. **Import map**,
yalın veya önekli adı URL'ye eşleyen HTML içindeki JSON nesnesidir.

```html
<script type="importmap">
{
  "imports": {
    "campus-model": "./model.js",
    "campus/": "./modules/"
  }
}
</script>
<script type="module" src="./main.js"></script>
```

Bundan sonra `import { seatsRemaining } from "campus-model"` ifadesi
`./model.js` dosyasına; `import "campus/cards.js"` ise önek eşlemesine gider.
Import map'i ona ihtiyaç duyan modül scriptlerinden önce yerleştirin. Import map
paket kurmaz, bütünlük denetlemez, TypeScript dönüştürmez ve bir bağımlılığı
güvenilir yapmaz; yalnızca çözümlemeyi değiştirir.

## 1.7 Ön yükleme, yan etki importu ve diğer modül türleri

`<link rel="modulepreload" href="./model.js">`, grafiğin normal keşfi o dosyaya
ulaşmadan önce tarayıcıdan dosyayı hazırlamasını isteyebilir. Bu bir performans
ipucudur, `import` yerine geçmez; gereksiz kullanım bant genişliğini boşa harcar.

`import "./telemetry.js"`, dışa aktarılan bir adı bağlamadan dosyanın
değerlendirilmesini isteyen yan etki importudur. Kayıt veya başlatma amacı açıkça
belgelenmiş dosyalarda kullanın. Gizli yan etkiler test, tree shaking ve çalışma
sırasını zorlaştırır.

Destekleyen ortamlarda JSON modülü bir import attribute ile alınabilir:

```js
import settings from "./settings.json" with { type: "json" };
```

Destek ve host kuralları güncellemeye duyarlıdır. Ders, dış JSON için güven
sınırını görünür kıldığı için `fetch` ve çalışma zamanı doğrulamasını kullanmaya
devam eder. Kararlı ilke şudur: belirticinin anlamını etkin hostun çözümleyicisi
verir; çözümlemenin başarılı olması verinin uygulama sözleşmesine uyduğunu
kanıtlamaz.

---

# 2. Paketler, npm ve yeniden üretilebilirlik

Güncel belgelerde ürün adı **npm** biçiminde kullanılır. Paket, üst veriyle
tanımlanan dizindir; modül tek kod birimidir; proje birçok pakete bağımlı özel bir
paket olabilir; registry ise paket sürümlerini dağıtan hizmettir.

## 2.1 `package.json` proje sözleşmesidir

```json
{
  "name": "web-programming-coursework-2026-fall",
  "private": true,
  "type": "module",
  "scripts": {
    "typecheck:week07": "tsc -p labs/solutions/week-07/tsconfig.json",
    "build:week07": "vite build labs/solutions/week-07"
  }
}
```

`private: true` yanlışlıkla yayımlamayı önler. `type: module`, Node.js'in `.js`
dosyalarını ECMAScript modülü olarak yorumlamasını sağlar. Scriptler projeye özel,
incelenebilir komut sözlüğüdür ve yerel kurulu araç sürümünü çalıştırır.

## 2.2 Bildirim, kilit ve kurulu ağaç farklıdır

<!-- figure:package-lock-install -->

**Tablo 7.3 - Paket yapıtlarının görevleri**

| Yapıt | Commit edilir mi? | Elle düzenlenir mi? | Görev |
|---|---:|---:|---|
| `package.json` | evet | evet | doğrudan gereksinim, komut ve üst veri |
| `package-lock.json` | evet | normalde hayır | tam çözümleme ve bütünlük kanıtı |
| `node_modules/` | hayır | hayır | üretilmiş yerel kurulum |
| `dist/` | politikaya bağlı | hayır | yayımlanabilir derleme çıktısı |

Şekil 7.3'te bildirim izin verilen gereksinimleri, kilit dosyası tam grafiği,
`node_modules` ise üretilen kurulumu gösterir. Kilit dosyasını silmek temizleme
değildir; aralıkları yeniden çözümletip farklı transitif sürümler seçtirebilir.

## 2.3 SemVer aralıklarını okuyun

SemVer `major.minor.patch` biçimindedir. Patch uyumlu düzeltme, minor uyumlu
özellik, major ise kırıcı değişiklik iddiasıdır; matematiksel garanti değildir.

**Tablo 7.4 - Yaygın npm sürüm belirtimleri**

| Belirtim | `1.4.2` için anlam | Kullanım |
|---|---|---|
| `1.4.2` | yalnız bu sürüm | yeniden üretilebilir ders zinciri |
| `~1.4.2` | `1.5.0` altındaki patch sürümleri | aynı minor içi düzeltme |
| `^1.4.2` | `2.0.0` altındaki sürümler | uyumlu minor ve patch |
| `>=1.4.2 <2` | açık aralık | sınırı görünür kılmak |

`npm install`, bağımlılığı bilinçli değiştirirken bildirim ve kilidi güncelleyebilir.
Temiz notlandırma veya otomasyon ortamında `npm ci`, uyumlu kilidi değiştirmeden
yeniden kurar ve sapmada başarısız olur.

## 2.4 Bağımlılık bir güven kararıdır

Kurulum yaşam döngüsü scripti çalıştırabilir; kod geliştirme hesabının
yetkileriyle yürüyebilir. Gereklilik, bakım, sahiplik, lisans, transitif boyut,
güvenlik bildirimleri ve değiştirme maliyetini inceleyin.

<!-- figure:dependency-trust-gate -->

Şekil 7.4 bir kabul kapısıdır. `npm audit` tek kanıttır; sıfır bulgu güvenli veya
iyi niyetli kodu kanıtlamaz. Bildirim ve kilit değişikliklerini aynı committe
inceleyin. Parola, token ve özel anahtarı paket üst verisine, istemci kaynağına
veya `VITE_` değerine koymayın.

## 2.5 Bağımlılık alanları farklı ilişkileri açıklar

Her paketi aynı başlık altında tutmak dağıtım ve uyumluluk kararını gizler.

**Tablo 7.5 - npm bağımlılık alanları ve yanıtladıkları soru**

| Alan | Yanıtladığı soru | Campus Hub örneği |
|---|---|---|
| `dependencies` | Dağıtılmış uygulama çalışma zamanında bu pakete ihtiyaç duyar mı? | sunucuda kullanılan doğrulama kitaplığı |
| `devDependencies` | Yalnız geliştirme, denetim, test veya build için mi gerekir? | TypeScript, ESLint, Prettier ve Vite |
| `peerDependencies` | Paketi kullanan proje uyumlu bir host kitaplığı sağlamalı mı? | Vite sürüm aralığı için yazılmış eklenti |
| `optionalDependencies` | Paket kurulamazsa belgeli fallback ile devam edilebilir mi? | platforma özel isteğe bağlı iyileştirme |

Tablo 7.5'teki alan, popülerliğe göre değil paketin dağıtım mimarisindeki gerçek
rolüne göre seçilir.

Alan, kodun güvenilirliğini belirlemez; paketin mimaride nasıl yer aldığını
bildirir. Ön uç üretim kodu bir `devDependency` ile bundle edilebilir. Sunucu
çalışma zamanı bağımlılığı ise sunucunun başladığı ortamda bulunmalıdır.

## 2.6 Paket bütün klasörünü değil, genel arayüzünü sunar

Paket yazarı `exports` ile genel giriş noktalarını belirleyip tüketicinin özel
dosyalara bağlanmasını engelleyebilir. `imports`, `#` ile başlayan paket içi
takma adlar tanımlar. Koşullu export, ECMAScript Module (ESM) ve CommonJS gibi
ortamlar için farklı giriş seçebilir. Yanlış koşul, paketin bir araçta çalışıp
başka araçta bozulmasına yol açabilir.

Node.js ile tarayıcı bundler'ı farklı hostlardır. Kök paketteki
`"type": "module"`, Node'un `.js` yorumunu belirler; tarayıcı HTML kurallarını
değiştirmez. CommonJS, `require` ve `module.exports` kullanır. Vite birçok eski
bağımlılığı uyarlayabilse de uygulama kaynağı tek bilinçli modül modeli
kullanmalıdır.

## 2.7 Grafiği kanıtla inceleyin ve bakımını yapın

```powershell
npm ls --depth=0
npm explain typescript
npm outdated
npm audit
npm sbom --sbom-format cyclonedx
```

`npm ls` kurulu üst düzey ağacı, `npm explain` paketin neden bulunduğunu,
`npm outdated` kurulu/istenen/registry sürümlerini, `npm audit` advisory
eşleşmelerini gösterir. `npm sbom`, güvenlik ve lisans çalışması için Software
Bill of Materials (SBOM - Yazılım Malzeme Listesi) üretir. Bu komutların hiçbiri
güncellemenin doğru olduğunu kendi başına kararlaştırmaz. Sürüm notlarını okuyun,
tam kanıt hattını çalıştırın ve bildirim ile kilit farkını birlikte inceleyin.

Kurulumda lifecycle scriptleri çalışabileceği için bunları ayrıca değerlendirin.
`npm ci --ignore-scripts` belirli bir tehdit modelinde çalıştırmayı azaltabilir;
ancak yerel bileşen derleyen meşru paketleri eksik bırakabilir. Bayrağın hangi
riski azalttığını ve hangi işlevi değiştirdiğini belgeleyin.

---

# 3. Araç zinciri ayrı iddialar üretir

**Tablo 7.6 - Araç, soru ve sınır**

| Araç | Yanıtladığı soru | Kanıtlamadığı şey |
|---|---|---|
| Prettier | Kaynak ortak biçimde mi? | doğruluk |
| ESLint | Yapılandırılmış kural ihlali var mı? | çalışma zamanı davranışı |
| TypeScript | Görülebilen kullanımlar türce uyumlu mu? | dış veri geçerliliği |
| birim testi | Bu girdilerde davranış doğru mu? | bütün girdiler |
| Vite geliştirme sunucusu | Geliştirme grafiği sunuluyor mu? | üretim derlemesi |
| üretim derlemesi | Dağıtılabilir varlık üretilebiliyor mu? | gereksinimlerin tamamı |
| tarayıcı incelemesi | Bütünleşik arayüz burada çalışıyor mu? | her kullanıcı ve tarayıcı |

<!-- figure:toolchain-evidence-lanes -->

Şekil 7.5'te şeritler birbirinin yerine geçmez. “Typecheck geçti” demek testin,
derlemenin veya tarayıcı incelemesinin geçtiği anlamına gelmez.

## 3.1 Vite geliştirme ve üretim yolları

Vite geliştirmede giriş HTML'ini sunar, istenen modülleri dönüştürür ve Hot
Module Replacement (HMR - Sıcak Modül Değişimi) ile hızlı geri bildirim sağlar.
`vite build` ise varlık grafiğini izleyip eniyilenmiş statik dosyalar üretir.

<!-- figure:vite-dev-build -->

Şekil 7.6'nın iki yolu aynı kaynaktan başlar; biri geri bildirim, diğeri dağıtım
için eniyilenir. Bir terminalde `npm run serve:week07:solution` çalışırken o
terminal sunucu işini yürütür. Depo kökünde açılan ikinci terminal test ve
derleme komutlarına açık kalır.

`import.meta.env` üzerinden kullanılan `VITE_` önekli değerler tarayıcı paketine
girebilir ve kullanıcı tarafından okunabilir. Bunlar yapılandırmadır, sır değildir.
Sunucu sırrının sınırı Bölüm 8'de kurulacaktır.

Kaynak haritası, üretilen konumu özgün kaynak konumuna bağlar. Tarayıcı JavaScript
çalıştırırken Developer Tools TypeScript satırını gösterebilir. Harita TypeScript'i
tarayıcıda çalıştırmaz ve kaynak ayrıntısı açığa çıkarabilir; üretim politikası
bilinçli seçilmelidir.

## 3.2 Dönüştürme, transpile, bundle ve minify aynı şey değildir

- **Transform**, kaynağı başka gösterime çevirir; TypeScript tür sözdizimini
  silmek buna örnektir.
- **Transpile**, ilişkili dil seviyeleri arasında kaynak-kaynağa çeviridir.
- **Bundling**, modül ve varlık grafiğini izleyip dağıtılabilir chunklar üretir.
- **Tree shaking**, statik analizle kullanılmadığı kanıtlanan exportları kaldırır;
  yan etki ve dinamik davranış bu işlemi sınırlar.
- **Minification**, davranışı koruyarak ad ve sözdizimini küçültür.

İçerik hash'i taşıyan dosya adı cache invalidation sağlar: içerik değişince ad da
değişir. Brotli veya gzip aktarım sıkıştırmasıdır ve minification'dan farklıdır.

## 3.3 Vite tarayıcı modelini değiştirmeden geliştirmeyi hızlandırır

Vite, yalın paket importlarını tarayıcının alabileceği URL'lere çevirir ve
geliştirmede bağımlılıkları önceden bundle eder. HMR kabul edilen modül sınırını
tam sayfa yenilemeden güncelleyebilir; uygulama durumunun kalıcılığını garanti
etmez. Üst düzey dinleyici ve mutable singleton kullanan modül temizlenmezse
güncellemeler boyunca farklı davranabilir.

Vite `.ts` dosyasını dönüştürür, fakat bütün grafiği tür denetiminden geçirmez.
Tek dosya dönüşümü ile grafiğin tamamını gerektiren typecheck farklı işlerdir;
bu yüzden `vite build` ile `tsc --noEmit` ayrı kapılardır.

## 3.4 Varlık, base path ve source-map politikası

Import edilen görsel build grafiğine katılır ve hash alabilir. Public klasöründeki
dosya sabit adla kopyalanır; yalnız gerçekten sabit URL gerektiğinde kullanılmalıdır.
Dağıtım `base` değeri sitenin sunulduğu alt yolla uyuşmazsa doğru build yanlış
kökten varlık ister.

Geliştirme source map'i tanıyı kolaylaştırır. Üretimde genel map özgün kaynak ve
yorumları açığa çıkarabilir; özel map yalnız yetkili hata çözümleme servisine
verilebilir; map olmaması stack trace'i zorlaştırır. Kararı bilinçli verin ve
geliştirme sunucusu yerine dağıtılmış çıktıyı sınayın.

---

# 4. TypeScript, JavaScript'i çalışmadan önce denetler

TypeScript, JavaScript'e statik tür sistemi ve araçlar ekler. Denetleyici kaynağı
çözümler; dönüştürme yalnız tür sözdizimini siler; tarayıcı JavaScript'i çalıştırır.

<!-- figure:typescript-erasure -->

Şekil 7.7 iki yanılgıyı düzeltir: interface çalışma zamanında nesne oluşturmaz;
Fetch sonucuna tür yazmak ağdan gelen baytları doğrulamaz.

## 4.1 Önce çıkarım, sınırda açıklama

```ts
const title = "Accessible Web Studio";
const categories = ["academic", "community", "career"] as const;
type Category = (typeof categories)[number];
```

`as const`, literal değerleri ve salt okunur yapıyı korur. `Category`, üç literal
string'in union'ıdır. Açık yerel değeri çıkarıma bırakın; genel işlev, boş
koleksiyon ve dış sınırda açıklama ekleyin.

```ts
interface EventRecord {
  readonly id: string;
  title: string;
  category: Category;
  capacity: number;
  registered: number;
  location?: string;
}
```

`readonly`, denetim sırasında bu referans üzerinden atamayı engeller; çalışma
zamanı nesnesini dondurmaz. `location?` özelliğin bulunmayabileceğini söyler.
Interface nesne sözleşmesinde; type alias union, tuple ve hesaplanmış türlerde
genellikle açıktır. Seçim evrensel üstünlük değil anlam ve ekip kuralıdır.

## 4.2 İşlev sonucu, `void`, `never` ve promise

```ts
function seatsRemaining(event: EventRecord): number {
  return Math.max(0, event.capacity - event.registered);
}
function announce(message: string): void { console.info(message); }
function fail(message: string): never { throw new Error(message); }
```

`void`, anlamlı sonuç kullanılmamasını; `never`, normal tamamlanma olmamasını
anlatır. `async` işlevin sonucu daima promise olduğundan etkinlik dizisi üreten
işlev `Promise<readonly EventRecord[]>` döndürür.

## 4.3 Union ve daraltma

```ts
function messageOf(error: unknown): string {
  if (error instanceof Error) return error.message;
  if (typeof error === "string") return error;
  return "Bilinmeyen hata";
}
```

`typeof`, eşitlik, `in`, `instanceof` ve tür predicate'i kanıt sağlayıp union'ı
daraltır. Truthiness, `0`, `""` veya `false` geçerli olduğunda yanıltıcıdır. `unknown`
her değeri alır ama kullanımdan önce kanıt ister; `any` denetimi kapatıp hatayı
yayabilir. `value as EventRecord` assertion'ı çalışma zamanı testi değildir.

## 4.4 Ayırt edilen union yasal durumları modeller

```ts
type LoadState =
  | { kind: "loading" }
  | { kind: "ready"; events: readonly EventRecord[] }
  | { kind: "empty" }
  | { kind: "error"; message: string };
```

<!-- figure:discriminated-union -->

Şekil 7.8'de `kind` alternatifleri ayırır. Hazır durum etkinlik, hata durumu ileti
taşımak zorundadır. Kapsamlı `switch` kalan olanaksız değeri `never` kabul eden
işleve yollar. Yeni durum eklendiğinde güncellenmeyen her switch görünür olur.

## 4.5 Yapısal türleme ve generic ilişki

TypeScript sınıf kimliği yerine uyumlu yapıyı karşılaştırır. Gerekli özellikleri
taşıyan nesne interface'i karşılayabilir. Bu, çalışma zamanı nesnesinin
doğrulandığı anlamına gelmez.

```ts
function indexBy<T, K extends PropertyKey>(
  values: readonly T[],
  keyOf: (value: T) => K,
): Map<K, T> {
  return new Map(values.map((value) => [keyOf(value), value]));
}
```

Generic, girdi ile sonuç ilişkisini korur. Etkinlik ve `event.id` verildiğinde
sonuç `Map<string, EventRecord>` olur. Yalnız süs olan, ilişki korumayan tür
parametresi eklemeyin. `keyof`, indexed access ve `Pick`, `Omit`, `Partial`,
`Readonly`, `Record`, `Parameters`, `ReturnType` gibi utility türler mevcut
sözleşmeden yeni tür türetir; iş kurallarının yerine geçmez.

## 4.6 DOM ve null olasılığı

`document.querySelector` öğe bulunmayabileceği için `null` döndürebilir.

```ts
function requireElement<T extends Element>(selector: string): T {
  const element = document.querySelector<T>(selector);
  if (!element) throw new Error(`Gerekli öğe bulunamadı: ${selector}`);
  return element;
}
```

Generic argüman da çalışma zamanı HTML denetimi değildir. Seçici linki bulurken
`HTMLButtonElement` yazmak onu düğmeye dönüştürmez. Varsayımı açık ve incelenebilir
tutun.

## 4.7 Literal genişleme, `as const` ve `satisfies`

`let category = "academic"` yeniden atanabileceği için çoğunlukla `string`
türüne genişler. `as const`, literal üyeleri ve readonly yapıyı korur.
`satisfies`, kullanışlı çıkarımı değiştirmeden uyumluluğu denetler:

```ts
const view = {
  category: "academic",
  pageSize: 6,
} as const satisfies { category: Category; pageSize: number };
```

Annotation “bu değeri bildirilen tür olarak ele al” der. `satisfies`, “çıkarılan
değer bu kısıtı karşılıyor mu?” diye denetler. Assertion ise “programcıya güven”
der ve kanıt üretmez.

## 4.8 Optional, null ve doğru fallback

Katı null denetiminde `string`, `string | undefined` ve `string | null` farklı
sözleşmelerdir. Optional chaining yalnız `null` veya `undefined` değerinde
durur. `location ?? "Daha sonra açıklanacak"`, `""` ve `0` gibi anlamlı falsy
değerleri korur; `||` korumaz. Yokluk, açık `null`, boş string ve sıfırın alan
anlamını belirlemeden operatör seçmeyin.

Intersection gereksinimleri birleştirir:
`EventRecord & { distanceKm: number }` iki yapıyı da ister. Çelişkili intersection
bir özelliği `never`a düşürebilir; daha karmaşık tür sözdizimi yanlış alan
modelini düzeltmez.

## 4.9 `unknown` güvenli üst, `never` olanaksız kalandır

Her değer `unknown`a atanabilir; kanıt olmadan kullanılamaz. `never`, hiçbir
değerin mümkün olmadığı durumu temsil eder ve exhaustiveness denetiminde işe
yarar. `any` ikisi de değildir; denetimi iki yönde kapatır. Catch değişkenini de
`unknown` sayın; fırlatılan değer mutlaka `Error` değildir.

## 4.10 Overload, callback ve işlev uyumluluğu

Tek uygulama alternatifleri benzer işliyorsa union parametre kullanın. Farklı
girdi biçimleri farklı sonuç türü gerektiriyorsa overload imzaları yararlı olur.
Uygulama imzası bütün overloadları güvenle işlemeli, fakat çağıranın gördüğü
genel sözleşme değildir.

Değer döndüren bir işlev, çağıranın sonucu yok saydığı `void` callback yerine
kabul edilebilir. Bu, açıkça `(): void` diye bildirilen sonucu daha sonra veri
olarak kullanabileceğiniz anlamına gelmez. Olay handler'ı ile veri dönüşüm
sözleşmesini ayırın.

## 4.11 Türleri tek kaynaktan türetin

```ts
type EventKey = keyof EventRecord;
type EventId = EventRecord["id"];
type EditableEvent = Pick<EventRecord, "title" | "category" | "description">;
type FieldErrors<T> = { [K in keyof T]?: string };
type ChangeEventName = `event:${"created" | "updated" | "deleted"}`;
```

Indexed access, `keyof`, mapped type, conditional type ve template literal type
gerçek ilişkiyi koruduğunda yinelenen bildirimi önler. Hesaplanmış tür, yerine
geçtiği küçük sözleşmeden daha zor okunuyorsa ara türe ad verin veya sözleşmeyi
doğrudan yazın.

## 4.12 Declaration dosyası ve `@types`

`.ts` dosyası tür ve çalışan uygulama içerebilir. `.d.ts` declaration dosyası
yalnız tür ve değerleri tanımlar; JavaScript üretmez. TypeScript, JavaScript ve
DOM API'leri için standart declaration'lar sağlar. Paket kendi türlerini
sunabilir; sunmuyorsa `@types/node` gibi DefinitelyTyped paketleri kullanılabilir.

Declaration, çalışma zamanı kodu hakkında verilen sözdür; doğrulama değildir.
Yanlış declaration güvensiz kodu geçerli gösterebilir. TypeScript 6'da global tür
paketleri `types` ile açıkça listelenir. Hafta 7, test ve Vite yapılandırması Node
API'lerini kullandığı için `"node"` yazar. DOM türleri ise `lib` üzerinden gelir.

## 4.13 Tür çözümleme çalışma zamanı hostunu modellemelidir

Checker hem importun türünü bulmalı hem de yayımlanan belirticinin JavaScript'in
çalıştığı yerde çözüleceğini öngörmelidir. Bu Vite uygulamasındaki
`moduleResolution: "Bundler"`, paket `exports` alanını ve bundler belirticilerini
modeller. Node uygulaması `NodeNext` kurallarına ihtiyaç duyabilir. “Düzenleyici
türü buldu” ile “runtime modülü buldu” ilişkili fakat ayrı iddialardır.

Normal değerlerde boxed `String`, `Number`, `Boolean`, `Symbol` ve `Object`
yerine küçük harfli primitive ve açık nesne yapısı kullanın. Küçük,
serileştirilebilir string kümesinde enum yerine literal union çoğunlukla daha
yalındır; enum ek bir çalışma zamanı gösterimi getirir.

---

# 5. Çalışma zamanı verisi türünü kazanmalıdır

`response.json()` JSON'u JavaScript değerine dönüştürür. Sunucu, cache veya fixture
başka yapı gönderebilir. Değeri önce `unknown` kabul edin.

```ts
function isRecord(value: unknown): value is Record<string, unknown> {
  return typeof value === "object" && value !== null;
}

function isEventRecord(value: unknown): value is EventRecord {
  return isRecord(value)
    && typeof value.id === "string"
    && typeof value.title === "string"
    && typeof value.capacity === "number";
}
```

`value is EventRecord` bir tür predicate'idir; çalışan boolean testini statik
daraltmaya bağlar. Eksik predicate'i doğru yapmaz; uygulamanın dayandığı bütün
alan ve invariantlar gerçekten sınanmalıdır.

<!-- figure:unknown-validation-boundary -->

Şekil 7.9'da parse temsil biçimini değiştirir; doğrulama uygulama sözleşmesini
kurar; ancak bundan sonra alan ve görünüm kodu `EventRecord[]` kabul eder.

## 5.1 İyi doğrulama hatanın yolunu ve nedenini açıklar

Boolean predicate daraltmaya yeter, fakat kullanıcı ve geliştirici desteği için
zayıftır. Üretim parser'ı `events[2].capacity` gibi yolu, beklenen sözleşmeyi ve
gözlenen türü belirtmeli; gizli payload'ı loglamamalıdır. İç içe nesneler,
diziler, tarihler, sayı aralıkları, alanlar arası invariantlar ve bilinmeyen ek
özellikler için açık politika gerekir.

Parse ile coercion farklıdır. HTML formunda `"36"` değerini `36`ya çevirmek
uygun olabilir; bozuk servis yanıtını sessizce dönüştürmek API hatasını gizler.
Önce yapıyı doğrulayın, sonra yalnız alan izin veriyorsa normalize edin. Schema
kitaplığı statik tür türetebilir; schema yine de incelenmeli, olumlu ve olumsuz
fixturelarla sınanmalı, API sözleşmesiyle sürümlenmelidir.

## 5.2 Doğrulama, sanitization ve authorization farklıdır

Doğrulama sözleşme uyumunu, sanitization belirli sink için tehlikeli içeriği
değiştirmeyi, authorization ise aktörün işleme yetkisini sorar. Geçerli etkinlik
JSON'u kendiliğinden güvenli HTML değildir; geçerli kimlik de izin vermez.

---

# 6. Yapılandırmayı bilinçli okuyun

**Tablo 7.7 - Hafta 7 TypeScript seçenekleri**

| Seçenek | Verilen karar |
|---|---|
| `target: ES2023` | dönüşüm sonrası varsayılan JavaScript seviyesi |
| `lib: [ES2023, DOM, DOM.Iterable]` | tarayıcı kaynağının standart API'leri |
| `module: ESNext` | modern modül sözdizimini Vite için koru |
| `moduleResolution: Bundler` | bundler odaklı import çözümleme |
| `strict: true` | katı denetim ailesini aç |
| `noUncheckedIndexedAccess` | kaçırabilecek index sonucuna `undefined` ekle |
| `exactOptionalPropertyTypes` | yokluk ile açık `undefined` değerini ayır |
| `verbatimModuleSyntax` | değer importunu koru, tür importunu açık yaz |
| `types: [node]` | yalnız gerekli paket global declaration'larını ekle |
| `noEmit: true` | `tsc` denetlesin, varlığı Vite üretsin |

Tablo 7.7'yi tek bir tarayıcı ve bundler ortamı olarak okuyun. Özellikle
`module`, `moduleResolution`, `target`, `lib` ve `types` birbirinin anlamını
etkileyebilir.

`import type`, importun silineceğini ve çalışma zamanı değeri olmadığını açıklar.
Tarayıcı ve Node testleri farklı globallere ihtiyaç duyduğunda ayrı
yapılandırmalar kurulabilir; gerçek ortam ayrımı oluşmadan gereksiz çoğaltmayın.

`isolatedModules` veya daha katı `erasableSyntaxOnly`, dosyaları tek tek
dönüştüren zincirlerde güvenlik sağlar. `useUnknownInCatchVariables`,
`noFallthroughCasesInSwitch`, `noImplicitOverride` ve
`noPropertyAccessFromIndexSignature`, ekibin riskine uyduğunda yararlı
politikalardır. En katı dosyayı kopyalayıp bütün tanıları bastırmayın; her kuralın
koruduğu invariantı anlayın.

`skipLibCheck`, build süresini azaltmak için declaration içini atlar; uygulama
kodunu atlamaz. Çelişen kitaplık declaration'larını gizleyebileceğinden sürüm
uyuşmazlığını araştırmadan evrensel çözüm saymayın.

---

# 7. Güvenli JavaScript-TypeScript geçişi

1. Önce test ve tarayıcı kanıtını yeşil duruma getirin.
2. Katı yapılandırma ekleyin.
3. Küçük bir saf modülü `.js` dosyasından `.ts` dosyasına taşıyın.
4. Açık tür eklemeden önce çıkarımı gözleyin.
5. Genel girdi ve çıktıları türleyin.
6. Çağıranları `any` ile susturmak yerine kanıtla onarın.
7. Dış değerleri `unknown` doğrulamasından geçirin.
8. Checker, lint, test, build ve tarayıcı incelemesini ayrı çalıştırın.
9. Küçük ve açıklanabilir değişikliği commit edin.

`allowJs` ve `checkJs` kademeli geçişte JavaScript'i denetleyebilir. Toplu
assertion ve yaygın `any`, geçişin üretmesi gereken kanıtı siler.

`// @ts-expect-error`, yalnız bilinen tanıyı özellikle üretmesi gereken olumsuz
tür testinde kullanılmalıdır. Beklenen hata yok olursa directive de başarısız
olur. `// @ts-ignore`, hata kalsa da kalmasa da sessizce bastırdığı için nadiren
uygundur. Her iki durumda gerekçeyi yazın ve önce sınırı yeniden tasarlamayı
düşünün. Geçiş, tanı sayısı azaldığında değil; çalışma davranışı, genel sözleşme,
test ve build doğru kaldığında tamamlanır.

9.2 numaralı bölüm geçişin daha erken bir adımını gösterir.
Tarayıcı aynı yerel modülü çalıştırmaya devam ederken mevcut
JavaScript koltuk modelini TypeScript ile denetleyebilirsiniz.

---

# 8. Yönlendirilmiş laboratuvar: tür güvenli Campus Hub

Çalışma `labs/week-07`, başlangıç `labs/starters/week-07`, çözüm ise
`labs/solutions/week-07` altındadır.

## 8.1 Kök dizini ve kurulumu doğrulayın

```powershell
Get-Location
Get-ChildItem package.json, package-lock.json
npm ci
```

İki dosyayı görmelisiniz. Engine uyarısı, Node sürümünün proje aralığı dışında
olduğunu bildirir; değerlendirmede göz ardı etmeyin. Belgelenen sürümü kurun,
terminali yeniden açın ve `node --version` ile doğrulayın.

## 8.2 Grafiği okumadan kod yazmayın

`index.html`, `main.ts`, `types.ts`, `boundary.ts`, `model.ts` ve
`model.test.ts` dosyalarının her biri için bir sorumluluk cümlesi yazın. Şekil
7.1'deki okları izleyip tarayıcının isteyeceği modülleri tahmin edin.

## 8.3 Sınırı, alan işlemlerini ve durumu tamamlayın

`Category` türünü readonly listeden türetin. `isEventRecord` ve `parseEvents`
işlevlerini tamamlayın; `capacity` alanı string olan olumsuz test ekleyin.
`seatsRemaining`, `filterEvents` ve generic `indexBy` işlevlerini tamamlayın.

```powershell
npm run test:week07:unit
```

Dört testin geçtiğini görmelisiniz. Sonra `render` içindeki her union durumunu
işleyin ve `assertNever` varsayılanını koruyun.

## 8.4 Her kanıt şeridini ayrı çalıştırın

```powershell
npm run typecheck:week07
npm run lint:week07
npm run format:week07:check
npm run test:week07:unit
npm run build:week07
```

Yalnız bir komut geçtiyse “bütün denetimler geçti” demeyin. Her satırın Tablo
7.6'da hangi iddiayı desteklediğini yazın.

## 8.5 Tarayıcı ve Network kanıtı

```powershell
npm run serve:week07
```

Sunucu terminalini açık bırakın ve `http://127.0.0.1:8000/` adresine gidin.
Developer Tools içinden **Network** panelini açıp sayfayı yenileyin. Giriş ve
bağımlı modül isteklerini inceleyin; kategori seçimini klavyeyle sınayın.

<!-- media:week-07-browser-output -->

Şekil 7.10, test edilmiş çözümün gerçek tarayıcı çıktısıdır. Derlemeden sonra
`labs/solutions/week-07/dist` klasörünü inceleyin; hash'li dosyaları düzenlemeyin.
Hata varsa kaynak veya yapılandırmayı onarıp yeniden üretin. `node_modules` ve
ders politikasında yok sayılan `dist` commit edilmez.

Depo kökünde aşağıdaki komutları çalıştırın. İkinci komut sunucuyu açık
tutar. Tarayıcıda `http://127.0.0.1:8077/` adresine gidin. Geliştirici
araçlarında **Network** panelini açıp sayfayı yenileyin. İlk istek HTML
belgesini getirir. Giriş betiği etkinlik verisi için ayrı bir istek gönderir.

```text
npm run build:week07
node scripts/serve-static.mjs labs/solutions/week-07/dist 8077
```

Adı `events-` ile başlayan ve `.json` ile biten dosyayı bulun. Yanıtın
durum kodu `200`, ortam türü `application/json` olmalıdır. Dosya içeriği
değiştiğinde adındaki parmak izi de değişir. Belge isteğinin başarılı olması
veri isteğinin de başarılı olduğunu göstermez. Örneğin,
`fetch("./data/events.json")` geliştirme sunucusunda çalışırken veri
dosyası üretim dizinine alınmıyordu. Kaynak kod artık dosyayı açıkça belirtir.

```ts
const assetUrl = new URL("./data/events.json", import.meta.url);
const response = await fetch(assetUrl);
```

`import.meta.url` geçerli modülün adresidir. Tarayıcının adres çubuğunda
gösterilen belge adresiyle aynı olmak zorunda değildir. Vite, kodda açıkça
yazılan göreli yolu tanır ve üretim için yeniden düzenler. Bu laboratuvarda
isteği gözlemleyebilmeniz için dosya ayrı tutulur. Otomatik sunum denetimi
üç giriş sayfasını, betiklerini ve JSON yanıtının kaynak verilerle eşleşmesini
sınar. Tarayıcının veriyi ayrıştırması, doğrulaması ve kartları çizmesi ise
ayrıca gözlemlenmelidir.

Depoyu yeni klonladıysanız derlemeden veya tam test dizisini çalıştırmadan
önce `npm ci` kullanın. Komut, kilit dosyasını değiştirmeden kayıtlı
bağımlılıkları kurar. Hangi kopyayı düzenlediğinize de dikkat edin.
`npm run typecheck:week07` referans çözümü denetler. Kendi öğrenci
kopyanız için `npm exec -- tsc -p labs/week-07/tsconfig.json` komutunu
kullanın. İşiniz bitince sunucuyu Ctrl+C ile durdurun.

Aynı sunucuda `http://127.0.0.1:8000/concepts.html` adresini açın. Bu ikinci,
test edilmiş kanıt sayfası uygulamanın yerine geçmez. Son arayüzde görünmeyen altı
iddia yalıtılır: canlı binding, `satisfies` ile denetlenen literal yapılandırma,
generic anahtar/değer ilişkisi, exhaustiveness, kabul edilen bilinmeyen veri ve
reddedilen bozuk veri. Şekil 7.11, `concepts.ts` kodunun ürettiği gerçek tarayıcı
çıktısını gösterir.

<!-- media:week-07-concepts-output -->

## 8.6 Genişletme laboratuvarı: mühendislik sistemini inceleyin

Her etkinlikte önce tahmin, sonra gözlenebilir kanıt, son olarak açıklama yazın.

1. Network panelinde cache'i bu inceleme için kapatın; `concepts.html` sayfasını
   yenileyip giriş ile bütün çalışma zamanı modüllerini belirleyin. Yalnız silinen
   tür bilgisi sunan `types.ts` dosyasının neden istek olarak görünmeyebileceğini
   açıklayın.
2. Bir göreli belirticiyi geçici olarak yanlış dosya adına çevirin. Hatayı
   çözümleme/getirme, parse, bağlama veya değerlendirme diye sınıflandırıp
   Console ve Network kanıtını yazın; ardından değişikliği geri alın.
3. Bir `increment()` çağrısı daha ekleyin. Görünen sayıyı tahmin edip doğrulayın;
   importun neden snapshot olmadığını açıklayın.
4. Öğrenci kopyasında yapılandırma kategorisine geçersiz bir değer verip
   `npm exec -- tsc -p labs/week-07/tsconfig.json` komutunu çalıştırın.
   İlk tanıyı kaydedin, değeri onarın ve `satisfies`ın dar literal
   çıkarımını neden koruduğunu açıklayın.
5. Mevcut doğrulama kuralını sınayın. Her iki değer negatif olmayan bir tam
   sayı olmalı, `registered` değeri `capacity`yi aşmamalıdır. Dolu etkinliği,
   kesirli değeri ve kapasite aşımını sınayın.
6. Derlemeden sonra `dist` içindeki `index.html`, `concepts.html` ve
   `concepts-tr.html` dosyalarını karşılaştırın.
   Ortak ve sayfaya özel chunkları bulun; hash'li çıktının neden elle
   düzenlenmediğini açıklayın.
7. `npm ls --depth=0`, `npm explain vite` ve kurulu npm sürümünün desteklediği
   SBOM komutunu çalıştırın. Her yapıtın neyi kanıtlayıp neyi kanıtlamadığını
   yazın.
8. İki sayfayı klavye ve yüzde 200 zoom ile sınayın. Okuma sırasını ve durum
   anlamını doğrulayın. Sonra başarısız fetch oluşturarak boş sayfa yerine açık
   hata durumu görüldüğünü kanıtlayın.

Şekil 7.12, araç atölyesini iş birliği içindeki istasyonlar olarak gösterir.
Tarayıcı, tür denetleyicisi, validator, test runner, paket deposu ve build süreci
birlikte kullanılır; hiçbiri bütün özellikleri tek başına kanıtlayan alternatif
değildir.

<!-- media:chapter-07-module-workshop -->

Şekil 7.13 iki güvenlik kapısına odaklanır. TypeScript, çalışmadan önce statik
olarak görülen yanlış kullanımları; çalışma zamanı doğrulaması ise ancak program
çalışırken gelen değerleri denetler. Doğru uygulama iki kapıya da ihtiyaç duyar.

<!-- media:chapter-07-two-safety-gates -->

Şekil 7.14, üretim dizinini sunan statik sunucunun gerçek tarayıcı
çıktısıdır. Hazır durumunu bildiren metni ve üç etkinlik kartını bulun.
Bu gözlemleri Network panelindeki ayrı JSON yanıtıyla karşılaştırın.

<!-- media:week-07-production-output -->

## 8.7 Hangi kanıt çıktı sayılır?

Her kod çiti tarayıcı sayfası üretmez. HTML, CSS ve DOM kodu gerçek tarayıcı
çıktısıyla; saf işlev birim testiyle; bilerek geçersiz TypeScript satırı tam
checker tanısıyla; JSON yapılandırması ise onu okuyan araç ve etkilediği davranışla
kanıtlanabilir. Kural “her çite dekoratif ekran görüntüsü ekle” değildir; “her
çalıştırılabilir iddiayı en doğrudan ve yeniden üretilebilir kanıtla eşleştir”dir.
Şekil 7.10 ve 7.11 tarayıcı kanıtı, laboratuvardaki komut sonuçları terminal
kanıtıdır.

## Laboratuvar tamamlanma ölçütleri

- on iki TODO açıklaması ve uygulaması tamamlanmıştır;
- geçersiz dış veri çalışma zamanında reddedilir;
- genel `any` ve gerekçesiz assertion yoktur;
- her `LoadState` erişilebilir biçimde çizilir;
- typecheck, lint, format, test ve build ayrı ayrı geçer;
- tarayıcı ve Network kanıtı modül grafiğiyle uyuşur;
- kavram kanıtı sayfası beklenen altı sonucu verir;
- genişletme etkinlikleri tahmin, gözlem ve açıklama içerir; ve
- Git farkında kaynak ile kilit bulunur, kurulu bağımlılık bulunmaz.

---

# 9. Hata ayıklama kliniği

**Tablo 7.8 - Belirti, ilk kanıt, onarım ve önleme**

| Belirti | Önce incele | Olası onarım | Önleme |
|---|---|---|---|
| boş sayfa ve modül hatası | Console ve başarısız Network satırı | belirtici, harf durumu veya exportu düzelt | açık uzantı, case-sensitive CI |
| “does not provide an export named” | exporter ve tam import adı | named/default biçimini eşleştir | açık adlandırılmış arayüz |
| import module dışında kullanıldı | HTML `type` veya paket `type` | doğru modül ortamını bildir | tek belgeli giriş yolu |
| paket bulunamadı | dizin, bildirim, kilit, kurulum | kökte `npm ci` | komuttan önce dizin kanıtı |
| peer conflict | tam resolver raporu ve aralıklar | ortak desteklenen sürümü seç | sürümü sabitle ve uyumu incele |
| checker geçiyor, JSON çöküyor | ağ yanıtı ve validator | `unknown` veriyi doğrula | olumsuz sözleşme testi |
| dev çalışıyor, build bozuk | ilk build tanısı | dev-only varsayımı kaldır | build'i zorunlu kapı yap |

Tablo 7.8 kanıtla başlar; çünkü aynı görünen belirti farklı sınır ihlallerinden
doğabilir. Onarımı, kanıt başarısız sınırı gösterdikten sonra seçin.

İlk ihlal edilen sınırdan başlayın. Her şeyi yeniden kurmak kanıtı silebilir ama
nedeni açıklamaz.

---

## 9.1 Yerel modüllerde hata tanılama atölyesi - başarısız aşamayı bulun

Kampüs Portalı'ndaki koltuk önizlemesi, model modülündeki bir
hesaplamayı kullanır. Ziyaretçi **Modülü yükle** düğmesine basar ve
kaç boş koltuk kaldığını görmek ister. Sayı görünmeden önce tarayıcı
iki modülün adresini bulup onları getirmeli, yanıt türlerini kabul
etmeli, kaynak kodun sözdizimini çözümlemeli, içe aktarılan adları
bağlamalı ve kodu çalıştırmalıdır. Bir sayfa boş kaldığında
Tablo 7.8'deki kanıtlarla başlayabilirsiniz. Bu atölyenin düğmeleri,
önizleme başarısız olduğunda da çalışır. Böylece tarayıcının hatadan
önce hangi aşamaya kadar ilerlediğini görebilirsiniz.

Şekil 7.15, başarılı bir içe aktarmanın tarayıcıdaki adımlarını
izler. Tarayıcı `preview.js` kaynağını okurken statik içe aktarma
bildirimini bulur. `../model.js` belirticisi `cases` klasörünün
üstüne çıkar. Bağlama aşaması, `seatsRemaining` adını aynı
adla dışa aktarılan işleve bağlar. Değerlendirme sırasında önizleme
önce bir kayıt bırakır, ardından işlevi çağırır. İçe aktarma
tamamlandığında çağıran kod modülün ad alanına erişir.
Atölye bu ad alanından `available` değerini okur. Değerlendirme
kaydı, modül gövdesinin o satıra ulaştığını gösterir. Daha
sonraki bir ifade yine hata verebilir.
[HTML Standardı, modül işleme](https://html.spec.whatwg.org/multipage/webappapis.html#module-map).
[ECMAScript, kaynak metin modülü kayıtları](https://tc39.es/ecma262/#sec-source-text-module-records).

<!-- figure:native-module-phases -->

Önizleme modülünün tamamı `cases/preview.js` dosyasındadır.
`recordEvaluation()` atölyede gözlem yapmak için bellekteki
bir listeye dosya adını ekler. Model, 12 kişilik kapasite ve
7 kayıt alır, aradaki 5 boş koltuğu döndürür. Şekil 7.16
aynı sekmedeki ikinci tıklamadan sonraki önizlemeyi gösterir.

```javascript
import { recordEvaluation } from "../evidence.js";
import { seatsRemaining } from "../model.js";

recordEvaluation("preview.js");
export const available = seatsRemaining({ capacity: 12, registered: 7 });
```

Atölyenin giriş betiği `main.js`, Hiper Metin İşaretleme Dili
(HTML, *HyperText Markup Language*) sayfasında doğrudan çalışan bir
modüldür. Her düğme işlemi yerel bir modül yolu seçer ve
`await import(path)` çağrısını yapar. Seçilen grafik yüklenemez,
bağlanamaz veya değerlendirilemezse promise reddedilir ve giriş
betiği tarayıcının hata mesajını gösterir. Bu yaklaşım, uygulamada
önizleme gibi isteğe bağlı özellikler için işe yarar. Uygulamanın
giriş modülünün başındaki zorunlu bir statik içe aktarma
başarısız olursa giriş modülünün gövdesi de çalışmayabilir.
[MDN, dinamik import()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/import).

İlk önizleme başarıyla içe aktarıldıktan sonra aynı belge,
aynı çözümlenmiş adrese yapılan yeni bir içe aktarmada
tarayıcının modül eşlemesindeki modülü kullanabilir. Önizlemenin
dışa aktardığı değer hâlâ okunabilir. Üst düzey kayıt satırı ise
bir kez çalışır. Atölyede ikinci tıklama da beş boş koltuk
gösterir ve yeni değerlendirme kaydı sayısı sıfır olur.
Bu gözlem, HTTP önbelleği kullanımından ayrıdır. Network
sekmesi ağ aktarımlarını, değerlendirme listesi ise geçerli
belgede hangi kodun çalıştığını gösterir. Yeni bir belge ve
yeni bir modül grafiği gözlemlemek için sayfayı yeniden yükleyin.

**Laboratuvar.** Ders deposunda `package.json` dosyasını
içeren klasörde bir terminal açın. Şu komutu çalıştırın
ve terminali açık bırakın.

```text
node scripts/serve-static.mjs labs/week-07-modules 8087
```

Chrome veya Edge'de [yerel modül atölyesini](http://127.0.0.1:8087/tr.html)
açın. Denemeler ve test dosyası
[modül atölyesi klasöründedir](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall/tree/main/labs/week-07-modules).
İlk denemeden önce Geliştirici Araçları'nı açıp **Network**
sekmesine geçin. İstek listesinde inceleyeceğiniz dosyayı seçin
ve **Headers** sekmesini açın. **General** bölümünde
**Request URL** ve **Status Code** alanlarını, **Response Headers**
bölümünde ise `Content-Type` başlığını bulun. **Initiator** sütunu
bir bağımlılığı hangi modülün istediğini görmenize yardımcı olur.
Denemeleri karşılaştırırken önceki istekleri listede tutun.
[Chrome Geliştirici Araçları, Network başvurusu](https://developer.chrome.com/docs/devtools/network/reference).

1. **Geçerli önizleme** seçeneğini seçip **Modülü yükle**
   düğmesine iki kez basın. İlk tıklama `cases/preview.js` ile
   onun modelini ister. Beş boş koltuk ve bir yeni değerlendirme
   kaydı görürsünüz. İkinci tıklamada beş boş koltuk görünmeye
   devam eder ve yeni kayıt oluşmaz. Şekil 7.16 ile karşılaştırın.
   Sekmenin listesinde `preview.js` bir kez görünür.
2. **Eksik bağımlılık** seçeneğini çalıştırın. Önce başarıyla
   gelen `missing-dependency.js` isteğini, sonra
   `missing-model.js` için `404` isteğini bulun. İçe aktaran
   dosya gelmiştir ama içindeki bir bildirim eksik dosyayı gösterir.
   Şekil 7.17'de yeni değerlendirme kaydı sıfırdır. İçe aktaran
   dosyadaki yolu inceleyin. Modeli yüklemek için mevcut
   `../model.js` yolunu göstermesi gerekir.
3. **Düz metin olarak gelen JavaScript** seçeneğini çalıştırın.
   `wrong-type.txt` dosyasının yanıt başlıklarına bakın.
   Sunucu `200` durumunu ve `text/plain` türünü gönderir.
   Gövdede JavaScript kaynağı vardır, ancak tarayıcı gövdeyi
   modül olarak kullanmadan önce medya türünü denetler.
   Şekil 7.18'de içe aktarma reddedilir ve gövde değerlendirme
   kaydı bırakmaz. Onarım, sunucunun gönderdiği medya türünü
   düzeltmeli ve içe aktarma adresini sunulan dosyayla uyumlu
   tutmalıdır. `Content-Type` bir HTTP yanıt başlığıdır.
   JavaScript açıklamasını değiştirmek tek başına bu başlığı
   değiştirmez.
   [HTML Standardı, modül betiğinin getirilmesi](https://html.spec.whatwg.org/multipage/webappapis.html#fetch-a-single-module-script).
4. **Yanlış dışa aktarma adı** seçeneğini çalıştırın. İçe
   aktaran dosya `remainingSeats` adını kullanır. Model ise
   `seatsRemaining` adını dışa aktarır. Tarayıcı hatası,
   istenen adı belirtir. Şekil 7.19'da içe aktarma bağlama
   aşamasında reddedilir ve modül gövdesi değerlendirme
   kaydı bırakmaz. **Sources** sekmesinde veya düzenleyicide
   iki adı karşılaştırın. Tarayıcı bir bağlama hatasını
   `SyntaxError` olarak gösterebilir. Aşamayı saptamak için
   eksik dışa aktarma adını belirten mesajı okuyun.
5. **Değerlendirme sırasında hata** seçeneğini çalıştırın.
   Tarayıcı kayıt satırına ulaşır. Model, 12 yer için
   13 kayıt gelince `RangeError` fırlatır. Şekil 7.20'de
   hem yeni değerlendirme kaydı hem reddedilen içe aktarma
   görünür. Bu denemede dosya yolları ve içe aktarma adı
   doğrudur. Geçersiz değerleri işlevin çağrıldığı satıra
   kadar izleyin. Ders deposunun ana klasöründe ikinci bir
   terminal açıp `node --test labs/week-07-modules/modules.test.mjs`
   komutunu çalıştırın. Dört test geçmelidir. Bu testler HTTP
   yanıtlarını ve modül davranışını sınar. Tarayıcı denemesi de
   medya türü denetimini ve Network kanıtını doğrular.

<!-- media:native-module-preview -->

<!-- media:native-module-missing -->

<!-- media:native-module-media -->

<!-- media:native-module-linking -->

<!-- media:native-module-evaluation -->

**Beklenen kanıt.** Her denemenin ilk başarısız aşamasını veya
başarıyla tamamlandığını yazın. Sonucunuzu destekleyen bir
tarayıcı gözlemi belirtin. Eksik dosya bağımlılık getirilirken
başarısız olur. Düz metin kaynağı modül yanıtı denetiminde
durur. Yanlış ad bağlamayı durdurur. Geçersiz koltuk sayıları
değerlendirme başladıktan sonra hata verir. Geçerli
önizlemenin ikinci çalıştırılmasında aynı modül zaten
değerlendirilmiş olduğu için yeni kayıt oluşmaz. Chrome iki
denemede `TypeError` verir. İlkinde başarısız istek,
ikincisinde medya türü bu iki denemeyi ayırt eder.

## 9.2 JavaScript tür denetimi atölyesi - kademeli geçişe hazırlanın

9.1 numaralı bölümdeki koltuk önizlemesi bir JavaScript modeli
içe aktarır. İşlevi çağıran kod, kayıt sayısını yanlışlıkla
`registered: "7"` biçiminde yazabilir. Kodu okuyan kişi burada
bir sayı kastedildiğini anlar, ancak tırnak işaretleri değeri
metne dönüştürür. İşlevin beklediği girdiyi bir JavaScript
belgeleme yorumuyla (JSDoc) açıklayıp TypeScript derleyicisi
`tsc` ile dosyayı denetleyebilirsiniz. Böylece hatayı tarayıcıyı
açmadan görürsünüz.

Şekil 7.21 aynı koltuk hesabına giden iki yolu gösterir.
Denetim sırasında TypeScript, modelin ve onu çağıran kodun
kaynağını inceler. Çalışma sırasında tarayıcı, her istekte
değişebilecek veri alır. Kalan koltukları hesaplamadan önce
hangi değerleri aldığını doğrular. İki yolun da neden gerekli
olduğunu görmek için Şekil 7.22–7.25'i karşılaştırın.
Bütün örnekler yerel modül atölyesindeki modeli kullanır.

<!-- figure:checked-js-paths -->

`model.js` dosyasında `@typedef` girdi yapısına ad verir.
`@param` bu yapıyı işlevin tek argümanıyla ilişkilendirir.
Argüman bir nesnedir. Parametre listesindeki süslü parantezler
nesnenin iki özelliğini ayırır. `@returns` etiketi, hesaplama
başarıyla tamamlandığında dönen sayıyı açıklar. TypeScript ve
kod düzenleyicileri bu yorumları okuyabilir. Tarayıcı ise işlev
gövdesini çalıştırır. Gövde, koltuk sayılarının tam sayı
olduğunu ve doğru sıralandığını denetler. İki alanın da türü
`number` olsa bile bu kural ihlal edilebilir.
[TypeScript, JSDoc başvurusu](https://www.typescriptlang.org/docs/handbook/jsdoc-supported-types.html).

```javascript
/** @typedef {{ capacity: number, registered: number }} SeatCounts */

/**
 * @param {SeatCounts} counts
 * @returns {number}
 */
export function seatsRemaining({ capacity, registered }) {
  if (!Number.isSafeInteger(capacity) || capacity < 0
    || !Number.isSafeInteger(registered) || registered < 0 || registered > capacity) {
    throw new RangeError("Expected whole seat counts with 0 <= registered <= capacity.");
  }
  return capacity - registered;
}
```

`checked/tsconfig.json` dosyasındaki `allowJs`, JavaScript
dosyalarını projeye almayı sağlar. `checkJs` bu dosyalardaki
tür hatalarını bildirir. `noEmit`, `tsc` denetimi sırasında
çıktı dosyası yazılmasını önler. Proje `main.js` ile başlar
ve onun içe aktarmalarını izler. `tsconfig.diagnostic.json`
ise kasıtlı hatalar içeren ayrı bir dosyayı başlangıç alır.
Böylece normal sayfayı denetleyip tanı örneklerini ayrı bir
komutla çalıştırabilirsiniz. Tarayıcı özgün `.js` dosyalarını
Hiper Metin Aktarım Protokolü (HTTP, *Hypertext Transfer
Protocol*) üzerinden almaya devam eder.
[TypeScript, checkJs](https://www.typescriptlang.org/tsconfig/checkJs.html).
[TypeScript, noEmit](https://www.typescriptlang.org/tsconfig/noEmit.html).

Sayfa dışarıdan gelen JavaScript Nesne Gösterimi (JSON,
*JavaScript Object Notation*) metnini çözümler ve ortaya çıkan
değeri JSDoc ile `unknown` olarak işaretler. Çalışma zamanındaki
alan denetimi, bir nesne geldiğini ve iki gerekli alanın da
sayı olduğunu doğrular. Dönüş türünün yorumunda yer alan
`import("../model.js").SeatCounts`, denetleyiciye hangi türü
okuyacağını söyler. Hesabı çalışma zamanında yapan işlevi
`main.js` dosyasındaki JavaScript içe aktarma bildirimi sağlar.
Alanlar doğrulandıktan sonra `seatsRemaining` kapasite kuralını
denetler. JSON gövdesinde bir sayı metin olarak gelirse alan
denetimi başarısız olur. İki alan da sayı olduğu hâlde 12
koltuğa 13 kayıt verilirse alan denetimi geçilir ve kapasite
kuralı ihlal edilir.
[TypeScript El Kitabı, tür daraltma](https://www.typescriptlang.org/docs/handbook/2/narrowing.html).

**Laboratuvar.** Ders deposunda `package.json` dosyasını içeren
klasöre gidin. Proje bağımlılıkları eksikse `npm ci` komutunu
çalıştırın. 9.1 numaralı bölümdeki sunucu hâlâ çalışıyorsa
onu kullanmaya devam edin. Sunucu kapalıysa aşağıdaki komutla
başlatın ve terminali açık bırakın.

```text
node scripts/serve-static.mjs labs/week-07-modules 8087
```

Chrome veya Edge'de [JavaScript tür denetimi atölyesini](http://127.0.0.1:8087/checked/tr.html)
açın. Dosyalar [JavaScript denetim laboratuvarı klasöründedir](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall/tree/main/labs/week-07-modules/checked).

Dördüncü adıma geldiğinizde aşağıdaki komutları ikinci terminalde
çalıştırın. Ders deposunun ana klasöründen başlayın.

```text
cd labs/week-07-modules/checked
node ../../../node_modules/typescript/bin/tsc -p tsconfig.json --pretty false
node ../../../node_modules/typescript/bin/tsc -p tsconfig.diagnostic.json --pretty false
```

1. **Koda yazılmış değerler** seçeneğini seçin ve **Koltukları
   hesapla** düğmesine basın. Şekil 7.22'deki girdi kaynağı ile
   sonucu karşılaştırın. Sayfa modeli koda yazılmış bir nesneyle
   çağırır ve beş boş koltuk gösterir.
2. **Sayı içeren JSON yanıtı** seçeneğini çalıştırın. Şekil
   7.23'te aynı sonuç, sunucudan alınan gövdeden elde edilir.
   Düğmeye yeniden basmadan önce Geliştirici Araçları'nda
   **Network** sekmesini açın. `numeric.json` isteğini bulup
   yanıt gövdesini inceleyin. Sayfa değerleri modele vermeden
   önce alanları doğrular.
3. **Kayıt sayısı metin olan JSON** seçeneğini çalıştırın. Sunucu,
   geçerli JSON ve `200` durumu gönderse de kayıt alan
   sözleşmesini ihlal edebilir. Şekil 7.24'te `"7"` çevresindeki
   tırnaklar reddin nedenini gösterir. Ardından **Kapasiteyi
   aşan kayıt içeren JSON** seçeneğini deneyin. Şekil 7.25 ile
   karşılaştırın. İki alan da sayıdır. Hesaplama, aralarındaki
   ilişkiyi reddeder.
4. Ders deposunun ana klasöründe ikinci bir terminal açın
   ve yukarıdaki dizin değiştirme ve TypeScript komutlarını
   çalıştırın. İlk TypeScript denetimi çıktı vermeden başarıyla
   biter. İkinci denetim iki tanıyı bilerek üretir.
   İki yapılandırmanın yanındaki `diagnostic.js` dosyasını
   açın. Üçüncü satırdaki **TS2322**, sayı beklenen alana
   tırnak içinde bir değer verildiğini bildirir. Yedinci
   satırdaki **TS2345**, `unknown` olarak işaretlenen değerin
   doğrudan modele verildiğini gösterir. Tanıların önerdiği
   çözümler farklıdır. Bildiğiniz argüman için sayı verin.
   Bilinmeyen argümanı ise çağrıdan önce denetleyip türünü
   daraltın.
5. Aynı terminalde `node --test checked.test.mjs` komutunu
   çalıştırın. Dört test geçmelidir. Testler iki derleyici
   yapılandırmasını, geçerli yanıtı, hatalı alanı ve geçersiz
   koltuk sayılarını sınar. Geçiş alıştırması için normal
   JavaScript projesi denetimden geçtiği hâlde sayfanın iki
   JSON girdisini neden reddettiğini açıklayın.

<!-- media:checked-js-source -->

<!-- media:checked-js-json -->

<!-- media:checked-js-field -->

<!-- media:checked-js-range -->

**Beklenen kanıt.** Kabul edilen iki girdinin çıktısını ve
reddedilen her girdide başarısız olan ilk denetimi yazın.
İki tanı kodunu ve bunlara yol açan çağrıların yerlerini
kaydedin. Kademeli geçişte bir modülü `.ts` dosyasına
çevirirken bu sonuçları koruyabilirsiniz. Çalışma zamanı
denetimlerini koruyun, sınır testlerini yeniden çalıştırın ve
bir sonraki modüle geçmeden önce aynı tarayıcı davranışını
gördüğünüzü doğrulayın.

## 9.3 Dağıtım yolu atölyesi - derlemeyi /campus/ altında doğrulayın

Kampüs Portalı'nın `/campus/` adresinde açıldığını, ancak etkinlik
listesinin görünmediğini düşünün. Sunucu Hiper Metin İşaretleme Dili
(HTML, *HyperText Markup Language*) belgesini göndermiştir.
Belge ile giriş modülü ayrı isteklerle gelir. Network sekmesinden
önce belgenin durum kodunu inceleyin. Ardından üretilen HTML'deki
betik adresine bakın ve tarayıcının o adrese gönderdiği isteği bulun.
Böylece belgenin bulunamamasıyla belgenin geçersiz varlık adresleri
taşımasını ayırt edebilirsiniz.

`/` ile başlayan yol, adresin kökenindeki kökten başlar.
`http://127.0.0.1:8088/campus/` sayfasında yer alan
`/assets/main.js` adresi için tarayıcı
`http://127.0.0.1:8088/assets/main.js` isteğini gönderir.
Belgenin `/campus/` dizini bu isteğe eklenmez. Vite'ın
`base` ayarı, derlenen uygulamanın yayımlanacağı yolu tanımlar
ve Vite'ın ürettiği adresleri etkiler. Sunucu dosyaları bu
adreslerde sunmalıdır.
[Vite, yayımlama taban yolu](https://vite.dev/guide/build.html#public-base-path).

Şekil 7.26 iki derlemeyi karşılaştırır. Atölye ikisini de ayrı
bağlantı noktalarında aynı `/campus/` öneki altında sunar.
İlk derleme `base: "/"` kullanır ve betik adresini `/assets/`
altında üretir. Sunucuda betik `/campus/assets/` altındadır.
Belge yüklenir ve modül isteği başarısız olur. İkinci derleme
`base: "/campus/"` kullanır. Betik adresi sunucudaki yolla
eşleşir ve etkinlik düğmeleri kullanılabilir hâle gelir.

<!-- figure:deployment-base -->

`public/data/event.json` dosyası, derleme çıktısına
`data/event.json` olarak kopyalanır. Tarayıcının bu dosyayı
istemek için bir adrese ihtiyacı vardır. `main.js` dosyasındaki
iki düğme işleyicisini karşılaştırın. Vite, derleme sırasında
`import.meta.env.BASE_URL` değerini sağlar. `base: "/campus/"`
iken şablon dizgesi `/campus/data/event.json` adresini
oluşturur. İlk işleyicideki hazır adres ise kökten başlar.
[Vite, statik varlıklar](https://vite.dev/guide/assets.html#the-public-directory).

Uzak bir uygulama programlama arayüzünün (API, *Application
Programming Interface*) adresini dağıtımın API sözleşmesine
göre belirleyin. Bu atölyedeki JSON dosyası uygulamayla birlikte
dağıtılır. Bu yüzden dosyanın adresi uygulamanın taban yolunu
içerir.

```javascript
rootButton.addEventListener("click", () => loadEvent("/data/event.json"));
baseButton.addEventListener("click", () =>
  loadEvent(`${import.meta.env.BASE_URL}data/event.json`));
```

**Laboratuvar.** Ders deposunda `package.json` dosyasını
içeren klasörde bir terminal açın. Bağımlılıklar eksikse
`npm ci` komutunu çalıştırın. İki derlemeyi ve yerel statik
sunucularını şu komutla başlatın.

```text
node labs/week-07-deployment/serve.mjs
```

Terminal iki adres yazar. Terminali açık bırakıp tarayıcıda
[kök yolu kullanan derlemenin sayfasını](http://127.0.0.1:8088/campus/tr.html)
ve [alt yolu kullanan derlemenin sayfasını](http://127.0.0.1:8089/campus/tr.html)
açın. Kaynaklar ve komutlar
[dağıtım atölyesi klasöründedir](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall/tree/main/labs/week-07-deployment).

1. 8088 bağlantı noktasındaki sayfada Geliştirici Araçları'nı
   açın. **Network** sekmesine geçip sayfayı yenileyin.
   Belge `200` döndürür. Üretilen modül, `/assets/` ile
   başlayan bir adreste `404` alır. Şekil 7.27'de veri
   düğmeleri kapalıdır. HTML yüklenmiştir ve düğmeleri
   etkinleştiren kod henüz çalışmamıştır.
2. Aynı denetimi 8089 bağlantı noktasında yapın. Üretilen
   betiğin adresi artık `/campus/assets/` ile başlar.
   Modül `200` döndürür ve düğmeler etkinleşir. İki sayfa
   aynı kaynaklardan derlenmiştir. Değişen ayar taban yoludur.
3. 8089'da **Köke göre adres kullan** düğmesine basın.
   Şekil 7.28'de `/data/event.json` isteği `404` alır.
   Önce isteğin adresini inceleyin.
4. **Derleme taban yolunu kullan** düğmesine basın. Şekil
   7.29'da `/campus/data/event.json` isteği `200` döndürür
   ve **Web Studio** görünür. Network sekmesinde yanıtı
   açıp `title` alanını sayfadaki etkinlik adıyla karşılaştırın.
5. Ders deposunun ana klasöründe ikinci bir terminal açın.
   `node --test labs/week-07-deployment/deployment.test.mjs`
   komutunu çalıştırın. Test iki sürümü de derler. Statik
   sunucularda belge, betik ve veri isteklerini doğrular.

<!-- media:deployment-module-missing -->

<!-- media:deployment-data-missing -->

<!-- media:deployment-data-ready -->

**Beklenen kanıt.** Giriş betiğinin ve iki veri isteğinin
gerçek adresini ve durum kodunu kaydedin. İki `404` yanıtı
farklı aşamalarda oluşur. Üretilen betik adresi sunucunun
yayımlama yoluyla uyuşmuyorsa derleme taban yolunu düzeltin.
Uygulama çalıştığı hâlde veriyi yanlış adresten istiyorsa
veri çağrısının yapıldığı satırı düzeltin. Kaynakları yeniden
derleyin ve üretilen dosyaları, kullanılacak önek altında bir
statik sunucuda doğrulayın.

## Temeller laboratuvarı 7 - Modül sınırı veri doğrulamasının yerini tutmaz

Network panelinde `index.html`, `app.js` ve `model.js` dosyalarının yüklenmesini izleyin. `events.json` ayrı bir istekle gelir. Bu örnekte kaynak modülleri tek tek gözlemleyebilmek için statik sunucuda doğrudan JavaScript modülleri kullanılır. Yedinci haftanın Vite derlemesi aynı kaynakları daha az sayıda çıktı dosyasına dönüştürebilir. Sorumluluklar yine ayrıdır. Bir modülün adresinin çözümlenmesi, JSON yanıtındaki alanın doğru türde olduğunu kanıtlamaz.

`parseEvents` işlevini, ardından `scripts/check-foundations-clinic.mjs` dosyasındaki olumsuz örneği okuyun. Test, kapasitesi metin olarak yazılmış bir kayıt gönderir. Sayıya benzeyen bir metin, sayı değildir. `Number.isSafeInteger` bu değeri reddeder. Bir arayüz tanımı veya tür iddiası tek başına bu denetimi çalışma sırasında yapamaz. Doğrulamayı veri sınırında yapmak, sonraki hesapların örtük dönüşüme güvenmeden doğrulanmış sayılarla çalışmasını sağlar.

[Temeller laboratuvarındaki](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall/tree/main/labs/foundations-clinic) bu adımın tarayıcı çıktısı için ekteki Şekil C.1 görsellerine bakın.

# 10. Alıştırmalar

1. Hafta 7'nin dört TypeScript modülü için import grafiği çizin.
2. Import binding'inin neden kopyalanmış sabit olmadığını açıklayın.
3. Varsayılan export/import çiftini named biçime çevirin.
4. `file:` ile açılan modül sayfası neden başarısız olabilir?
5. Statik `import` ile dinamik `import()` arasındaki fark nedir?
6. Üst düzey `await` hangi başlangıç riskini getirir?
7. Yalın belirtici tarayıcıda neden otomatik `node_modules` aramaz?
8. Modül, paket, proje, bağımlılık ve registry'yi ayırın.
9. `private: true` ile `type: module` neyi bildirir?
10. `^2.3.4` için ilk dışlanan major sınır nedir?
11. `package-lock.json` neden commit edilmelidir?
12. Temiz notlandırma makinesi için `npm install` mı `npm ci` mı seçersiniz?
13. Kurulumun geçmesi dışında dört bağımlılık güven sorusu yazın.
14. Sıfır `npm audit` bulgusu neden güvenlik kanıtı değildir?
15. Vite geliştirme sunucusu ile `vite build`i ayırın.
16. `VITE_` değerinde neden sır saklanamaz?
17. Kaynak haritasının bir yararı ve bir açıklama riski nedir?
18. Biçim, lint, checker, test ve tarayıcı kanıtlarının görevlerini ayırın.
19. `const states = ["ready", "error"] as const` türlerini çıkarın.
20. `readonly` ile `Object.freeze` arasındaki sınırı açıklayın.
21. Bulunmayabilecek oda alanını boş string kullanmadan modelleyin.
22. `void` ile `never` arasındaki fark nedir?
23. `string | Error` değerini assertion olmadan daraltın.
24. Truthiness daraltmasını yanıltabilecek geçerli bir değer verin.
25. `any` türü güvenli kodu nasıl etkiler?
26. `response.json() as EventRecord[]` neden doğrulama değildir?
27. idle, saving, saved ve failed için union tasarlayın.
28. Bu union için kapsamlı switch yazın.
29. Yapısal türlemeyi örnekle açıklayın.
30. `T | undefined` döndüren generic `first<T>` yazın.
31. Tek yerde kullanılan generic parametre ne zaman gereksizdir?
32. `id` ve `title` için `Pick` kullanın.
33. `querySelector<HTMLButtonElement>` çalışma zamanında neden yanlış olabilir?
34. `noUncheckedIndexedAccess` neyi görünür yapar?
35. Türsüz Fetch modülü için en küçük güvenli geçiş adımını önerin.
36. Peer-dependency conflict hangi hata sınıfıdır?
37. `dist` dosyasını doğrudan düzenlemek neden yanlıştır?
38. Validator için bir olumsuz test tasarlayın.
39. Tür predicate'i ile assertion'ı ayırın.
40. Sürüm adayı için beş komutluk kanıt listesi yazın.
41. `404` bağımlılık, syntax hatası, eksik named export ve üst düzey exception
    hatalarını yükleme aşamasına göre sınıflandırın.
42. `campus-model` adını `./model.js` dosyasına eşleyen import map yazın ve map'in
    yapmadığı iki işi belirtin.
43. `dependencies`, `devDependencies`, `peerDependencies` ve
    `optionalDependencies` alanlarını birer cümleyle ayırın.
44. SBOM neyi kaydeder ve hangi iki özelliği kanıtlayamaz?
45. Transpile, bundle, tree shaking, minification ve aktarım sıkıştırmasını ayırın.
46. Başarılı Vite build neden TypeScript typecheck yerine geçmez?
47. Yapılandırma nesnesinde annotation, `satisfies` ve assertion'ı karşılaştırın.
48. `.d.ts`, paketle gelen declaration, `@types`, `lib` ve `types` nasıl ilişkilidir?
49. `moduleResolution` neden yalnız kaynak dosya adına değil runtime hostuna
    uymalıdır?
50. `0 <= registered <= capacity` için üç olumsuz fixture tasarlayıp hata yolunu
    açıklayın.
51. Giriş modülü `200` döndürüyor. Bağımlılığı da `200`
    döndürüyor ve yanıt türü `text/plain`. Değerlendirme
    kaydında ne göreceğinizi tahmin edin. Sunucuda yapacağınız
    onarımı hangi kanıta dayandırırsınız?
52. İki içe aktarma reddediliyor. İlki aranan dışa aktarma
    adının eksik olduğunu bildiriyor. İkincisi bir üst düzey
    değerlendirme kaydı bırakıp ardından aralık hatası veriyor.
    Her durumda başarısız aşamayı ve ilk inceleyeceğiniz
    kaynak kod satırını belirtin.
53. Önizlemeyi ikinci kez içe aktardığınızda aynı boş koltuk
    sayısı görünüyor ancak yeni kayıt eklenmiyor. Sayının
    ve kaydın neyi gösterdiğini açıklayın. Deneyi temiz
    bir modül grafiğiyle nasıl tekrarlarsınız?
54. Bir çağrıda `registered` değeri `"7"` biçiminde yazılmış.
    Başka bir çağrıda yanıttan gelen `unknown` değer
    verilmiş. Tür denetleyicisinin neyi saptayabileceğini
    ve iki çağrıyı nasıl düzelteceğinizi açıklayın.
55. Denetlenen proje tür denetiminden geçiyor. Tarayıcı
    `{"capacity":12,"registered":13}` gövdesini alıyor ve
    reddediyor. Hangi denetim başarılı, hangisi başarısız?
    Denetleyici kaynak kodu neden kabul ediyor?
56. Bir arkadaşınız, `tsc --project tsconfig.json` komutunun
    atölye için tarayıcı dosyaları üreteceğini düşünüyor.
    Komutun ne yaptığını nasıl doğrulayacağınızı ve
    tarayıcının hangi dosyaları çalıştırdığını açıklayın.
57. `/campus/` sayfası `200` döndürüyor, ancak üretilen
    `/assets/main.js` giriş betiği `404` alıyor. Yol
    uyuşmazlığını nasıl doğrular ve uygulamayı nasıl yeniden derlersiniz?
58. Giriş betiği `/campus/assets/` altından yükleniyor ve
    genel veri dosyası `/campus/data/event.json` adresinde.
    `fetch("/data/event.json")` çağrısını yaptığınızda ne
    olur? Taban yolunu kullanan işleyicinin ürettiği adresi gösterin.
59. Uygulama `/campus/` yolundan `/courses/web/` yoluna
    taşınıyor. Yayından önce doğrulayacağınız derleme ayarını,
    sunucu yolunu ve üç ağ isteğini belirtin.

---

# 11. Gerekçeli yanıtlar

## Yanıt 1
`main.ts`, boundary ve model modüllerini; onlar da paylaşılan türleri içe aktarır.
Ok importer'dan dependency'ye gider. Böylece tarayıcı yan etkilerinin yalnız girişte
başladığı görülür.

## Yanıt 2
Import, exporter binding'inin canlı ve salt okunur görünümüdür. Exporter'ın
değişimini görür; importer onu yeniden atayamaz. Kopya demek eski değer bekletirdi.

## Yanıt 3
`export default function render()` yerine `export function render()`; `import
render ...` yerine `import { render } ...` yazılır.

## Yanıt 4
Modüller origin ve CORS kurallarıyla alınır. `file:` dersin HTTP ortamını sağlamaz.
Sunucu, kararlı origin ve incelenebilir istek üretir.

## Yanıt 5
Statik import grafik değerlendirilmeden bilinir. Dinamik import çalışma zamanında
yükler ve promise döndürür; gerçekten isteğe bağlı yol içindir.

## Yanıt 6
Yavaş veya reddedilen üst düzey await, bütün bağımlı dalın değerlendirilmesini
görünür yükleme durumu olmadan geciktirebilir.

## Yanıt 7
Yalın ad URL değildir. Tarayıcı import map ister; bundler'ın paket çözümü tarayıcı
dilinin kendiliğinden davranışı değildir.

## Yanıt 8
Modül kod birimi; paket üst verili dizin; proje yapılan çalışma; bağımlılık dış
gereksinim; registry sürüm ve üst veri dağıtan hizmettir.

## Yanıt 9
`private` yanlışlıkla yayımlamayı engeller; `type` Node'un `.js` yorumunu belirler.
İkisi de uygulama davranışını doğrulamaz.

## Yanıt 10
`3.0.0` ve üstü dışlanır; sürüm 2 içindeki uyumlu minor ve patch sürümleri
kilit çözümüne bağlı olarak kabul edilir.

## Yanıt 11
Kilit, doğrudan ve transitif tam sürümleri ile bütünlük verisini kaydeder; farklı
makinelerin aynı incelenmiş grafiği kurmasını sağlar.

## Yanıt 12
`npm ci` seçilir; kilidi yeniden üretir, sapmada başarısız olur ve onu yeniden
yazmaz. `npm install` bilinçli bağımlılık değişikliği içindir.

## Yanıt 13
Gerekli mi, bakımlı mı, sahip beklenen kişi mi, lisans uygun mu, transitif ağ ne
kadar büyük, bilinen bildirim var mı ve değiştirme maliyeti nedir diye sorulur.

## Yanıt 14
Audit yalnız bilinen kayıtlarla çözümlenmiş grafiği karşılaştırır; kötü niyetli
mantığı, bilinmeyen açığı, güvensiz kullanımı veya sızmış sırrı dışlayamaz.

## Yanıt 15
Dev server hızlı geri bildirim ve HMR için kaynağı sunup dönüştürür; build,
dağıtılabilir eniyilenmiş varlık üretir. Birinin geçmesi diğerini kanıtlamaz.

## Yanıt 16
Değer indirilebilir JavaScript'e yerleşir ve kullanıcı okuyabilir. Bu nedenle
yapılandırma olabilir, sır olamaz.

## Yanıt 17
Harita üretilen hatayı özgün satıra bağlar; genel yayımlanırsa kaynak yapısını ve
yorumları açığa çıkarabilir.

## Yanıt 18
Prettier yerleşimi, ESLint kod örüntüsünü, checker statik uyumu, test seçili
davranışı, tarayıcı bütünleşik çalışma zamanını inceler.

## Yanıt 19
`states` readonly literal tuple; indexed tür `"ready" | "error"` olur.

## Yanıt 20
`readonly` yalnız denetim zamanı kısıtıdır ve silinir; `Object.freeze` çalışma
zamanında, varsayılan olarak sığ biçimde mutasyonu engeller.

## Yanıt 21
`room?: string` yokluğu; `room: string | null` açık “oda yok” bilgisini modeller.
Boş string gerçek değer ile eksikliği karıştırır.

## Yanıt 22
`void` anlamlı sonuç olmadan normal tamamlanma; `never` normal tamamlanmanın
olmamasıdır.

## Yanıt 23
`value instanceof Error` dalında `message`, diğer dalda string döndürülür. Çalışan
test daraltma kanıtıdır.

## Yanıt 24
`0` geçerli kalan yer sayısıdır ama falsy'dir. Yoklukla sıfırı karıştırmamak için
gerçek koşul sınanır.

## Yanıt 25
`any` üzerindeki işlemler ve sonuçlar denetlenmez; tek güvensiz sınır çağıranlara
yayılır. `unknown` belirsizliği kanıta kadar içeride tutar.

## Yanıt 26
Assertion yalnız checker inancını değiştirir ve kod üretmez. JSON önce `unknown`
olmalı, çalışma zamanı koruyucusundan geçmelidir.

## Yanıt 27
`{kind:"idle"} | {kind:"saving"} | {kind:"saved"; at:Date} |
{kind:"failed"; message:string}` her durumda yalnız yasal veriyi taşır.

## Yanıt 28
`state.kind` üzerinde dört case işlenir; default kalan değeri `assertNever`a
verir. Beşinci durum eklenirse eksik switch tanı üretir.

## Yanıt 29
`{id:string; title:string}` isteyen işlev, aynı alanlara ek olarak `category`
taşıyan nesneyi sınıf kalıtımı olmadan kabul eder; uyum yapıdadır.

## Yanıt 30
`function first<T>(items: readonly T[]): T | undefined { return items[0]; }` boş
dizi olasılığını ve öğe türünü korur.

## Yanıt 31
Parametre birden çok konum veya sonuç arasında bilgi ilişkisi kurmuyorsa concrete
ya da union tür daha açıktır; generic süs değildir.

## Yanıt 32
`type EventSummary = Pick<EventRecord, "id" | "title">;` tanımları asıl
sözleşmeye bağlı tutar.

## Yanıt 33
Generic argüman HTML'i sınamaz. Seçici başka öğe türünü veya hiçbir şeyi bulabilir;
varlık ve varsayım çalışma zamanında doğrulanmalıdır.

## Yanıt 34
Index erişimi kaçırabilir. Seçenek, sonuç türüne `undefined` ekleyerek kontrolü
zorunlu ve görünür kılar.

## Yanıt 35
Davranışı yeşil tutup parse sınırını türleyin; JSON'u `unknown` alın, doğrulayın
ve sonra alan türü döndürün. Belirsizlik tek yerde tutulur.

## Yanıt 36
Paket çözümleme hatasıdır: araçlar uyumsuz destek aralıkları bildirir. Zorlamak
yerine ortak desteklenen sürüm seçilir.

## Yanıt 37
`dist` üretimdir ve sonraki build'de üzerine yazılır. Kaynak/yapılandırma onarılır,
artifact yeniden üretilip doğrulanır.

## Yanıt 38
`capacity: "36"` taşıyan etkinlik dizisi verin ve `TypeError` beklendiğini sınayın.
Bu, olası temsil hatasını reddettiğini kanıtlar.

## Yanıt 39
Predicate çalışır ve true olduğunda daraltma kanıtı sağlar. Assertion test
çalıştırmaz; yazara inanır. Dış sınırda predicate gerekir.

## Yanıt 40
Format kontrolü, ESLint, TypeScript checker, birim/bütünleşme testleri ve üretim
build'i çalıştırın; ardından tarayıcıyı ayrıca inceleyin. Her biri sınırlı başka
iddia üretir.

## Yanıt 41
`404` çözümleme/getirme, geçersiz sözdizimi parse, istenen exportun bulunmaması
bağlama, üst düzey exception ise değerlendirme hatasıdır. Sınıf, önce URL/HTTP,
dilbilgisi, genel modül arayüzü veya çalışan mantıktan hangisinin inceleneceğini
belirler.

## Yanıt 42
Modül girişinden önce `<script type="importmap">` içinde
`{ "imports": { "campus-model": "./model.js" } }` yazılır. Map belirticiyi
çözümler; paket kurmaz, hedef kodu doğrulamaz, dönüştürmez veya güvenli yapmaz.

## Yanıt 43
`dependencies` dağıtılmış runtime davranışı; `devDependencies` geliştirme, test,
denetim veya build; `peerDependencies` tüketicinin sağlaması gereken uyumlu host;
`optionalDependencies` ise belgeli fallback varken kurulamayabilen paket içindir.

## Yanıt 44
SBOM bileşen ve sürüm envanteri sunar; güvenlik, lisans ve olay incelemesinde
kullanılır. Bileşenin kötü niyetli olmadığını veya uygulamanın onu güvenli ve
doğru kullandığını kanıtlamaz.

## Yanıt 45
Transpile dil seviyeleri arasında kaynak çevirir; bundle grafikten chunk üretir;
tree shaking statik olarak kullanılmayan exportu kaldırır; minification sözdizimini
küçültür; Brotli/gzip aktarım baytlarını sıkıştırır. Bunlar birlikte çalışabilir,
fakat farklı aşama ve kanıtlardır.

## Yanıt 46
Vite TypeScript'i istenen dosya düzeyinde dönüştürür; bütün tür ilişkilerini
denetlemek zorunda değildir. `tsc --noEmit` program grafiğini çözümler. Build
varlık üretimini, checker ise yapılandırılmış statik uyumu kanıtlar.

## Yanıt 47
Annotation değeri bildirilen tür üzerinden gösterip literal bilgisini
genişletebilir. `satisfies`, çıkarımı koruyarak kısıtı denetler. Assertion kanıt
üretmeden yazara güvenir ve uyumsuzluğu gizleyebilir.

## Yanıt 48
`.d.ts`, runtime değerlerini uygulamadan tanımlar. Kitaplık declaration'ı paketle
sunabilir; yoksa `@types` sağlayabilir. `lib`, ECMAScript ve DOM gibi platform
declaration'larını; `types`, Node gibi paket kaynaklı global declaration'ları
proje kapsamına alır.

## Yanıt 49
Yayımlanan JavaScript belirticisini gerçek host çözmelidir. Bundler, yerel tarayıcı
ve Node ESM farklı kurallara sahiptir. Checker hem çıktı ortamını modellemeli hem
de declaration'a geri eşlemelidir; yan tarafta `model.ts` bulmak runtime'da
`model.js` yükleneceğini tek başına kanıtlamaz.

## Yanıt 50
`registered: -1`, negatif kayıt kuralını; `capacity: -1`, kapasite aralığını;
`registered: 37, capacity: 36`, alanlar arası sırayı bozar. İyi parser,
`events[0].registered` gibi yolu ve ihlal edilen ilişkiyi tüm payload'ı loglamadan
bildirir.

---

## Yanıt 51

Kullanılamayan bağımlılık nedeniyle içe aktaran modül
değerlendirmeye başlayamaz. Yeni değerlendirme kaydı
oluşmaz. Bağımlılığın isteğini, başarılı durum kodunu ve
`Content-Type` başlığını inceleyin. Bu baytların JavaScript
modülü olarak kullanılması gerekiyorsa sunucunun medya
türü eşlemesini düzeltin veya dosyayı, içe aktaranın kullandığı
adresle uyumlu olacak şekilde JavaScript olarak sunun.
Tarayıcı modül yanıtını reddetse bile her iki `200` satırı
da başarılı görünebilir.

## Yanıt 52

Eksik dışa aktarma adı bağlamayı durdurur. Önce
`import { ... }` satırına bakın ve adı dışa aktarma
bildirimiyle harf harf karşılaştırın. Aralık hatasından önce
bir değerlendirme kaydı görüyorsanız modül gövdesi çalışmaya
başlamıştır. Kayıt satırından sonraki ifadeyi inceleyin ve
hatayı fırlatan işleve verilen değeri izleyin. Dosya
belirticisini değiştirmek, zaten yüklenip bağlanan modüle
verilen geçersiz değeri düzeltmez.

## Yanıt 53

Beş boş koltuk, dışa aktarılan değerdir. Değişmeyen kayıt,
ikinci içe aktarmada işaret satırının tekrar çalışmadığını
gösterir. İki gözlem birlikte, değerlendirilmiş modülün
ve dışa aktardığı bağın yeniden kullanıldığını gösterir.
Yeni bir belge oluşturmak için sayfayı yeniden yükleyin,
ardından iki tıklamayı tekrarlayın. İlkinde bir, ikincisinde
sıfır yeni kayıt bekleyin. İki tıklamada da modül adresini
aynı tutun.

## Yanıt 54

İlk çağrı, `SeatCounts` türünün sayı istediği alana türü
bilinen bir metin koyuyor. Değer doğrudan kaynak koda
yazılıyorsa `7` sayısını kullanın. Bir giriş alanından
geliyorsa önce o sınırın kurallarına göre dönüştürüp
doğrulayın. İkinci çağrıda denetleyici yalnızca değerin
`unknown` türünde olduğunu bilir. Değeri çalışma zamanındaki
alan denetimine verin. Bu işlev iki sayısal alanı doğrular ve
bir `SeatCounts` nesnesi döndürür. Böylece iki onarım da
modelin sözleşmesini karşılar ve veriyi geldiği sınırda
denetler.

## Yanıt 55

Alan denetimi iki sayısal alanı da kabul eder. Model,
kayıt sayısı kapasiteyi aştığı için gövdeyi reddeder.
Kaynak kod tür denetiminden geçer çünkü bilinmeyen girdiyi
kullanmadan önce doğrular ve modele doğru türde bir nesne
verir. Sayı türü, alanların hangi türden değerler tuttuğunu
bildirir. İki alan arasındaki ilişkiyi çalışma zamanı
kuralı denetler.

## Yanıt 56

Yapılandırmada `noEmit: true` ayarını bulun ve derleyiciyi
çalıştırın. Başarılı çalışmada komut çıktı vermez ve yeni
JavaScript dosyası oluşmaz. Yerel statik sunucuyu başlatın.
Network sekmesinde `main.js`, `data.js` ve
`../model.js` dosyalarını inceleyin. Tarayıcı bu kaynak
dosyalarını doğrudan yükler. Tarayıcıda gözlenen JavaScript
davranışıyla derleyici sonucu iki ayrı kanıttır.

## Yanıt 57

Network sekmesinde belgeyi ve betiği ayrı inceleyin. Betik
adresi kökten başlar, dağıtılan dosyalar ise `/campus/`
altındadır. `base: "/campus/"` ile yeniden derleyin ve
üretilen dosyaları aynı yayımlama yolu altına yerleştirin.
Statik sayfayı yeniden yükleyip betiğin `/campus/assets/`
altından geldiğini doğrulayın. Başarılı belge isteği,
sunucunun belgeyi bulduğunu gösterir.

## Yanıt 58

Baştaki eğik çizgi isteği, kökenin `/data/event.json`
adresine götürür. Bu dağıtımda o adres `404` döndürür.
`"/campus/"` taban yoluna `"data/event.json"` eklenince
`/campus/data/event.json` oluşur. İki istek aynı kökene
gider. Yollar farklı kaynakları seçer.

## Yanıt 59

`base: "/courses/web/"` ayarını kullanın ve sunucuyu yeni
derlemeyi `/courses/web/` altında sunacak şekilde yapılandırın.
Network sekmesinde o önekteki belgeyi, önekin `assets/`
dizinindeki üretilen modülü ve `data/` dizinindeki
uygulamaya ait JSON isteğini denetleyin. Son olarak etkinliğin
ekranda göründüğünü doğrulayın.

# 12. Kısa sınav

1. Named import hangisidir? A) donmuş kopya B) canlı salt okunur binding C) global
   D) paket arama komutu E) bağımlılıktan önce çalışan kod
2. Tam bağımlılık grafiğini hangisi kaydeder? A) HTML B) `.gitignore` C)
   `package-lock.json` D) `tsconfig` E) `dist`
3. Temiz notlandırma makinesinde hangi komut? A) `npm ci` B) `npm publish` C)
   `vite` D) `tsc --init` E) `npm audit fix --force`
4. Güvenilmeyen JSON ilk hangi tür olmalıdır? A) never B) any C) unknown D) void E) EventRecord
5. Yerleşimi hangi araç belirler? A) Fetch B) Prettier C) interface D) Network E) JSON
6. Tarayıcı dönüşümden sonra ne çalıştırır? A) interface B) type alias C) JavaScript D) tanı E) kilit
7. Çelişkili yükleme/hata bayrağını ne önler? A) global B) assertion C) discriminated union D) default export E) map
8. `querySelector` neden nullable'dır? A) async B) eşleşme olmayabilir C) DOM türlenemez D) modül yasağı E) Vite siler
9. İstemcide `VITE_API_KEY` nasıldır? A) şifreli B) gizli C) kullanıcıya görünür D) yalnız TS E) kilitte
10. Üretilen çıktı yanlışsa ne düzenlenir? A) hash'li dist B) node_modules C) kaynak/yapılandırma D) integrity E) yalnız cache
11. Bağımlılık `200` döndürüyor ve parse oluyor, fakat istenen named export yok.
    Hangi aşama başarısızdır? A) DNS B) bağlama C) minification D) biçim E) authorization
12. Tüketen projenin uyumlu host paketi sağlamasını hangi alan ister?
    A) `scripts` B) `files` C) `peerDependencies` D) `optionalDependencies` E) `engines`
13. Vite ve TypeScript için doğru ifade hangisidir? A) Vite bütün türleri kanıtlar
    B) interface tarayıcıda çalışır C) build test yerine geçer D) Vite `.ts`
    dönüştürür, ayrı checker türleri inceler E) `tsc` paket kurar
14. `satisfies` temel olarak ne yapar? A) JSON'u runtime'da doğrular B) çıkarımı
    koruyarak kısıtı denetler C) cast zorlar D) interface üretir E) declaration kurar
15. Yalnız tür declaration'ı taşıyıp JavaScript üretmeyen dosya hangisidir?
    A) `.d.ts` B) `.map` C) `.json` D) `.css` E) `.lock`
16. Seçilen modülün gövdesinde değerlendirme başladığını hangi
    gözlem kanıtlar? A) 200 durum kodu B) JavaScript medya türü
    C) Sources sekmesindeki kod D) Modülün kendi üst düzey kaydı
    E) Tarayıcının bir bağımlılığı istemesi
17. Eksik bir modülü, düz metin olarak sunulan bir modül
    yanıtından hangi karşılaştırma ayırır?
    A) HTTP durumu ve Content-Type B) Koltuk sayısı
    C) Dışa aktarma sayısı D) TypeScript bildirim sayısı E) Dosya boyutu
18. Hangi yapılandırma JavaScript dosyalarında tür hatalarını
    bildirir ve derlenmiş dosya yazmaz?
    A) Tek başına `types` B) JavaScript dâhilken `checkJs` ve `noEmit`
    C) Tek başına `target` D) `skipLibCheck` E) `lib: ["DOM"]`
19. İki alan da sayıysa 12 koltuk için 13 kaydı hangi denetim
    reddeder? A) İçe aktarma çözümlemesi B) `@typedef`
    C) JSON sözdizimi D) Medya türü E) Modelin çalışma zamanı kapasite kuralı
20. `/campus/` adresindeki belgede `/assets/` ile başlayan
    bir betik adresi nereden çözülür? A) Belgenin dizini
    B) Yeni köken C) Kökenin kökü D) Projenin kaynak klasörü
    E) İşletim sisteminin kök dizini
21. Giriş modülü çalışıyor, ancak JSON isteği `/campus/data/event.json`
    yerine `/data/event.json` adresine gidiyor. Hangi değişiklik
    isteği düzeltir? A) Veriyi değiştir B) Tür denetimini aç
    C) Kaynak haritası kur D) Veri adresini uygulamanın taban yoluyla oluştur
    E) HTML dosyasını yeniden adlandır

## Kısa sınav yanıtları

Yanlış yanıtladığınız her soru için seçiminizi değiştirecek
kanıtı belirtin. Modül hatalarıyla ilgili sorularda 9.1
numaralı bölümdeki tarayıcı kayıtlarına dönün.

1. **B:** Import canlı binding'dir; global veya donmuş kopya değildir.
2. **C:** Kilit tam çözümlemeyi, bildirim ise aralıkları kaydeder.
3. **A:** `npm ci` kilidi yeniden üretir ve sapmada başarısız olur.
4. **C:** `unknown` kanıt ister; `any` denetimi kaldırır.
5. **B:** Prettier biçimler; diğer araçlar başka sorulara yanıt verir.
6. **C:** Yalnız tür yapıları silinir ve JavaScript çalışır.
7. **C:** Her union alternatifi tek yasal durum ve gerekli veriyi taşır.
8. **B:** Seçici hiçbir düğüm bulamayabilir.
9. **C:** İstemci paketine giren değer kullanıcı tarafından okunabilir.
10. **C:** Üretim dosyası değil kaynak veya yapılandırma onarılır.
11. **B:** Getirme ve parse geçmiş, fakat istenen binding bağlanamamıştır.
12. **C:** Peer dependency, tüketen host projeden uyumlu paket ister.
13. **D:** Vite'ın dosya dönüşümüyle TypeScript'in grafik denetimi ayrı kanıtlardır.
14. **B:** `satisfies`, yararlı literal çıkarımı atmadan uyumluluğu denetler.
15. **A:** Declaration dosyası tür ve değerleri açıklar, runtime uygulaması üretmez.
16. **D.** Kayıt, bir ifadenin gerçekten çalıştığını gösterir.
    Dosyanın ve bağımlılığının getirilmesi, kaynak kodun
    görünmesi ve medya türü değerlendirmeden önceki gözlemlerdir.
17. **A.** Bu atölyede eksik dosya başarısız bir yanıt verir.
    Düz metin örneği ise `200` durumuyla desteklenmeyen bir
    medya türü taşır. Tarayıcının neden reddettiğini başlık
    kanıtı gösterir.
18. **B.** `allowJs` JavaScript dosyalarını projeye alır,
    `checkJs` dosyaları denetler ve `noEmit` çıktı
    yazılmasını önler.
19. **E.** İki sayı da alan türü denetimini geçer ve
    başarıyla çözümlenir. `registered <= capacity`
    ilişkisi çalışma zamanındaki model kuralıdır.
20. **C.** Baştaki eğik çizgi kökten başlar. Belgenin
    yolu oluşan adrese eklenmez.
21. **D.** Veri çağrısının kendi adresi vardır. Bu uygulamada
    genel JSON dosyası uygulamanın taban yolunun altındadır.

---

# 13. Özet, sözlük ve öğretim notu

Modül grafiği bağımlılığı açıklar. Paket bildirimi ile incelenmiş kilit, araç
zincirini yeniden üretilebilir yapar. Vite geliştirme ve üretim için ayrı yollar
sağlar. Biçim, lint, tür denetimi, test, build ve tarayıcı incelemesi farklı
kanıtlardır. TypeScript birçok tutarsızlığı çalışmadan reddeder fakat türleri
silinir; dış veri yine çalışma zamanında doğrulanmalıdır. Import map ve paket
girişleri hosta özel çözümleme sözleşmesidir; declaration dosyası runtime
kitaplığını uygulamadan açıklar; SBOM bağımlılığı listeler fakat onaylamaz.

**Tablo 7.9 - Bölüm sözlüğü**

| Terim | Anlam |
|---|---|
| modül | açık import/export içeren kapsamlı kaynak birimi |
| modül grafiği | girişten bağımlılık kenarlarıyla bağlı modüller |
| paket | kurulabilen üst veri ve dosya dizini |
| lockfile | tam çözümleme ve bütünlüğün üretilmiş kaydı |
| daraltma | kanıtla union alternatiflerini azaltma |
| generic | tür konumları arasındaki ilişkiyi koruyan parametre |
| discriminated union | ortak literal alanla ayrılan alternatifler |
| type guard | statik daraltmaya bağlanan çalışma zamanı testi |
| type erasure | çalışma öncesi yalnız tür sözdiziminin silinmesi |
| source map | üretilen ve yazılan kaynak konumlarının eşlemesi |
| HMR | geliştirmede Sıcak Modül Değişimi |
| import map | modül belirticisini URL'ye eşleyen tarayıcı haritası |
| bağlama | değerlendirme öncesi importu export binding'ine bağlayan aşama |
| SBOM | Yazılım Malzeme Listesi; bileşen ve sürüm envanteri |
| declaration dosyası | JavaScript uygulaması üretmeyen `.d.ts` tür açıklaması |
| `satisfies` | ifadenin çıkarımını koruyan uyumluluk denetimi |

Tablo 7.9 bir hatırlama aracıdır; bölüm boyunca geliştirilen mekanizma ve kanıtın
yerine geçmez.

Öğretim için üç 110 dakikalık oturum ve laboratuvar önerilir. İlk oturumda modül
kartlarını fiziksel grafik olarak düzenleyin, Network istekleriyle eşleyin ve
çözümleme, getirme, parse, bağlama, değerlendirme hatalarını sınıflandırın. İkinci
oturumda paket alanları, kilit, SBOM, peer conflict ve Vite geliştirme/üretim
yollarını inceleyin. Üçüncü oturumda statik iddia ile runtime kanıtını
karşılaştırın; `satisfies`, generic ilişki, discriminated union ve validator'ı
canlı yazın. Her komuttan önce “başarı neyi kanıtlar?” sorusunu sorun.

Yerel modül atölyesinde, denemelerden önce öğrencilerden hangi
başarısız içe aktarmanın bir değerlendirme kaydı bırakacağını
tahmin etmelerini isteyin. İki istek de 200 durumuyla
sonuçlandığında neden farklı aşamalarda hata çıkabileceğini
Network kaydı ve tarayıcı mesajıyla açıklamalarını isteyin.

JavaScript tür denetimi atölyesinde, tarayıcı çalışmadan
önce TypeScript'in hangi hatayı bildirebileceğini öğrencilere
tahmin ettirin. Sonra proje denetimi başarılıyken reddedilen
iki JSON yanıtını gösterin ve her kaydı hangi denetimin
reddettiğini sorun.

## Standartlar ve ileri okuma

- [ECMAScript modülleri](https://tc39.es/ecma262/#sec-modules) bağlama ve
  değerlendirme dil modelini tanımlar.
- [WHATWG HTML modül scriptleri](https://html.spec.whatwg.org/multipage/webappapis.html#integration-with-the-javascript-module-system)
  tarayıcı bütünleşmesini tanımlar.
- [MDN JavaScript modülleri](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules)
  erişilebilir örnek ve hata ayıklama sunar.
- [npm package.json](https://docs.npmjs.com/cli/v11/configuring-npm/package-json/)
  ve [package-lock.json](https://docs.npmjs.com/cli/v11/configuring-npm/package-lock-json/)
  üst veri ile yeniden üretilebilir çözümlemeyi açıklar.
- [Node.js paketleri](https://nodejs.org/api/packages.html) ESM/CommonJS ayrımını,
  `exports`, `imports` ve koşullu girişleri belgeler.
- [npm SBOM](https://docs.npmjs.com/cli/v11/commands/npm-sbom/) bileşen envanteri
  komutunu ve desteklenen çıktı biçimlerini açıklar.
- [Vite kılavuzu](https://vite.dev/guide/) geliştirme, build ve environment
  davranışının güncel kaynağıdır.
- [TypeScript Handbook](https://www.typescriptlang.org/docs/handbook/intro.html)
  modül, narrowing, nesne ve generic için temel kaynaktır.
- [Type declaration'ları](https://www.typescriptlang.org/docs/handbook/2/type-declarations.html)
  `.d.ts`, platform kitaplıkları, paketle gelen türler ve DefinitelyTyped ilişkisini;
  [TypeScript 6.0 notları](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-6-0.html)
  güncellemeye duyarlı compiler değişikliklerini açıklar.
- [ESLint yapılandırması](https://eslint.org/docs/latest/use/configure/configuration-files)
  ile [Prettier yapılandırması](https://prettier.io/docs/configuration) depo içi
  analiz ve biçim sözleşmelerini açıklar.
- [University of Helsinki Full Stack Open: TypeScript](https://fullstackopen.com/en/part9)
  tür güvenli web uygulaması için güncel, etkinlik odaklı karşılaştırma sunar.

**Teknik inceleme:** 9 Aralık 2026. Test edilen proje Node.js 26, TypeScript
6.0.2, Vite 8.4.2, ESLint 10.16.0, typescript-eslint 8.75.0, Prettier 3.10.2 ve
tsx 4.23.15 sürümlerini sabitler. Her dönem destek, peer aralığı, güvenlik
bildirimi, tarayıcı modül davranışı ve build çıktısı yeniden incelenmelidir.
