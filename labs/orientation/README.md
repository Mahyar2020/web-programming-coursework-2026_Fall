# Orientation lab / Çalışma ortamı laboratuvarı

## English

This is the first local-delivery check. It does not need installed npm
dependencies. For the full course, use the Node.js 26 release family
recorded in `package.json` and the tested version in `.nvmrc`.

1. Open the repository root, the folder containing `package.json`.
   In the **SERVER** terminal, run `npm run serve:orientation`.
   Expect `Serving …/labs/orientation`, `Open http://localhost:8079/`,
   and `Press Ctrl+C to stop.` Leave that terminal open.
2. Visit `http://127.0.0.1:8079/` in the browser. Find **Campus Hub /
   Checkpoint A** and compare the three labeled boxes with the folder,
   server command, and browser address you used.
3. In a separate **COMMAND** terminal at the same repository root, run
   `node scripts/check-workstation.mjs --http`. Expect `200` for
   both pages and the deliberate `404` for `/missing-orientation.html`.
4. In `labs/orientation/index.html`, change the displayed marker from
   A to B. Save, reload with Network open, and find the new marker
   in the document response and in the page. Undo only your editing
   exercise and save again.
5. Stop the server with Ctrl+C in the server terminal. Reload and
   explain why you no longer receive an HTTP status from that server.

A saved file, a local response, a passing full test suite, a local
commit, and a pushed commit are separate evidence. Record only the
items the instructor requests, without passwords, recovery codes,
tokens, or personal paths in public screenshots.

## Türkçe

Bu ilk yerel sunum deneyidir. Önceden npm bağımlılıklarını kurmanız
gerekmez. Dersin tamamında `package.json` ile belirtilen Node.js 26
hattını ve `.nvmrc` içinde kaydedilen sınanmış sürümü kullanın.

1. İçinde `package.json` bulunan depo kökünü açın. **SUNUCU**
   terminalinde `npm run serve:orientation` komutunu çalıştırın.
   `Serving …/labs/orientation`, `Open http://localhost:8079/` ve
   `Press Ctrl+C to stop.` satırlarını görün. Terminali açık bırakın.
2. Tarayıcıda `http://127.0.0.1:8079/tr.html` adresini açın.
   **Campus Hub / Kontrol noktası A** satırını bulun. Üç kutudaki
   kaynak dosyayı, sunucu komutunu ve tarayıcı adresini karşılaştırın.
3. Aynı depo kökünde ayrı bir **KOMUT** terminali açın.
   `node scripts/check-workstation.mjs --http` çalıştırın. İki
   sayfa için `200`, kasıtlı olarak bulunmayan
   `/missing-orientation.html` için `404` beklenir.
4. `labs/orientation/tr.html` dosyasında görünen işareti A'dan B'ye
   dönüştürün. Kaydedin, tarayıcıda Network paneli açıkken yenileyin.
   Yeni işareti hem belge yanıtında hem sayfada bulun. Yalnız bu deneme
   değişikliğini geri alıp kaydedin.
5. Sunucu terminalinde Ctrl+C tuşlarına basın ve tarayıcıda yenileyin.
   Artık o sunucudan neden bir HTTP durum kodu gelmediğini açıklayın.

Dosyanın kaydedilmesi, yerel sunucudan yanıt alınması, tam testlerin
geçmesi, yerel commit ve uzak depoya push ayrı kanıtlardır. Eğitmenin
istediği kanıtları kaydedin. Paylaşılan ekran görüntülerinde parola,
kurtarma kodu, erişim belirteci veya kişisel dosya yolu bırakmayın.
