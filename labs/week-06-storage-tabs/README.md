# Week 6 · One list, two browser tabs

From the directory containing `package.json`, run
`node scripts/serve-static.mjs labs/week-06-storage-tabs 8189`. Keep the
terminal open. Use the same browser profile for the two tabs.

1. Open [Tab A](http://localhost:8189/?tab=A) and [Tab B](http://localhost:8189/?tab=B). In A, remove workshop data. Wait until B shows an empty list, then capture it in B.
2. In A, save Robotics. Expect B to show `["robotics"]` in its current view and `[]` in the snapshot.
3. In B, save Web from the snapshot. In A, the event shows `oldValue` as `["robotics"]` and `newValue` as `["web"]`. Robotics was overwritten.
4. Remove the workshop data in A and repeat the capture and Robotics steps. In B, save Web from the latest read. Expect both tabs to show `["robotics","web"]`.

## Türkçe

`package.json` dosyasının bulunduğu dizinde
`node scripts/serve-static.mjs labs/week-06-storage-tabs 8189` komutunu
çalıştırın. Terminal açık kalsın ve iki sekmeyi aynı tarayıcı profilinde açın.

1. [A sekmesini](http://localhost:8189/tr.html?tab=A) ve [B sekmesini](http://localhost:8189/tr.html?tab=B) açın. A’da atölye verisini silin. B’de boş liste göründüğünde kopyasını alın.
2. A’da Robotics etkinliğini kaydedin. B’nin güncel görünümünde `["robotics"]`, ayrı tutulan kopyasında ise `[]` görünür.
3. B’de Web etkinliğini kopyadan kaydedin. A’daki olayda `oldValue` değeri `["robotics"]`, `newValue` değeri `["web"]` olur. Robotics kaydı kaybolur.
4. A’da atölye verisini silin. Kopyalama ve Robotics kaydetme adımlarını yineleyin. B’de Web etkinliğini güncel listeden kaydedin. İki sekmede de `["robotics","web"]` görünür.
