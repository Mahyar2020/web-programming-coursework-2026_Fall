# Ek C - Campus Hub temeller laboratuvarı

[Öğrenci laboratuvarında](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall/tree/main/labs/foundations-clinic)
komutları ve kaynak dosyaları bulabilirsiniz. Ek okuma için
[W3C form rehberine](https://www.w3.org/WAI/tutorials/forms/),
[Fetch standardına](https://fetch.spec.whatwg.org/) ve
[MDN modül rehberine](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules)
başvurabilirsiniz.

Bu ek, 0-4. bölümlerin yeni inceleme adımlarını ve 0-7. bölümlerde kullanılan
ortak tarayıcı çıktılarını bir araya getirir. 5-7. bölümlerin yeni inceleme
adımları ilgili oturumların içindedir.

## 0. bölüm - Sunucuyu çalıştıran terminali belirleyin

`package.json` dosyasının bulunduğu depo kökünde `npm run serve:clinic` komutunu çalıştırın. Terminali açık bırakın. Sunucunun çıktısında hangi klasörün sunulduğunu ve hangi yerel adresin kullanılacağını görün. Tarayıcıda `http://127.0.0.1:8078/` adresini açın. Adresteki `:8078`, tarayıcının hangi bağlantı noktasına istekte bulunacağını belirtir. Komut sunucuyu başlatır, tarayıcı sekmesini açmaz.

Aynı depo kökünde ikinci bir terminal açıp `npm run test:clinic` komutunu çalıştırın. Son satırda `Foundations clinic passed: files, HTTP, fixture validation and filtering.` yazmalıdır. Test kendi geçici sunucusunu başlatır ve 8078 numaralı bağlantı noktasına bağlı değildir. İlk terminalde Ctrl+C tuşlarına bastıktan sonra sayfayı yenileyin. Önceden yüklenmiş sayfa yenilenene kadar ekranda kalabilir, ancak kapanan sunucu yeni isteğe yanıt veremez. Adres hâlâ çalışıyorsa o bağlantı noktasını başka bir işlemin kullanıp kullanmadığını inceleyin.

## 1. bölüm - Sayfa açıldığı hâlde veri gelmeyebilir

Laboratuvar sunucusu çalışırken `http://127.0.0.1:8078/` adresine gidin. Geliştirici araçlarında **Network** panelini açın ve sayfayı yenileyin. Önce `/` adresine yapılan belge isteğini, sonra `events.json` isteğini bulun. İki yanıt da `200` durum kodunu taşıyabilir, ancak biri HTML belgesini, diğeri JSON verisini getirir. Tarayıcı önce sayfanın iskeletini alır. Ardından modül veriyi ister. Görseldeki tarayıcı ve sunucu simgeleri iki ucu, oklar ise istek ve yanıt yönlerini gösterir.

**Eksik dosyayı dene** düğmesine basın. Belge daha önce geldiği için arayüz ekranda kalır. Veri isteğinin `404` ile sonuçlanması ne bağlantının kurulamadığı ne de etkinlik listesinin boş olduğu anlamına gelir. Network panelindeki iki satırı kullanarak farkı açıklayın. Durum kodu bütün sayfaya değil, tek bir yanıta aittir.

## 2. bölüm - Tarayıcının form hakkında ne bildiğini inceleyin

Laboratuvarda **En az boş yer sayısı** etiketine tıklayın. Odak sayı alanına geçmelidir. Etiketin `for` değeri alanın `id` değeriyle eşleşir. Bu ilişki uygulamanın olay işleyicilerine bağlı değildir. Alanın `name` değeri ise gönderilen verinin adını belirler. Alandayken Tab tuşuyla ilerleyin ve düğmeleri üzerlerindeki adlardan tanıyın. Süzme düğmesi formu gönderir. Veri düğmelerindeki `type="button"`, veri yüklemenin form gönderimini yanlışlıkla tetiklemesini önler.

Alanı temizleyip **Etkinlikleri süz** düğmesine basın. Alandaki `required` niteliği geçersiz gönderimi tarayıcının engellemesini sağlar. Uyarının metni tarayıcıya ve dile göre değişebilir. Alan içindeki geçici bir ipucu, görünür etiketin görevini üstlenmez ve alanı zorunlu kılmaz. Ders sırasında etiket ilişkisini, gönderilen alan adını ve geçerlilik kuralını kaynak kodda ayrı ayrı gösterin.

## 3. bölüm - Kart genişliğini aygıta değil içeriğe göre belirleyin

Laboratuvar penceresini genişten dara doğru küçültün. JavaScript kart sırasını değiştirmeden kartlar yeni sütunlara yerleşir. `styles.css` içindeki `min(100%, 16rem)`, sütuna ayrılan en küçük genişliğin ızgaranın kullanılabilir alanını aşmasını önler. Dıştaki `minmax(..., 1fr)` sütunların genişlemesine izin verir. `auto-fit`, kullanılmayan sütunları kapatır. Böylece iki kart kalan alanı paylaşır. `16rem`, belirli bir telefonun ölçüsü değil, okunabilirlik için verilen bir tasarım kararıdır.

Sütun alt sınırını geçici olarak yalnızca `16rem` yapın. Pencereyi bu genişlik ve çevresindeki iç boşlukların toplamından daha dar hâle getirdiğinizde ne olacağını tahmin edin. Izgara, düzenin geri kalanı uyarlanabilir olsa bile taşabilir. Değişikliği geri alın. Ardından yüzde 200 yakınlaştırmada düğmeleri ve kart başlıklarını inceleyin. Geniş ve dar ekran görüntüleri yalnızca gözlemlediğiniz iki düzeni kanıtlar.

## 4. bölüm - Sınırdaki değeri elle izleyin

Üç kayıtta sırasıyla 5, 2 ve 0 boş yer vardır. Eşik 2 iken **Etkinlikleri süz** düğmesine basmadan önce hangi kartların kalacağını yazın. `model.js` dosyasındaki `selectEvents` işlevi hesaplanan değeri `>= minimum` ile karşılaştırır. Bu nedenle tam 2 boş yeri olan etkinlik de kalır. Eşik 0 ise üçü de, 5 ise yalnızca ilki kalır. Eşik 6 ise hiçbir kart görünmez. `filter` seçilen öğelerin dizideki sırasını korur.

Depo kökünde `npm run test:clinic` komutunu çalıştırın ve test sonucunu ekrandaki kartlarla karşılaştırın. Test, modeli tarayıcıdan bağımsız çağırır. Doğru bir ekran görüntüsü hatalı girişlerin reddedildiğini tek başına göstermez. Model testinin başarılı olması da olay işleyicilerinin doğru bağlandığını kanıtlamaz.

## Tarayıcı çıktıları

Şekil C.1'de başlangıç eşiği 2'dir. Tam 2 boş yeri olan kart da görünür.
Üstteki çizimde tarayıcı ve yerel sunucu, aralarındaki oklarla birlikte
gösterilmiştir. Bir ok isteğin, diğeri yanıtın yönünü temsil eder.

<!-- media:clinic-ready -->

Şekil C.2'de aynı kartlar tek sütuna yerleşir. Form düğmeleri bir alt satıra
geçebilir, ancak belge içindeki sıraları değişmez.

<!-- media:clinic-narrow -->

Şekil C.3'te veri dosyası bulunamamıştır. Belge ve form ekranda kalır, kart
listesi temizlenir ve durum mesajı başarısız veri isteğini bildirir.

<!-- media:clinic-error -->
