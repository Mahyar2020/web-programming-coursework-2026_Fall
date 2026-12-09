# Week 3 layout workshop / 3. Hafta yerleşim atölyesi

This companion to the Week 3 starter and solution isolates two decisions:
where the page places a card and how the card lays out its own contents.
The second experiment distinguishes an oversized grid track from text that
overflows a correctly sized track. Both languages run without client-side JavaScript.

Bu ek atölyede sayfanın kartı nereye yerleştirdiğini ve kartın kendi içini
nasıl düzenlediğini ayrı ayrı inceleyeceksiniz. İkinci deney, genişleyen
sütun ile sütuna sığmayan metni ayırt etmenize yardımcı olur. İki sayfa da
istemci tarafı JavaScript kullanmaz.

## Run locally / Yerel olarak çalıştırma

In Visual Studio Code, open the course folder containing `package.json`.
Choose **Terminal > New Terminal**, and run the following from that folder.
Visual Studio Code'da `package.json` dosyasının bulunduğu ders klasörünü
açın. **Terminal > New Terminal** ile açtığınız terminalde komutu çalıştırın.

```text
npm run serve:layout-context
```

Leave it running and open the relevant address **in a browser**. Sunucu
terminalini açık bırakın ve ilgili adresi **tarayıcıda** açın.

- English: http://localhost:8083/
- Türkçe: http://localhost:8083/tr.html

The source is in `index.html` / `tr.html`, `styles.css` and `workshop.svg`.
You can open the same folder in the editor while the server runs. If you
see `EADDRINUSE`, check whether the lab is already running. An alternative
is `node scripts/serve-static.mjs labs/week-03-layout 8183`, then use 8183
at either browser address.

Kaynak dosyalar `index.html`, `tr.html`, `styles.css` ve `workshop.svg`.
Sunucu çalışırken bunları düzenleyicide açabilirsiniz. `EADDRINUSE`
görürseniz önce atölyenin zaten açık olup olmadığını kontrol edin.
Alternatif olarak `node scripts/serve-static.mjs labs/week-03-layout 8183`
komutunu çalıştırıp adreslerde 8083 yerine 8183 kullanın.

## Observations / Gözlemler

Use the browser's responsive viewport controls at 100% zoom. Keep the
default repair selected at first. Tarayıcının duyarlı tasarım görünümünde
yüzde 100 yakınlaştırmayla başlayın. İlk ölçümlerde onarım seçili kalsın.

| Viewport / Görüntü alanı (CSS px) | Frame content widths / Çerçeve iç genişlikleri | Shell columns / Sayfa sütunları | Card columns / Kart sütunları |
| ---: | --- | ---: | --- |
| 1140 | 258.8 and/ve 693.2 | 2 | 1 and/ve 2 |
| 700 | 613.8 each / ikisi de | 1 | 2 each / ikisi de |
| 320 | 243.8 each / ikisi de | 1 | 1 each / ikisi de |

These are the reference Chrome measurements at the default 16 CSS-pixel
root font size. With **Automatic minimum**, the first track exceeded
the grid's width (536 px vs 488 px). With **Zero track minimum** the
track fit, but the token overflowed. With **Zero minimum + wrapping**,
the token wrapped and the whole status remained visible. Use the native
radio group with Tab and arrow keys to verify the selection, not just
the appearance. The 320-pixel case is not a complete accessibility audit.

Bunlar kök yazı boyutu 16 CSS pikseliyken Chrome'da yapılan ölçümlerdir.
**Otomatik alt sınır** seçiliyken ilk sütun 488 piksellik ızgaradan
genişti (536 piksel). **Sütunun alt sınırı sıfır** seçilince sütun sığdı,
ancak kayıt kodu taştı. **Sıfır alt sınır + satır bölme** seçilince kayıt
kodu alt satıra geçti ve durum etiketi görünür kaldı. Tab ve ok tuşlarıyla
seçimi de sınayın. 320 pikseldeki ölçüm, tam erişilebilirlik denetimi değildir.

## Verification / Doğrulama

```text
npm run test:layout-context
```

Expect **Layout context passed**. This tests delivery, matching card
markup, controls and the shared stylesheet, not the rendered output.
Bu çıktı dosyaların, iki özdeş kartın, seçeneklerin ve stil dosyasının
denetlendiğini gösterir. Tarayıcıdaki yerleşim ayrıca ölçülür.

For optional instructor QA, start a disposable Chrome profile with
`--remote-debugging-address=127.0.0.1 --remote-debugging-port=9341`
and its own `--user-data-dir`. Run
`node scripts/check-layout-context-browser.mjs` from the repository root.
It opens its own ephemeral local server and checks both languages. Close
that Chrome instance when done. This is separate from the student lab.
