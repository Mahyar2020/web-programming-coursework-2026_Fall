# Hafta 7 genişletme laboratuvarı

TODO 1-12 tamamlandıktan sonra bu incelemeyi yapın. Her etkinlik için tahmininizi,
gözlediğiniz kanıtı ve açıklamanızı ayrı ayrı yazın.

1. Network paneli açıkken `concepts.html` sayfasını yenileyip çalışma zamanı modül
   grafiğini çizin. Yalnız tür importunun neden tarayıcı isteğinden silinebildiğini
   açıklayın.
2. Bir çözümleme hatası oluşturup onarın. Yükleme aşamasını sınıflandırın ve ilk
   Console ile Network kanıtını koruyun.
3. Bir `increment()` çağrısı ekleyip canlı binding çıktısındaki değişimi açıklayın.
4. `configuration.defaultCategory` için geçersiz literal verin; typecheck tanısını
   kaydedip assertion kullanmadan onarın.
5. `boundary.ts` dosyasındaki kuralı inceleyin. İki değer de negatif olmayan
   tam sayı olmalı ve `registered <= capacity` koşulu sağlanmalıdır. Dolu bir
   etkinliği, kesirli bir değeri ve kapasite aşımını sınayın. JavaScript'te
   zincirleme karşılaştırma kullanmayın.
6. `dist` içindeki üç HTML girişini ve bunların ortak ya da sayfaya özgü
   kod parçalarını karşılaştırın.
7. Bağımlılık ağacını inceleyin, Vite'ın neden kurulduğunu açıklayın ve SBOM üretin.
8. Klavye, yüzde 200 zoom ve açık başarısız-fetch durumunu sınayın.

## Üretim çıktısının sunulmasını inceleyin

Depo kökünde aşağıdaki komutları çalıştırın. İkinci komut çalışırken
tarayıcıda `http://127.0.0.1:8077/` adresini açın.

```text
npm run build:week07
node scripts/serve-static.mjs labs/solutions/week-07/dist 8077
```

1. Network panelini açıp sayfayı yenileyin. Etkinlik verisi isteğinin adresini,
   durum kodunu ve yanıt türünü yazın. `200` durum kodunu, `application/json`
   türünü ve örnek etkinlik dizisini görmelisiniz.
2. Sayfa isteği başarılı olduğu hâlde etkinlik kartlarının neden
   görünmeyebileceğini açıklayın. Belge isteğini veri isteğiyle karşılaştırın.
   `new URL("./data/events.json", import.meta.url)` Vite'a bir varlık
   başvurusu bildirir. `fetch` işlevine verilen düz metni ise tarayıcı çalışma
   sırasında çözümler ve bu metin dosyanın kopyalanmasını sağlamaz.
3. Ctrl+C ile sunucuyu durdurun. `npm run test:week07` sonucunu kaydedin.
   HTTP denetiminin tek başına kartların ekrana çizildiğini neden
   kanıtlamadığını açıklayın. Tarayıcı çıktısının ekran görüntüsünü ekleyin.

`node_modules` veya elle değiştirilmiş `dist` göndermeyin. Kaynak, test, değiştiyse
kilit dosyası ve kısa kanıt raporu gönderin.
