# Hafta 6 İleri Laboratuvarı - Referans Tartışması

1. Sıra `1, 2, 3, 4, 5` olur. Geçerli script tamamlanır; microtask'lar kuyruğa
   eklenme sırasını korur; sıfır gecikmeli timer daha sonraki task'tır.
2. Belirtilen sürelerle `all` 20 ms hatasıyla reddedilir; `allSettled` bütün
   sonuçları girdi sırasında verir; `any` ve `race` 10 ms başarısıyla fulfilled
   olur. Bütün girdiler reddedilirse `any`, nedenleri taşıyan `AggregateError`
   üretir.
3. Doğru sahiplik `await` ile `try`/`catch` ya da
   `void operation().catch(reportFailure)` biçimindedir. Global listener eksik
   sahipliği bulur, özelliğin olağan kurtarmasını yapmaz.
4. İlk body okumasından sonra `bodyUsed` true olur ve ikinci okuma reddedilir.
   `clone()` gövde bozulmadan önce çağrılmalıdır; büyük stream'lerde buffering
   maliyeti vardır.
5. `AbortSignal.any` ilk iptal nedenini benimser. Timeout ile uygulamanın verdiği
   açık `DOMException` farklıdır ve kullanıcı mesajı buna göre seçilebilir.
6. Adres çubuğu gezinmesi, çağıran betiğe cross-origin gövdeyi okuma izni vermez.
   Safelisted olmayan yöntem veya başlık preflight doğurur; izni sunucu verir.
7. Kanıt accessibility tree'dedir: status nazik duyuru yapar, `aria-busy`
   tutarlı güncellemeyi sınırlar, disabled yinelenen işi önler ve odak atlamaz.
8. Bozuk JSON boş doğrulanmış Set'e dönüşmelidir. Kota hatasında bellek durumu
   korunur, “kaydedildi” denmez ve kullanıcıya uygun geri dönüş sunulur. Kota,
   saklama, kapsam ve güven birbirinden farklıdır.
