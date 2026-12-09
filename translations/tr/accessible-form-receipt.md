# Ek F - Oturum 2 için erişilebilir form ve sunucu alındısı

Bir formda gördüğünüz alanların tümü sunucuya gitmez. Klavyeyle çalışan
bir alanın adı da sunucuya gönderilen anahtardan farklı olabilir. Bu
etkinlikte Campus Hub atölye formunu gönderip tarayıcının seçtiği
alanları sunucunun oluşturduğu tabloda göreceksiniz. Örnek gerçek
rezervasyon oluşturmaz, kişisel bilgi istemez ve hiçbir kaydı saklamaz.

**Öğretim önerisi.** Öğrenciler önce gönderilecek beş satırı tahmin
etsin, sonra iki düğmeyi klavyeyle ayrı ayrı çalıştırsın. Değerlendirmede
görünüşten önce doğru isteği, gönderilen sırayı ve düzeltilecek alanı
açıklamalarına bakın.

**Teknik inceleme tarihi: 9 Aralık 2026.** Ayrıntılar için
[HTML form girdi listesi](https://html.spec.whatwg.org/multipage/form-control-infrastructure.html#constructing-the-entry-list)
ve [W3C form bildirimleri rehberi](https://www.w3.org/WAI/tutorials/forms/notifications/)
incelenebilir.

## F.1 Belgenin anlamını ve görevi okuyun

Başlıkları yalnızca görünüşlerine bakarak seçmeyin. “Atölye formu”
veri girişinin, “Sunucu alındısı” ise gönderim sonucunun bulunduğu
bölümü tanımlar. Dar ekranda kutular alt alta gelse de başlıklar
işlevini korur. Klavyeyle ilk bağlantıya ilerleyin. “Ana içeriğe
geç” bağlantısı odaklandığında görünmelidir. Bağlantıyı etkinleştirip
ana içeriğe geçtiğinizi kontrol edin. Bir ekran görüntüsü, odağın
gerçekten hangi öğeye taşındığını tek başına göstermez.

Formdaki `label` öğesinin `for` değeri, denetimin `id` değeriyle
eşleşir. “Yer sayısı (zorunlu)” bu alanın görünür etiketi ve
erişilebilir adıdır. Alanın altındaki dört yer uyarısı
`aria-describedby` ile bağlanan ek açıklamadır. Sunucuya gönderilen
alan adı ise `name="party"` değeridir. Etiketi, açıklamayı ve
gönderim anahtarını aynı şey olarak düşünmeyin.

İlgili seçenekler `fieldset` içinde toplanır, grubun adı
`legend` ile verilir. Onay kutuları bağımsız seçimlerdir.
Paylaşılan `name="interest"` değeri onları tek seçimli hâle
getirmez. Bir radyo düğmesi grubunda ise ortak ad, aynı formdaki
seçeneklerden birinin seçilmesine olanak verir.

## F.2 Gönderim düğmesinden istek gövdesine

Formun varsayılan yöntemi `get` olduğu için **Önizle (GET)** düğmesi
verileri adresin sorgusunda taşır. **İsteği denetle (POST)** düğmesi
formdan sonra yer alır. `form="workshop"` değeri onu
`id="workshop"` olan forma bağlar. `formmethod="post"` bu
gönderim için varsayılan yöntemi değiştirir. Yalnızca gönderimi
başlatan düğme kendi `name` ve `value` çiftini ekler. Dolayısıyla
önizleme `intent=preview`, denetim ise `intent=check` gönderir.

`readonly` ile işaretlenen ve adı bulunan `event` alanı gönderilir.
`disabled` olan iç alan gönderilmez. Bir alana `id` vermek onu
etiketle ilişkilendirebilir; `name` eklenmedikçe sıradan bir metin
alanı gönderime katılmaz. İşaretlenmemiş kutunun kaydı yoktur.
Bu, gönderilen ama değeri boş olan metin alanından farklıdır.
İki konu işaretliyse iki `interest` kaydı gelir. Sunucu alanları
tek değerli nesneye indirgerse seçimlerden birini kaybedebilir.

Bu deneyde POST verisi `application/x-www-form-urlencoded`
biçimindedir. Bu kodlamada boşluk `+`, gerçek artı işareti ise
`%2B` olarak aktarılır. Tarayıcının **Payload** paneli değerleri
çözülmüş olarak gösterebilir. Aktarılan dizgeyi incelemek için ham
görünüme bakın. POST kullanmak şifreleme sağlamaz ve güvenilir
veri üretmez. Dosya yüklemede ise `multipart/form-data` gerekir.
Etkin ve adlandırılmış bir dosya alanında dosya seçilmemişse
standart, adı ve içeriği boş bir dosya girdisi oluşturur.
Sunucu çerçevesi bunu farklı biçimde sunabileceği için alanda
bir kayıt bulunmasını gerçek yükleme kanıtı saymayın.

## F.3 Laboratuvar - önizlemeyi kaydedin

Depo kökünde aşağıdaki komutu çalıştırıp sunucu terminalini açık
bırakın. Bu çalışma için ek paket kurmak gerekmez.

```text
npm run serve:form-receipt
```

`http://127.0.0.1:8082/tr` adresini açın. Geliştirici araçlarında
**Network** panelini açıp **Preserve log** seçeneğini etkinleştirin.
İlk durumda Web ve Tasarım işaretlidir. Klavyeyle **Önizle (GET)**
düğmesine gelin ve Enter'a basın. Şekil 2.9 formu ve sunucu tablosunu
birlikte gösterir. Ok, formdan alınan değerlerin sunucunun yanıtında
görünür hâle gelmesini temsil eder.

<!-- media:form-receipt -->

Adres çubuğundaki sorgu ve alındı tablosundaki satırlar şu kayıtları
gösterir:

```text
party=2&event=studio&interest=web&interest=design&intent=preview
```

Sırasıyla yer sayısı, salt okunur atölye, iki konu ve gönderim
düğmesi yer alır. Devre dışı iç alan, `name` niteliği olmayan
deneme notu ve işaretlenmeyen Veri seçeneği tabloda bulunmaz.

## F.4 Tarayıcının engeli ile sunucu yanıtını ayırın

Yer sayısına `0` yazıp önizlemeyi deneyin. HTML sayısal alt sınırı
`1` olduğu için tarayıcı gönderimi durdurur. Network panelinde
yeni bir belge isteği oluşmadığını doğrulayın. Sonra `6`
yazıp **İsteği denetle (POST)** düğmesine basın. Yer sayısı denetimi
1 ile 8 arasında tam sayı kabul eder. Bu nedenle tarayıcı
bunu sunucuya yollar. Ancak atölyenin istek başına dört yer
kuralı sunucuda uygulanır. Sunucu, Hipermetin Aktarım Protokolü
(Hypertext Transfer Protocol, HTTP) ile `422` yanıtı döndürür.

Şekil 2.10'da dönen yeni sayfada “Bir alanı düzeltin” başlığını,
alana dönen bağlantıyı, önceki seçimleri ve düzeltme önerisini
bulun. Bu iş akışında tarayıcıda çalışan JavaScript yoktur.
`aria-invalid` niteliği hatayı iletir ama veriyi doğrulamaz.
Hata mesajının kimliği `aria-describedby` içinde alanla
ilişkilendirilir.

<!-- media:form-correction -->

Hata özetindeki bağlantıyı klavyeyle izleyip odağın yer sayısı
alanına döndüğünü kontrol edin. Değeri `4` yaparak yeniden
POST gönderin. `200` beklenir. Alanın erişilebilir adı ve
normal yardım metni kalır. Önceki hata mesajı ve
`aria-invalid` durumu yeni sayfada yer almaz.

İkinci terminalde `npm run test:form-receipt` komutunu çalıştırın.
Test iki dilde yanıtları, tekrarlanan adları ve hata durumunda
değerlerin korunmasını denetler. Erişilebilirlik ağacında
etiketin görünmesi, bir ekran okuyucunun bütün duyurularının
sınandığı anlamına gelmez. Klavye, yakınlaştırma ve yardımcı
teknoloji gözlemlerini ayrı ayrı kaydedin. İşiniz bitince
sunucuyu Ctrl+C ile durdurun.

## F.5 Alıştırmalar ve gerekçeli yanıtlar

1. **Aynı ad, iki değer.** Web ve Tasarım işaretliyse hangi
   satırlar oluşur? Sunucu yalnızca son değeri saklarsa neyi kaybeder?
2. **İki başarısız deneme.** `0` neden istek göndermiyor da
   `6` gönderiliyor? Her kararı hangi program veriyor?
3. **Düzeltmeye dönüş.** Kullanıcı klavyeyle sorunlu alana nasıl
   döner? Doğru değer gönderilince ad, açıklama ve durumdan
   hangileri değişir?

**Yanıtlar.** (1) Sırasıyla `interest=web` ve `interest=design`
gelir. Yalnızca son değer tutulursa Web seçimi kaybolur.
(2) Tarayıcı, HTML alt sınırını ihlal eden `0` değerini
engeller. `6` bu sınavı geçer, ancak sunucu dört yer kuralına
göre isteği reddeder. (3) Hata özetindeki bağlantıyı Enter ile
etkinleştirince odak yer sayısı alanına döner. Düzeltmeden sonra
alanın adı ve olağan açıklaması kalır, hata açıklamasıyla geçersiz
durum kaldırılır.

**Hızlı yoklama.** Ekranda yer alan bir kutu, sunucuya mutlaka
veri gönderir mi? Hayır. Gönderilen kaydı formun sahipliği,
denetimin adı, devre dışı olup olmadığı ve o gönderimdeki
seçim durumu belirler.
