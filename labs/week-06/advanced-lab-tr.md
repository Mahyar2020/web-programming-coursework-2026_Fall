# Hafta 6 İleri Laboratuvarı - Dayanıklılık ve Kanıt

Bu laboratuvarı Campus Hub yükleyicisi çalıştıktan sonra tamamlayın. Her istasyon
için laboratuvar notunuza dört bölüm yazın: **tahmin**, **gözlenen kanıt**,
**açıklama** ve **onarım veya karar**.

1. İngilizce etkinlik dosyasındaki task/microtask kodunun beş satırlık sırasını
   çalıştırmadan önce tahmin edin; sonra Console kanıtıyla açıklayın.
2. Aynı üç promise ile `Promise.all`, `allSettled`, `any` ve `race` sonuçlarını
   karşılaştırın; bütün girdiler reddedildiğinde `AggregateError.errors`
   değerini inceleyin.
3. Bilerek işlenmemiş rejection üretin; önce `try`/`catch` ile, sonra açıkça
   gözlenen fire-and-forget işlemi olarak onarın.
4. `events.json` response gövdesini iki kez okumayı deneyin; `bodyUsed` ve hata
   kanıtını kaydedin. İkinci deneyde ilk okumadan önce `clone()` kullanın.
5. View controller ile `AbortSignal.timeout(100)` değerini `AbortSignal.any`
   içinde birleştirin; timeout ve açık iptal nedenlerini karşılaştırın.
6. Öğretim elemanının onayladığı cross-origin endpoint için origin, method,
   authored headers, `OPTIONS`, izin başlıkları, credentials ve okunabilir yanıtı
   içeren CORS kanıt formu hazırlayın. Tarayıcı güvenliğini kapatmayın.
7. Accessibility/Elements panelinde `role="status"`, `aria-busy`, disabled
   durumu ve klavye odağını doğrulayın; tam duyuru metnini kaydedin.
8. Kaydedilen değeri bozuk JSON yapın ve sayfayı yenileyin. Ardından `setItem()`
   içinde `QuotaExceededError` fırlatan sahte storage ile adapter'ı test edin;
   sayfayı çalışır tutan doğru kullanıcı mesajını tasarlayın.

Teslimde sekiz dört-bölümlü kayıt, Console izi, Network kanıtı,
erişilebilirlik-durumu kanıtı, storage hata testi ve Git commit kimliği bulunur.
Ayrıntılı kod parçaları ve sorular `advanced-lab.md` dosyasındadır.
