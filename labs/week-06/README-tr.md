# 6. Hafta Laboratuvarı - Eşzamansız Campus Hub

Bu klasör, 6. Bölümdeki *Eşzamansız JavaScript ve Web API'leri* laboratuvarının
öğrenci çalışma alanıdır. Amaç; tarayıcıyı dondurmadan etkinlik verisi yükleyen,
yükleniyor/boş/hata/hazır durumlarını açıkça gösteren, eski istekleri iptal eden
ve kaydedilen etkinlikleri güvenli biçimde saklayan Campus Hub sayfasını
tamamlamaktır.

Çalışmaya `labs/solutions/week-06` klasöründen başlamayın. O klasör öğretim
elemanı için test edilmiş referans çözümü içerir. Kendi kanıtlarınızı kaydettikten
sonra karşılaştırma amacıyla kullanın.

## Klasör yapısı

- `index.html`: sayfa yapısı, durum bölgesi, sonuç listesi ve kart şablonu;
- `styles.css`: düzen, kartlar ve görünür klavye odağı;
- `api.js`: Fetch, HTTP, medya türü, JSON ve veri doğrulama sınırı;
- `storage.js`: güvenli okuma, yazma ve değişmez kayıt durumu;
- `app.js`: durum, çizim, iptal, olaylar ve sekmeler arası eşitleme;
- `data/events.json`: yerel öğretim verisi;
- `advanced-lab-tr.md`: sekiz ileri kanıt etkinliği.

## 1. Doğru dizinde iki terminal açın

Visual Studio Code'da `package.json`, `book`, `labs` ve `scripts` klasörlerini
içeren depo kökünü açın. **Terminal > New Terminal** komutuyla ilk terminali
açın ve şunları çalıştırın:

```powershell
Get-Item package.json
Get-Location
npm run serve:week06
```

Bu terminal sunucuyu çalıştırdığı için **sunucu terminali** olarak adlandırılır.
Açık bırakın ve tarayıcıda terminalin yazdığı `http://localhost:8000/` adresini
açın.

İkinci kez **Terminal > New Terminal** seçin. Bu **komut terminalinde** testleri
ve Git komutlarını çalıştıracaksınız. “Sunucu terminali” farklı bir terminal
türü değildir; içinde sunucu süreci çalıştığı için bu adı alır.

## 2. JavaScript'i değiştirmeden isteği inceleyin

`F12` veya `Ctrl+Shift+I` ile Geliştirici Araçlarını açın. **Network** panelini
seçip sayfayı yenileyin. `events.json` satırında Request URL, durum kodu,
`Content-Type`, Response ve Initiator bilgilerini kaydedin. Beklenen durum `200`
ve JSON medya türüdür.

## 3. Numaralı görevleri tamamlayın

`api.js` içindeki **TODO 1-4** görevlerinde dizi ve kayıt doğrulamasını, Fetch
seçeneklerini, başarısız HTTP yanıtını, medya türünü, tek seferlik gövde okumayı
ve sınırlı gecikme hesabını uygulayın.

`storage.js` içindeki **TODO 5-7** görevlerinde hatalı JSON'a karşı güvenli
okumayı, başarısız olabilen yazmayı ve girdi kümesini değiştirmeyen
`toggleSaved` işlemini tamamlayın.

`app.js` içindeki **TODO 8-12** görevlerinde güvenli kart üretimini, dört arayüz
durumunu, `aria-busy` bilgisini, `AbortController` ile iptali, eski yanıt
korumasını, olay devrini, kayıt hatası mesajını ve odağın geri yüklenmesini
tamamlayın.

## 4. Testleri çalıştırın

Komut terminalinde şu komutu çalıştırın:

```text
npm run test:week06
```

Başarılı çalışmanın son satırı şöyledir:

```text
Week 6 asynchronous JavaScript, Fetch, storage, and resilience checks passed.
```

## 5. Tarayıcı kanıtlarını toplayın

- Network panelinde `events.json`, `200` ve JSON medya türü görünmelidir.
- Yükleniyor durumundan sonra dört kart oluşmalıdır.
- Reload kartları çoğaltmamalıdır.
- Kaydedilen seçim sayfa yenilendiğinde korunmalıdır.
- Aynı origin'e ait ikinci sekme değişikliği almalıdır.
- `./data/missing.json` anlamlı HTTP hata durumu üretmelidir.
- `./index.html` medya türü hatası üretmelidir.
- Sonuç bölgesi yükleme sırasında `aria-busy="true"`, sonunda `false` olmalıdır.
- Klavye odağı kaydetme ve yeniden çizim sonrasında görünür kalmalıdır.

Hata deneylerinden sonra doğru adres olan `./data/events.json` değerini geri
yükleyin.

## 6. İleri laboratuvarı ve teslimi tamamlayın

[`advanced-lab-tr.md`](advanced-lab-tr.md) dosyasındaki sekiz istasyonu yapın.
Her istasyon için tahmin, gözlenen kanıt, açıklama ve düzeltme ya da mühendislik
kararı yazın.

Referans davranışı görmek için öğrenci sunucusunu `Ctrl+C` ile durdurup şu komutu
çalıştırabilirsiniz:

```text
npm run serve:week06:solution
```

Kendi çalışmanızı depo kökünden kaydedin:

```text
git status
git add labs/week-06
git commit -m "Complete Week 6 asynchronous Campus Hub lab"
git push
```

Commit kimliğini, Console ve Network kanıtlarını, erişilebilirlik durumu
kanıtını, depolama hata testini ve sekiz ileri laboratuvar kaydını teslim edin.

## Sık karşılaşılan sorunlar

- `ENOENT` ve `package.json` hatası: terminal yanlış dizindedir. `Get-Location`
  ile konumu bulun ve depo köküne geçin.
- Siteye ulaşılamıyor: sunucu çalışmıyor, komut hata vermiş veya yanlış port
  açılmıştır.
- Beyaz sayfa: Console'daki ilk hatayı ve Network'teki HTML, JavaScript ve JSON
  isteklerini inceleyin.
- Değişiklik görünmüyor: `labs/week-06` dosyasını düzenlediğinizi doğrulayın,
  kaydedin ve sayfayı zorla yenileyin.
- Port 8000 kullanımda: önceki sunucuyu kendi terminalinde `Ctrl+C` ile durdurun.

İngilizce ayrıntılı kılavuz [`README.md`](README.md) dosyasındadır.
