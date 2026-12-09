# Ek G - Oturum 3 için duyarlı yerleşim atölyesi

Campus Hub'da “Tasarım atölyesi” kartını hem ana alanda hem de yan sütunda
göstereceğiz. İki kartın metni, görseli ve kaynak kodu aynı. Öyleyse biri
yan yana, diğeri alt alta nasıl yerleşiyor? Yanıtı bulmak için pencerenin
genişliğini değiştirmeden önce kartlara ayrılan alanı ölçün. Ardından
uzun bir kayıt kodunun niçin taştığını iki ayrı deneyle inceleyin.

## G.1 Ölçeceğiniz kutuyu belirleyin

Basamaklı Stil Sayfaları (Cascading Style Sheets, CSS), atölyenin iki
yerleşim kararını ayrı ayrı verir. Medya sorgusu (media query) tarayıcının
görüntü alanına bakar. Yeterli yer varsa sayfada bir yan sütun ve bir ana
sütun açar. Kapsayıcı sorgusu (container query) ise her kartı çevreleyen
çerçevenin içerik kutusunu ölçer. Soldan sağa yazılan bu sayfada ölçülen
değer, iç dolgu ve kenarlıklar çıkarıldıktan sonra kalan genişliktir.

Bir kapsayıcı, kendi genişliğini sorgulayıp kendisini yeniden biçimlendirmez.
Burada `.frame` ölçülür, `.event-card` onun alt öğesi olarak yeni kuralı
uygular. Böylece tarayıcı, kartın içini yerleştirmeden önce sorgunun sonucunu
belirleyebilir. Sorgunun uygulanmadığı durumda tek sütunlu kart kullanılabilir
kalmaya devam eder.

Tarayıcının başlangıç yazı boyutu ve sayfanın kök yazı boyutu 16 CSS pikseli
olduğunda iki eşik sırasıyla `54 × 16 = 864` ve `26 × 16 = 416` CSS
pikselidir. Bunlar cihaz boyutu etiketleri değildir. Kartın yanında metne
yer kalıp kalmadığını görmek için belirlenmiş eşiklerdir.

## G.2 Atölyeyi başlatıp iki kartı karşılaştırın

Visual Studio Code'da **File > Open Folder** menüsünden
`web-programming-coursework-2026_Fall` klasörünü açın. Sol taraftaki
dosya gezgininde `package.json` dosyası ve `labs` klasörü aynı düzeyde
görünmelidir. **Terminal > New Terminal** ile komut yazacağınız paneli
açın. Windows Komut İstemi'nde veya PowerShell'de şunları çalıştırın:

```text
dir package.json
npm run serve:layout-context
```

İlk komut yalnızca dosyayı listeler. Dosya görünmezse doğru klasörü açın.
Dosya varsa ancak npm bu komutu bulamıyorsa deponun güncel kopyasını açıp
açmadığınızı kontrol edin. İkinci komut yerel sunucuyu başlatır. Dizin
yolu bilgisayarınıza göre farklı olsa da şu satırları görmelisiniz:

```text
Serving <ders klasörünüz>\labs\week-03-layout
Open http://localhost:8083/
Press Ctrl+C to stop.
```

Bu terminali açık bırakın. Tarayıcının adres çubuğuna
`http://localhost:8083/tr.html` yazın. İngilizce sayfaya dönmek için
**English** bağlantısını kullanın. 8083 zaten kullanımdaysa önce
atölyenin açık olup olmadığını kontrol edin. Bağlantı noktasını başka bir
uygulama kullanıyorsa onu kapatmadan
`node scripts/serve-static.mjs labs/week-03-layout 8183` komutuyla 8183'ü
kullanabilir ve `http://localhost:8183/tr.html` adresini açabilirsiniz.

Düzenleyicide `labs/week-03-layout/tr.html` ve `styles.css` dosyalarını
açın. İki `article` öğesindeki başlık, görsel ve sınıf adları aynıdır.
Tarayıcıda yakınlaştırmayı yüzde 100'e getirin. **F12** veya
**Ctrl+Shift+I** ile Geliştirici Araçları'nı açın. Chrome ya da Edge'de
öğe seçicinin yanındaki cihaz araç çubuğunu açın. **Responsive** seçeneğini
kullanarak görüntü alanının genişliğini 1140 CSS pikseline ayarlayın.
Şekil 3.14'te yan sütundaki görsel metnin üstünde, ana sütundaki görsel
ise metnin yanındadır.

```css
.frame { container: event-frame / inline-size; }

@media (min-width: 54rem) {
  .contexts { grid-template-columns: minmax(0, 18rem) minmax(0, 1fr); }
}

@container event-frame (inline-size >= 26rem) {
  .event-card { grid-template-columns: 7rem minmax(0, 1fr); }
}
```

<!-- media:layout-context-wide -->

İlk kural çerçeveye ad verir ve içerik kutusunun satır doğrultusundaki
boyutunu sorgulamaya açar. İlk koşul dıştaki çerçeveleri, ikinci koşul
ise kartın içini yerleştirir. Öğe seçiciyle önce `.frame` öğesini
seçip **Computed** panelindeki kutu modelinden iç genişliği okuyun.
Sonra `.event-card` öğesini seçip `grid-template-columns` değerine bakın.
İki piksel değeri iki sütun olduğunu gösterir.

1140 CSS pikselinde yapılan ölçümde yan çerçevenin iç genişliği 258,8,
ana çerçeveninki 693,2 pikseldi. 416 pikseli yalnızca ana çerçeve aştı.
Görüntü alanını 700'e düşürdüğünüzde sayfa tek sütuna iner. Buna rağmen
iki çerçeve de 613,8 piksel içerik alanı sunduğu için kartların içi iki
sütunlu kalır. 320 pikselde ise Şekil 3.15'teki gibi hem çerçeveler hem
de kartın içindeki öğeler alt alta dizilir. Yazı ayarlarınız farklıysa
tarayıcının ölçtüğü değeri esas alın.

<!-- media:layout-context-narrow -->

## G.3 Sütun taşması ile metin taşmasını ayırın

Kartların altındaki **Hangisi taşıyor?** deneyinde **Otomatik alt sınır**
seçeneğini işaretleyin. İlk sütunda `1fr` yazması alt sınırının sıfır
olduğu anlamına gelmez. Bu örnekte boşluksuz ve bölünemeyen kayıt kodu,
sütunun otomatik alt sınırını belirler. Sütun genişler, yanındaki durum
bilgisini görünür alanın dışına iter. `.probe-grid` öğesini seçin ve
ızgara çizgilerini gösteren **Grid** katmanını açın. Sütunların kenarını
ızgara kutusunun kenarıyla karşılaştırın. Deney, sayfanın tamamı yerine
kendi kutusu içinde yatay kaydırmaya izin verir.

**Sütunun alt sınırı sıfır** seçeneği `minmax(0, 1fr)` uygular. Sütun artık
daralabilir ve durum bilgisi ızgaranın içine sığar. Ancak satır bölme hâlâ
yasaktır. Sütunun kenarı kutunun içinde kalsa da metin kendi hücresinin
kenarını aşar. Birinci ölçüm sütun, ikinci ölçüm içerik hakkındadır.

**Sıfır alt sınır + satır bölme** seçeneğinde iki sorun da çözülür.
Şekil 3.14 bu onarımı gösterir. Aşağıdaki iki bildirim tam stil dosyası
değildir. Deneydeki onarımın temelini gösterir:

```css
.probe-grid { grid-template-columns: minmax(0, 1fr) auto; }
.probe-token { overflow-wrap: anywhere; }
```

`overflow-wrap: anywhere`, satıra sığmayan boşluksuz dizinin karakterler
arasından bölünmesine olanak tanır. Bunun için `white-space: nowrap`
gibi bir kuralın satır bölmeyi engellememesi gerekir. Bu bölünme olanakları,
içeriğin sığabileceği en dar boyut (`min-content`) hesaplanırken de
değerlendirilir. Kayıt kodunu kopyaladığınızda harfler ve sayılar
değişmez. Buna karşılık girintisi korunması gereken bir kod örneği için
kendi içinde kaydırılabilir bir kutu daha iyi bir seçim olabilir.

HTML (HyperText Markup Language, Hiper Metin İşaretleme Dili) seçenek
grubunu tanımlar. Seçimin durumunu tarayıcı tutar. CSS'teki `:has()`
seçicisi işaretli girdiye bakarak iki hatalı kuraldan birini devreye
alır. Bu deneyde JavaScript çalışmaz.

## G.4 Onarımı doğrulayın

Son seçeneği işaretleyin. 320 CSS pikselinde kayıt kodunun tamamını
okuyabildiğinizi ve durum bilgisinin göründüğünü kontrol edin. Tab ile
seçenek grubuna ulaşın ve ok tuşlarıyla seçimi değiştirin. Odak çizgisi
görünür kalmalıdır. Son seçeneğe dönün. Sonra cihaz benzetimini kapatıp
normal pencerede ayrıca yakınlaştırma deneyi yapın. 320 CSS pikseli,
dikey kaydırılan içerik için Web İçeriği Erişilebilirlik Yönergeleri
(Web Content Accessibility Guidelines, WCAG) kapsamındaki yeniden yerleşim
deneylerinden biridir. Tek başına tüm erişilebilirlik koşullarını doğrulamaz.

Açık sunucunun bulunduğu terminali kapatmadan **Terminal > New Terminal**
ile ikinci terminali açın. Aynı ders klasöründe
`npm run test:layout-context` komutunu çalıştırın. Geçen denetimde
“Layout context passed” satırını görürsünüz. Bu denetim dosyaları ve temel
kuralları doğrular. Yerleşimi doğrulamak için tarayıcıdaki ölçümleri kullanın.
Tesliminizde pencere genişliğini, iki çerçevenin iç genişliğini ve kartların
sütun sayısını yazın. Metin taşması ile sütun taşması arasındaki farkı
kendi ölçümlerinizle açıklayın.

## G.5 Çalışma soruları ve açıklamalı yanıtları

**Soru 17.** Yazı boyutları 16 CSS pikseliyse iki eşiği piksel cinsinden
hesaplayın. 700 piksel görüntü alanında ve 613,8 piksel çerçeve iç
genişliğinde sayfa ve kart kaç sütundur? Kartı 415 piksellik bir çerçeveye
taşırsanız ne değişir?

**Yanıt 17.** Sayfa eşiği `54 × 16 = 864`, kart eşiği `26 × 16 = 416`
pikseldir. 700, 864'ün altında kaldığı için sayfa tek sütundur. 613,8,
416'nın üzerinde olduğu için kart iki sütundur. 415 piksellik çerçevede
kart tek sütuna döner. Pencere genişliği aynı kalabilir. Eşik değerinin
tam kendisi de koşulu sağlar çünkü karşılaştırma `>=` ile yapılır.

**Soru 18.** Izgara 488, ilk sütun 430 CSS pikseli genişliğinde ve durum
etiketi kutunun içinde. Kayıt kodunun `scrollWidth` değeri neden
`clientWidth` değerinden büyük olabilir? Onarımınız nedir?

**Yanıt 18.** `clientWidth` iç dolgu dâhil görünür iç genişliği ölçer.
Kenarlık ve varsa dikey kaydırma çubuğu bu değere girmez. `scrollWidth`
ise kaydırılabilen içeriğin ihtiyaç duyduğu genişliği de hesaba katar.
İlk sütun sığmış olsa bile bölünemeyen metin kendi hücresine sığmaz.
Sıfır alt sınırı koruyup satır bölmeyi etkinleştirin ve uzun diziye
`overflow-wrap: anywhere` uygulayın. Taşanı gizlemek kodun okunamamasına
yol açar. Ondan farklı olarak yumuşak satır bölme, metni değiştirmez.

**Soru 19.** Yalnızca 400 ve 800 piksel görüntü alanlarında ölçüm yapan
bir öğrenci, 26 rem'lik kart eşiğini nasıl daha kesin doğrular? Tek bir
ekran görüntüsünün kanıtlayamayacağı bir klavye deneyi önerin.

**Yanıt 19.** Görüntü alanı yerine çerçevenin içerik kutusunu ölçün.
Kök yazı boyutu 16 pikselken `.frame` öğesine Geliştirici Araçları'nda
geçici olarak `box-sizing: content-box` verin. `inline-size` değeri
415 pikselken bir, 416 pikselken iki kart sütunu bekleyin. Geçici
kuralları kaldırıp gerçek yan sütunu yeniden ölçün. Tab ile seçili
girdiye ulaşın ve ok tuşlarıyla seçimin ve odağın birlikte değiştiğini
gözlemleyin. Ekran görüntüsü bu etkileşimin klavyeyle yapıldığını göstermez.

**Öğretim önerisi.** Öğrenciler 700 pikseldeki sonucu önce tahmin etsin.
Ardından taşma deneyinde yalnızca kaydırma çubuğuna değil, ızgara çizgisine
ve metnin kenarına baksınlar.

**Teknik inceleme, 10 Aralık 2026.**
[MDN CSS yerleşim müfredatı](https://developer.mozilla.org/en-US/curriculum/core/css-layout/),
[kapsayıcı sorguları](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Containment/Container_queries),
[CSS ızgarasında otomatik alt sınır](https://www.w3.org/TR/css-grid-2/#min-size-auto),
[metin taşması ve satır bölme](https://www.w3.org/TR/css-text-4/#overflow-wrap-property)
ve [WCAG yeniden yerleşim rehberi](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html).
Kod ve denetim adımları
[yerleşim atölyesi klasöründe](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall/tree/main/labs/week-03-layout)
yer alır.
