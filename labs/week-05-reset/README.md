# Week 5 · Form reset and rendered results

From the directory containing `package.json`, run
`node scripts/serve-static.mjs labs/week-05-reset 8188`. Leave the server
terminal open. Visit [English](http://localhost:8188/) or
[Türkçe](http://localhost:8188/tr.html).

1. Replace **Campus** with **Web** and clear **Open seats only**. The visible event is **Web Workshop**.
2. Choose **Reset · read too early**. The fields return to **Campus** and a checked box. The event list still shows **Web Workshop**. The four readings explain the mismatch.
3. Repeat the edit, then choose **Reset and update results**. The restored fields and **Campus Robotics** now agree.
4. Repeat the edit, check **Cancel the next reset**, and choose **Reset and update results**. The fields and list keep the edits. The cancellation checkbox clears so the next trial can proceed.

## Türkçe

`package.json` dosyasının bulunduğu dizinde
`node scripts/serve-static.mjs labs/week-05-reset 8188` komutunu çalıştırın.
Terminal açık kalsın. Tarayıcıda [Türkçe atölyeyi](http://localhost:8188/tr.html) açın.

1. **Campus** yerine **Web** yazın ve **Yalnızca boş yer olanlar** kutusunun işaretini kaldırın. Listede **Web Workshop** kalır.
2. **Sıfırla · erken oku** düğmesine basın. Alanda yeniden **Campus** görünür ve onay kutusu işaretlenir. Liste hâlâ **Web Workshop** gösterir. Dört gözlem alanı bu farkın nedenini ortaya koyar.
3. Alanları yeniden değiştirip **Sıfırla ve sonuçları güncelle** düğmesine basın. Bu kez liste, sıfırlanan alanlarla uyumlu olarak **Campus Robotics** gösterir.
4. Alanları yeniden değiştirin, **Bir sonraki sıfırlamayı iptal et** kutusunu işaretleyin ve **Sıfırla ve sonuçları güncelle** düğmesine basın. Alanlar ve liste değişiklikleri korur. Bir sonraki denemeye izin vermek için iptal kutusunun işareti kaldırılır.
