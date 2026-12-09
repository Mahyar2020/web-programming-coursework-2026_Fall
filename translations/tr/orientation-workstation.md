# Ek D - Oturum 0 için güncel çalışma ortamı rehberi

Kuruluma bu ekten başlayın. Önceki Türkçe baskının yönlendirme özetindeki
**Node.js 24** ifadesi bu deponun gereksinimiyle uyuşmaz. Dersin sürüm hattı
**Node.js 26 Uzun Süreli Destek (Long-Term Support, LTS)** sürümüdür.
`package.json` dosyası `>=26 <27` aralığını belirtir. `.nvmrc` dosyası ise
ders için kullanılan belirli 26.x sürümünü kaydeder. Bilgisayarınızda eski
bir sürümle sayfa açılabiliyor olması, bütün ders araçlarının o sürümde
desteklendiği anlamına gelmez. Bu rehber, eski sayfaların yerine kullanılan
güncel kurulum adımlarını ve yeni laboratuvarı bir araya getirir.

## D.1 Bilgisayarı ve çalışma klasörünü hazırlayın

Bu ders için güncel bir Windows, macOS veya Linux bilgisayar, klavye, tarayıcı,
metin düzenleyici, terminal, Git ve Node.js gerekir. Telefon dar ekran
denemeleri için yararlıdır, fakat bilgisayardaki düzenleme ve yerel sunucu
iş akışının yerini tutmaz. Ders dosyaları ve bağımlılıklar için yeterli
boş alan bırakın. Kurumsal bilgisayarda yazılım kurma izniniz yoksa
üniversitenin yazılım merkezini veya laboratuvar sorumlusunu kullanın.
Oturum kapanınca silinen bir masaüstüne tek kopyayı bırakmayın.

İşletim sistemini, işlemci mimarisini (örneğin x64 veya ARM64) ve ders
klasörünün konumunu not alın. İşletim sisteminin saatini kontrol edin.
Yanlış saat bir sertifika veya oturum açma hatasına yol açabilir.
Dosya yöneticisinde uzantıları görünür yapın. Windows'ta Dosya Gezgini'nde
**Görünüm > Göster > Dosya adı uzantıları**, macOS'te Finder'ın gelişmiş
ayarları bu görünümü sağlar. Linux dosya yöneticilerinde seçenek değişebilir.
`index.html.txt` gördüğünüzde son uzantının `.txt` olduğuna dikkat edin.

Bir metin dosyasına `Çalışma` yazın. Dosyayı UTF-8 kodlamasıyla kaydedip
yeniden açın. Uzantı dosyanın kullanım amacını, kodlama ise harflerin hangi
baytlarla saklandığını belirtir. Dosyayı yeniden adlandırmak başka bir
kodlamaya dönüştürmez. Kendinize ait bir `web-course` ana klasörü açın.
Git'in oluşturacağı öğrenci projesi bu klasörün altında, kendi adıyla
ayrı bir klasör olmalıdır.

## D.2 Tarayıcı ile düzenleyicinin görevlerini ayırın

Chrome, Edge ya da Firefox'un desteklenen kararlı sürümünü resmi yayıncıdan
kurun. Tarayıcının adres çubuğu sayfaya gider. Geliştirici araçlarındaki
**Console** o sayfanın ortamında JavaScript çalıştırır. **Network** ise
tarayıcının isteklerini kaydeder. Paneli sayfa açıldıktan sonra açtıysanız
yenileyerek yeni bir istek oluşturun. Windows ve Linux'ta genellikle
F12 veya Ctrl+Shift+I, macOS'te Command+Option+I araçları açar.

[Visual Studio Code (VS Code)](https://code.visualstudio.com/Download)
bir metin düzenleyicidir. Windows'ta uygun mimarideki User Installer'ı,
macOS'te Applications klasörüne taşınan uygulamayı, Linux'ta dağıtımın
uygun paketini kullanın. macOS'te Komut Paleti'nden **Shell Command:
Install 'code' command in PATH** seçeneğiyle komut satırı başlatıcısını
etkinleştirebilirsiniz. Kurulumdan sonra yeni terminal açıp
`code --version` komutunu deneyin. Grafik arayüz açıldığı hâlde komut
tanınmıyorsa düzenleyicinin kendisi değil, komut satırı başlatıcısının
bulunmasıyla ilgili bir sorun vardır.

**File > Open Folder** ile içinde `package.json`, `labs` ve `scripts`
olan dış klasörü açın. Tek bir HTML dosyasını açmak çalışma klasörünü
seçmek değildir. Explorer'da doğru projeyi görmeniz, daha önce açık
kalmış terminalin de aynı klasörde olduğunu göstermez. Komutu yazacağınız
terminalin konumuna ayrıca bakın. Dosyada değişiklik yapıp kaydetmezseniz
sunucu, düzenleyici sekmesindeki yeni metni değil diskteki eski metni okur.

## D.3 Terminalde nerede olduğunuzu kanıtlayın

Terminal, komutları yorumlayan bir kabuk çalıştırır. Windows'ta PowerShell
ve Komut İstemi aynı araç değildir. Aşağıdaki komutlardan yalnızca
kullandığınız ortama ait olanları çalıştırın. Komut örneklerinin başına
`>` veya `$` işareti eklemeyin. Boşluk içeren yolları tırnak içine alın.

**Tablo 0.7 - Çalışma klasörünü ve proje dosyasını doğrulama**

| Ortam | Konumu göster | Proje dosyasını göster |
|---|---|---|
| Windows PowerShell | `Get-Location` | `Get-Item package.json` |
| Windows Komut İstemi | `cd` | `dir package.json` |
| macOS veya Linux | `pwd` | `ls -l package.json` |

Tablo 0.7'deki ikinci komut bir dosyayı gösterir. Doğru *projeyi* tanımak
için yanında `package-lock.json`, `.nvmrc` ve `labs/orientation` yollarını da
arayın. Bir üst klasöre çıkmak için `cd ..` kullanabilirsiniz. Komut
İstemi'nde başka bir sürücüye geçecekseniz `cd /d "tam-yol"` yazılır.
Örnekteki yol yerine kendi bilgisayarınızdaki gerçek yolu yazın.

## D.4 Git ve Node.js'i doğrulayın

[Resmi Git kurulum kaynağından](https://git-scm.com/install/) veya
üniversitenizin onayladığı paket yöneticisinden Git'i kurun. macOS'te
`git --version` komutu geliştirici komut satırı araçlarını kurmayı
önerebilir. Git dosya sürümlerini yerelde kaydeder. GitHub ise uzak depoyu,
erişim izinlerini ve gözden geçirme araçlarını sağlar.

[Node.js indirme sayfasından](https://nodejs.org/en/download) 26.x LTS
hattını ve işlemcinize uygun paketi seçin. Kurulum bittiğinde eski
terminalleri kapatıp yenisini açın. Linux'ta dağıtım deposunun sunduğu
sürüm farklı olabilir. Gerekirse kurumun onayladığı bir sürüm yöneticisinde
`.nvmrc` değerini seçin. Sürüm yöneticisi JavaScript'i değiştirmez.
Terminalde hangi Node çalıştırılabilir dosyasının kullanılacağını değiştirir.

```text
node --version
npm --version
git --version
node -p "process.execPath"
```

İlk satır `v26.` ile başlamalıdır. npm ve Git kendi sürümlerini ayrı
numaralarla bildirir. Son komut, terminalin gerçekten başlattığı Node
dosyasının yolunu gösterir. Kurulumdan sonra hâlâ `v24.` görüyorsanız
yeniden kurmadan önce bu yolu inceleyin. PowerShell'de
`Get-Command node -All`, Komut İstemi'nde `where node`, macOS ve Linux'ta
`type -a node` birden fazla konumu ayırt etmenize yardımcı olur.
Kurumsal bilgisayarda PowerShell npm betiğine izin vermiyorsa
`npm.cmd --version` ile kurulu komut başlatıcısını denetleyin veya
laboratuvar sorumlusundan destek alın. Kurumsal güvenlik ayarlarını
değiştirmeniz gerekmez.

Tarayıcıya JavaScript çalıştırmak için ayrıca Node.js kurulmaz. Console'da
elle yazılan `1 + 2` ifadesi `3`, `typeof document` ifadesi ise
`"object"` üretir. Terminalde `node -e "console.log(1 + 2)"` komutu
yine `3` yazar. `node -e "console.log(typeof document)"` komutu bu kez
`undefined` yazar. Tarayıcının sağladığı Belge Nesne Modeli (Document
Object Model, DOM) Node.js'te kendiliğinden oluşmaz.

## D.5 Yetkili depodan çalışılabilir kopyayı alın

Dersin öğrenme sistemindeki bağlantıyı kullanın. Eğitmen bu dönem için
[ders çalışma şablonunu](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall)
belirttiyse **Use this template > Create a new repository** yoluyla kendi
deponuzu oluşturun. Eğitmenin istediği sahip ve depo adını seçin.
Öğrenci çalışmaları için belirtilen görünürlük ayarını uygulayın
(bu derste **Private**). **Include all branches** kapalı kalır. Yalnız
eğitmen başka şablon dallarını özellikle istiyorsa bu seçeneği açın.

Çok faktörlü kimlik doğrulama (Multi-Factor Authentication, MFA) için
GitHub hesabınızın **Settings > Password and authentication** bölümündeki
iki faktörlü doğrulama yönergelerini izleyin. Kurtarma kodlarını kitap,
ödev veya ekran görüntüsüyle paylaşmayın. Ders kuralları farklı bir giriş
yöntemi gerektiriyorsa kurumun talimatı önceliklidir.

Oluşturduğunuz öğrenci deposunda **Code > HTTPS** bağlantısını kopyalayın.
Projeleri sakladığınız ana klasörde `git clone` komutuna bu adresi verin,
sonra oluşan klasöre girin. `git status` çalışma ağacını, `git remote -v`
uzak deponun adresini gösterir. Adresin eğitmenin şablonu değil, size
atanan depo olduğundan emin olun. Eğitmen zaten kişisel bir depo
oluşturduysa doğrudan onu klonlayın. Klasör zaten varsa ikinci bir
kopya oluşturmak yerine mevcut klasörü bulun. ZIP arşivi dosyaları
taşır, Git geçmişini veya uzak depo ayarını taşımaz.

İlk commit'ten önce adınızı ve e-posta adresinizi kurumun onayladığı
değerlerle ayarlayın. Yalnız bu depoya uygulanması için proje kökünde
`git config --local user.name "Ad Soyad"` ve
`git config --local user.email "onayli-adres@example.edu"` komutlarını
uygun değerlerle çalıştırın. Git'teki yazar bilgisi ile GitHub oturumu
aynı şey değildir. Klonlamanın başarılı olması da yazma iznini kanıtlamaz.

## D.6 Temiz kurulum ile yerel ön denetimi ayırın

Depo kökünde aşağıdaki komutları sırayla çalıştırın.

```text
node scripts/check-workstation.mjs
npm ci
npm test
```

İlk komut paket indirmez. `ROOT OK` gerekli proje dosyalarının bulunduğunu
gösterir. `RUNTIME CHECK` görünüyorsa terminalin etkin Node ana sürümünü
düzeltin. `GIT OK` yerel çalışma ağacını doğrular, uzak sunucuya erişim
denetimi yapmaz. `HTTP SKIP` bu çağrıda sunucu denetiminin istenmediğini
bildirir. `npm ci`, `package-lock.json` dosyasındaki paketleri kurar ve
mevcut yerel `node_modules` klasörünün yerine temiz bir kurulum yapar.
Manifest ile kilit dosyası uyuşmazsa durur, kilit dosyasını yeniden
yazmaz. `npm test` ise kurulan araçlarla projenin tanımladığı
denetimleri çalıştırır. Bir komut başarısız olduğunda sıradaki komuta
geçmeden ilk hata mesajını okuyun.

## D.7 Laboratuvar - kaydedilen dosyanın tarayıcıya ulaşması

Bu etkinlik için paket kurmak gerekmez. Birinci terminalde proje kökünden
aşağıdaki komutu çalıştırın ve terminali açık tutun.

```text
npm run serve:orientation
```

Sunucunun yazdığı satırda `labs/orientation` klasörünü ve 8079 numaralı
bağlantı noktasını görün. Tarayıcıya `http://127.0.0.1:8079/tr.html`
adresini yazın. `127.0.0.1` bu bilgisayarı gösterir. Adresteki 8079,
bu etkinliğin sunucusunun dinlediği bağlantı noktasıdır. Birinci hafta
sunucusunun 8000, Temeller Laboratuvarı'nın 8078 numaralı bağlantı
noktasından farklıdır.

Şekil 0.10 gerçek tarayıcı çıktısını gösterir. Kaynak dosya, yerel sunucu
komutu ve tarayıcı adresi birbirini izler. Bunlar aynı araç değildir.
Tarayıcı, sunucunun dosyadan okuduğu metni gösterir.

<!-- media:orientation-check -->

İkinci terminalde aşağıdaki denetimi çalıştırın.

```text
node scripts/check-workstation.mjs --http
```

Aşağıdaki satırlar denetimin kaydedilmiş HTTP çıktısıdır.
Hipermetin Aktarım Protokolü (Hypertext Transfer Protocol, HTTP) ile
gönderilen her isteğin kendi yanıt durumu vardır.

```text
HTTP OK | GET / -> 200 text/html; charset=utf-8
HTTP OK | GET /tr.html -> 200 text/html; charset=utf-8
HTTP OK | GET /missing-orientation.html -> 404 text/plain; charset=utf-8
```

Son satırdaki `404` beklenen sonuçtur. Dosyanın bulunmadığı sınanır.
`HTTP OK` ifadesi denetimin beklenen yanıtı gözlediğini söyler. `404`
yanıt kodunun başarılı dosya teslimi olduğunu söylemez. Ayrıca `200`
tek başına yeterli değildir. Başka bir laboratuvar da `200` döndürebilir.
Denetim, iki HTML belgesinde bu etkinliğin ayırt edici işaretini arar.

`labs/orientation/tr.html` dosyasını açın ve `id="setup-marker"` yazan
paragrafta görünen **Kontrol noktası A** ifadesini **Kontrol noktası B**
olarak değiştirin. Etikete ve niteliklere dokunmayın. Otomatik kaydetme
kapalıysa önce kaydetmeden yenileyin. Ardından kaydedip tekrar yenileyin.
Network panelinde son `tr.html` satırını seçip **Response** sekmesine
bakın. Tarayıcıda görünen yeni metni yanıtın içinde bulun. Yalnız kendi
deneme değişikliğinizi geri alıp dosyayı kaydedin. Sunucu terminalinde
Ctrl+C tuşlarına basın.

## D.8 Erişilebilirlik, teslim ve hata kaydı

Sayfadaki dil bağlantısına fare kullanmadan Tab ile ulaşın. Odak
çerçevesini görüp Enter ile bağlantıyı açın. Görüntüyü yüzde 200
yakınlaştırıp sıralamanın okunabilir kaldığını inceleyin. Bu, belirli
bir klavye yolunu sınar. Bir sayfanın tüm erişilebilirlik koşullarını
karşıladığını tek başına kanıtlamaz.

Eğitmen istiyorsa `setup-evidence.txt` dosyasına yalnızca sürümleri,
sonucu ve tarih gibi paylaşılabilir kanıtları yazın. Önce `git status`
ile dosya listesini, sonra `git add setup-evidence.txt` ve
`git diff --staged` ile seçtiğiniz içeriği kontrol edin. Ardından
`git commit -m "Record workstation verification"` komutuyla yerel
anlık görüntüyü kaydedin. `git remote -v` ve
`git branch --show-current` ile hedefi doğrulayıp `git push`
komutunu çalıştırın. GitHub'da aynı dalı açıp son commit kimliğini
`git log -1 --oneline` çıktısıyla karşılaştırın.

Yardım isterken ilk hatayı, çalıştırılan komutu ve ondan önce başarıyla
tamamlanan bir denetimi paylaşın. Ekran görüntüsü yararlı olabilir,
ancak hata metni de kopyalanabilmelidir. Parola, kimlik belirteci,
kurtarma kodu ve gereksiz kişisel bilgileri kaldırın.

## D.9 Alıştırmalar, gerekçeli yanıtlar ve ders planı

1. **İki kurulum.** Yükleyici 26'yı kurduğunu söylüyor, ama terminal
   `v24.` yazıyor. Hangi kanıtı istersiniz?
2. **İki proje.** 8079 numaralı bağlantı noktasında `200` geliyor,
   ama beklenen işaret görünmüyor. Hangi iki şeyi karşılaştırırsınız?
3. **İki “hata”.** Eksik dosya `404` dönüyor. Sunucuyu durdurunca
   başka bir istek hiç durum kodu almıyor. Bu sonuçlar neden farklıdır?
4. **İki kayıt.** `git log` yeni commit'i gösteriyor, GitHub göstermiyor.
   Commit silinmiş midir?

**Yanıtlar.** (1) `process.execPath` çalışan dosyayı gösterir. Yeni
bir terminalde komutun hangi kopyayı seçtiğini denetleyin. (2) Sunucunun
`Serving` satırındaki klasörü ve Network panelindeki yanıt gövdesini
karşılaştırın. Başarılı aktarım doğru içeriği garanti etmez. (3) `404`,
bağlantı kurulduktan sonra sunucunun gönderdiği yanıttır. İkinci durumda
sunucuya ulaşılamadığı için HTTP yanıtı yoktur. (4) Commit yerelde
mevcuttur. Önce dalı, uzak adresi ve push çıktısını inceleyin.

**Hızlı yoklama.** `npm ci` ile `npm test` aynı işi mi yapar?
Hayır. İlki kilit dosyasına göre paketleri kurar. İkincisi projenin
tanımladığı denetim komutlarını çalıştırır.

**Öğretim önerisi.** Öğrencilerden ilk on dakikada hangi terminalin
sunucuyu çalıştıracağını göstermelerini isteyin. Sonra, dosyayı
kaydetmeden önce ve kaydettikten sonra ne görüleceğini tahmin etsinler.
Ders sonunda 200/404/bağlantı yok ayrımını, bir Git commit'inin yerel
kimliğini ve uzaktaki karşılığını ayrı ayrı açıklasınlar.

**Teknik inceleme tarihi: 9 Aralık 2026.** Başvuru için
[MDN ortam hazırlığı](https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Environment_setup),
[Node.js sürümleri](https://nodejs.org/en/about/previous-releases),
[npm temiz kurulum kılavuzu](https://docs.npmjs.com/cli/v11/commands/npm-ci/),
[Harvard CS50 Web Git dersi](https://cs50.harvard.edu/web/notes/1/) ve
[GitHub şablon yönergesi](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template)
incelenebilir.
