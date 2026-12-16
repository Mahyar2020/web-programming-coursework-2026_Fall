# Week 5 · Keyboard focus after rendering

From the repository root, run `node scripts/serve-static.mjs labs/week-05-focus 8187`.
Keep that terminal running. Open [English](http://localhost:8187/) or
[Türkçe](http://localhost:8187/tr.html).

1. Use Tab to reach **Save Robotics Night**, then press Enter. The button remains focused, even though the render created a new DOM node. The evidence panel shows its event identifier, `robotics`, both times.
2. Use Shift+Tab to reach **Restore focus** and turn it off with Space. Tab back to the same Save button and press Enter. In Chrome the evidence panel reports `<body>` after replacement.
3. Reenable **Restore focus** and select **Show unsaved only**. With an unsaved event's Save button focused, press Enter. The card disappears and focus moves to the filter. Clear it to see the saved event.

## Türkçe

Depo kökünde `node scripts/serve-static.mjs labs/week-05-focus 8187` komutunu
çalıştırın. Terminal açık kalsın. Tarayıcıda
[Türkçe atölyeyi](http://localhost:8187/tr.html) açın.

1. Tab ile **Robotik Gecesi · Kaydet** düğmesine gelin ve Enter'a basın. Yeni bir DOM düğümü oluşturulsa da aynı etkinliğin düğmesi odakta kalır. Gözlem alanında her iki durumda da `robotics` kimliği görülür.
2. Shift+Tab ile **Odağı geri yükle** kutusuna dönün ve Boşluk tuşuyla işareti kaldırın. Tab ile kaydetme düğmesine dönün ve Enter'a basın. Chrome, yenilemenin ardından `<body>` öğesini gösterir.
3. **Odağı geri yükle** kutusunu yeniden işaretleyip **Yalnızca kaydedilmemişleri göster** filtresini açın. Kaydedilmemiş bir etkinliğin düğmesi odaktayken Enter'a basın. Kart listeden çıkar ve odak filtreye döner. Kaydedilen etkinliği görmek için filtreyi kaldırın.

The application uses an in-memory set. Reloading the page clears the saved events.
