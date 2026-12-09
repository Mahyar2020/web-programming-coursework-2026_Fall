# Native form receipt / Yerel HTML formunun alındısı

## English

1. From the repository root, run `npm run serve:form-receipt`.
   Open `http://127.0.0.1:8082/en` and enable **Preserve log**
   in Network. This lab needs no extra npm dependencies.
2. Use the keyboard to activate **Preview (GET)**. Compare the raw
   query with the five decoded receipt rows. Explain both
   `interest` entries, the read-only `event`, and the absent
   fields. The checked topics are synthetic examples.
3. Enter `0` and preview again. Verify that the browser does not send
   a new document request. Enter `6` and activate **Check request
   (POST)**. Inspect the body, the selected submitter and the
   actual `422` state returned with the correction.
4. Follow the error link with Enter. Enter `4` and submit with
   **Check request (POST)** again. Verify the `200`, retained
   choices, and removal of the invalid state.
5. Run `npm run test:form-receipt` from another terminal. Stop
   the server with Ctrl+C. Report only synthetic lab data.

The form renders on the server and does not include browser scripts.
There is no real booking, persistence, or account data. To repeat
the optional automated Chrome check, start an isolated debug
profile on loopback port 9340, then run
`node scripts/check-form-receipt-browser.mjs`.

## Türkçe

1. Depo kökünde `npm run serve:form-receipt` komutunu çalıştırın.
   `http://127.0.0.1:8082/tr` adresini açıp Network panelinde
   **Preserve log** seçeneğini etkinleştirin. Ek paket gerekmez.
2. Klavyeyle **Önizle (GET)** düğmesini etkinleştirin. Sorgudaki
   ham dizgeyi alındı tablosundaki beş kayıtla karşılaştırın.
   Yinelenen `interest` kayıtlarını, salt okunur `event` alanını
   ve tabloda bulunmayan denetimleri açıklayın.
3. `0` girip tekrar önizleyin. Yeni belge isteği oluşmadığını
   görün. `6` girip **İsteği denetle (POST)** düğmesine basın.
   İstek gövdesini, gönderimi başlatan düğmeyi ve düzeltmeyle
   birlikte dönen `422` yanıtını inceleyin.
4. Hata bağlantısını Enter ile izleyin. `4` girip aynı POST
   düğmesini kullanın. `200` yanıtını, korunmuş seçimleri
   ve geçersiz durumun kaldırıldığını doğrulayın.
5. İkinci terminalde `npm run test:form-receipt` komutunu
   çalıştırın. Sunucuyu Ctrl+C ile durdurun. Yalnızca örnek
   laboratuvar verisini paylaşın.

Form sunucuda oluşturulur ve tarayıcı betiği içermez. Gerçek
rezervasyon, kalıcı kayıt veya hesap bilgisi yoktur.
