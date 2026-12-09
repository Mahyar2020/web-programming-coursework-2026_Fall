# Chapter 1 HTTP journey / Oturum 1 HTTP yolculuğu

## English

1. From the project root, run `npm run serve:http-journey`. It binds to
   local port 8081. No additional packages are needed for this lab.
2. Open Network, turn on **Preserve log**, clear the panel, and navigate
   to `http://127.0.0.1:8081/start`. Identify the redirect and the
   document request it causes. The language link repeats the experiment
   with a Turkish document path.
3. Compare the final browser address with the server-reported data request
   target. In the first data response find `ETag`; in the next request
   find `If-None-Match`. Explain the `200`, bodyless `304`, and
   intentional `404` separately.
4. Run `npm run test:http-journey` from a second terminal. Explain why
   the changed query carries a different validator and why a successful
   `HEAD` response has no content.
5. Record one request row, what it establishes, and what it does not
   establish. Stop the local server with Ctrl+C.

The fixed routes and single exact cache validator are a teaching fixture,
not a general caching server. The browser check can be repeated with
`node scripts/check-http-journey-browser.mjs` after starting an isolated
Chrome profile with a local debugging endpoint on port 9339.

## Türkçe

1. Depo kökünde `npm run serve:http-journey` komutunu çalıştırın.
   Sunucu 8081 numaralı yerel bağlantı noktasını kullanır. Bu etkinlik
   için ek paket gerekmez.
2. Network panelinde **Preserve log** seçeneğini açıp eski satırları
   temizleyin. `http://127.0.0.1:8081/tr/start` adresine gidin.
   Yönlendirme satırını ve onun ardından gelen belge isteğini bulun.
3. Son tarayıcı adresini sunucunun bildirdiği veri isteği hedefiyle
   karşılaştırın. İlk veri yanıtında `ETag`, sonraki istekte
   `If-None-Match` başlığını bulun. `200`, gövdesiz `304` ve
   kasıtlı `404` sonuçlarını ayrı ayrı açıklayın.
4. İkinci terminalde `npm run test:http-journey` çalıştırın.
   Değişen sorgunun neden farklı bir etiket döndürdüğünü ve başarılı
   bir `HEAD` yanıtının neden gövde göndermediğini açıklayın.
5. Bir istek satırını, hangi sonucu kanıtladığını ve hangi sonucu
   kanıtlamadığını kaydedin. Yerel sunucuyu Ctrl+C ile durdurun.
