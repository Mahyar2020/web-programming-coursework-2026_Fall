"""Verify the source-driven Turkish Chapters 4–8 publication assembly."""

from __future__ import annotations

from itertools import chain
from pathlib import Path

from pypdf import PdfReader

from pdf_distribution import verify_distribution_copy


ROOT = Path(__file__).resolve().parent.parent
PDF = ROOT / "output" / "pdf" / "web-programming-from-platform-to-production-foundations-edition-revised-v21-tr.pdf"
LEGACY_BASE_PAGES = 165


def flatten_outline(items):
    for item in items:
        if isinstance(item, list):
            yield from flatten_outline(item)
        else:
            yield item


def verify() -> None:
    if not PDF.exists():
        raise FileNotFoundError(PDF)
    verify_distribution_copy(PDF)
    reader = PdfReader(str(PDF))
    if len(reader.pages) <= LEGACY_BASE_PAGES + 45:
        raise AssertionError(f"Turkish PDF is unexpectedly short: {len(reader.pages)} pages")

    page_width = float(reader.pages[0].mediabox.width)
    page_height = float(reader.pages[0].mediabox.height)
    if not (594 < page_width < 596 and 841 < page_height < 843):
        raise AssertionError(f"Expected A4 pages, got {page_width} x {page_height}")

    evidence_pages = chain(reader.pages[13:16], reader.pages[LEGACY_BASE_PAGES:])
    chapter_text = " ".join(" ".join(page.extract_text() or "" for page in evidence_pages).split())
    required = [
        "Oturum 4 - İlk ilkelerden JavaScript",
        "Şekil 4.19",
        "Şekil 4.20",
        "Şekil 4.21",
        "Şekil 4.22",
        "Şekil 4.23",
        "Şekil 4.24",
        "Şekil 4.25",
        "Şekil 4.26",
        "Şekil 4.27",
        "Şekil 4.28",
        "Şekil 4.29",
        "Şekil 4.30",
        "Şekil 4.31",
        "Şekil 4.32",
        "Şekil 4.33",
        "Şekil 4.34",
        "Şekil 4.35",
        "Şekil 4.36",
        "Şekil 4.37",
        "Şekil 4.38",
        "Şekil 4.39",
        "Şekil 4.40",
        "Şekil 4.41",
        "Şekil 4.42",
        "Şekil 4.43",
        "Şekil 4.44",
        "Şekil 4.45",
        "Şekil 4.46",
        "Şekil 4.47",
        "Şekil 4.48",
        "Şekil 4.49",
        "Şekil 4.50",
        "Şekil 4.51",
        "Şekil 4.52",
        "Şekil 4.53",
        "Şekil 4.54",
        "Şekil 4.55",
        "Şekil 4.56",
        "Şekil 4.57",
        "Şekil 4.58",
        "Şekil 4.59",
        "Şekil 4.60",
        "Şekil 4.61",
        "Şekil 4.62",
        "Şekil 4.63",
        "Yanıt 43",
        "Yanıt 47",
        "Yanıt 50",
        "Yanıt 53",
        "Yanıt 56",
        "Yanıt 58",
        "Yanıt 61",
        "Yanıt 64",
        "Yanıt 67",
        "Yanıt 70",
        "Yanıt 73",
        "Yanıt 76",
        "Yanıt 79",
        "Yanıt 82",
        "Yanıt 85",
        "Yanıt 88",
        "Yanıt 91",
        "Yanıt 94",
        "Yanıt 97",
        "Yanıt 100",
        "Yanıt 103",
        "Yanıt 106",
        "npm run test:state-workshop",
        "i=2 total=7",
        "Tablo 4.15",
        "Oturum 5 - Belge Nesne Modeli, Olaylar ve Formlar",
        "MutationObserver",
        "Shadow DOM",
        "multipart/form-data",
        "Yanıt 50",
        "Şekil 5.11",
        "Şekil 5.12",
        "Şekil 5.13",
        "Şekil 5.15. Odak çizgisi",
        "Şekil 5.16. Kaydedilen kart",
        "Şekil 5.17. reset olayı",
        "Şekil 5.18. Alanlar varsayılanlarına döner",
        "Şekil 5.19. Liste, çağrı tamamlandıktan",
        "npm run test:submit-trace",
        "Tablo 5.6",
        "Oturum 6 - Eşzamansız JavaScript ve Web API'leri",
        "Promise.allSettled",
        "AbortController",
        "Kaynak Paylaşımı (Cross-Origin Resource Sharing - CORS)",
        "Yanıt 40",
        "Şekil 6.12",
        "Şekil 6.13",
        "Şekil 6.14. B sekmesinin boş kopyası",
        "Şekil 6.15. B sekmesi eski kopyadan yazınca",
        "Şekil 6.16. B sekmesi A'nın yazmasından",
        "Şekil 6.17. Yeniden deneme için uygun",
        "Şekil 6.18. İlk GET",
        "Şekil 6.19. İptal",
        "Şekil 6.20. B başlarken",
        "Şekil 6.21. Sahiplik denetlenmediğinde",
        "Şekil 6.22. A'nın sonucu",
        "Şekil 6.23. Tam korumada",
        "Şekil 6.24. Çözücü",
        "Şekil 6.25. Web Studio görünürken",
        "Şekil 6.26. Üç kayıt",
        "Şekil 6.27. Son nesnenin",
        "Şekil 6.28. B sonuçlanınca",
        "Şekil 6.29. İki etkin yeri",
        "Şekil 6.30. B hata verince",
        "Şekil 6.31. İşler",
        "Şekil 6.32. Önizleme",
        "Şekil 6.33. Üç etkinliklik",
        "Şekil 6.34. Bütün etkinlikler",
        "Şekil 6.35. İkinci sayfa",
        "Şekil 6.36. Aynı etkinlik adresinde",
        "Şekil 6.37. İkinci okuma",
        "Şekil 6.38. Sunucu koşullu",
        "Şekil 6.39. Üçüncü GET",
        "Şekil 6.40. Zamanlayıcı",
        "Şekil 6.41. Etkinlik",
        "Şekil 6.42. Ağ ve dilimli",
        "Şekil 6.43. Kaynaklardan biri",
        "Şekil 6.44. Etkinlik geldi",
        "Şekil 6.45. Etkinlik geldikten",
        "Şekil 6.46. Duyuru önce geldi",
        "Şekil 6.47. Yönlendirme zinciri",
        "Şekil 6.48. Etkinlik yolu",
        "Şekil 6.49. İlk yol",
        "Şekil 6.50. JSON çözümleme",
        "Şekil 6.51. Sıfır kayıt",
        "npm run test:response-workshop",
        "Tablo 6.8",
        "Oturum 7 - Modüller, Geliştirme Araçları ve TypeScript",
        "package-lock.json",
        "discriminated union",
        "Yanıt 50",
        "Şekil 7.10",
        "Şekil 7.11",
        "Şekil 7.13",
        "Şekil 7.14",
        "Şekil 7.15. Modül grafiğini",
        "Şekil 7.16. İkinci içe aktarma",
        "Şekil 7.17. Eksik bağımlılık",
        "Şekil 7.18. Tarayıcı düz metin",
        "Şekil 7.19. Tarayıcı remainingSeats",
        "Şekil 7.20. runtime-error modülü",
        "Şekil 7.21. TypeScript kaynak",
        "Şekil 7.22. Denetlenen uygulama",
        "Şekil 7.23. Tarayıcı sayı içeren",
        "Şekil 7.24. JSON çözümlenir",
        "Şekil 7.25. İki alan da sayıdır",
        "Şekil 7.26. İki sunucu",
        "Şekil 7.27. 8088'de belge",
        "Şekil 7.28. 8089'da modül",
        "Şekil 7.29. Taban yolunu",
        "Oturum 8 - HTTP dinleyicisinden Express API'sine",
        "Şekil 8.1. Etkinlik",
        "Şekil 8.2. Tarayıcı",
        "Şekil 8.3. Sunucu",
        "Şekil 8.4. Gönderilen",
        "Tablo 8.1 - Campus Hub",
        "Gerekçeli laboratuvar yanıtı - derslik süzgeci",
        "Ek C - Campus Hub temeller laboratuvarı",
        "Şekil C.3",
        "Ek D - Oturum 0 için güncel çalışma ortamı rehberi",
        "Şekil 0.10",
        "npm run serve:orientation",
        "Ek E - Oturum 1 için HTTP isteğinin yolculuğu",
        "Şekil 1.19",
        "npm run serve:http-journey",
        "Ek F - Oturum 2 için erişilebilir form ve sunucu alındısı",
        "Şekil 2.9",
        "Şekil 2.10",
        "npm run serve:form-receipt",
        "Ek G - Oturum 3 için duyarlı yerleşim atölyesi",
        "Şekil 3.14",
        "Şekil 3.15",
        "npm run serve:layout-context",
        "Ek H - Oturum 4 için JavaScript yer isteği atölyesi",
        "Şekil 4.18",
        "npm run test:seat-check",
        "Tablo 7.8",
    ]
    missing = [value for value in required if value not in chapter_text]
    if missing:
        raise AssertionError(f"Turkish source-driven chapter evidence missing: {missing}")

    outline = list(flatten_outline(reader.outline))
    contents = [
        ann.get_object()
        for page in reader.pages[13:16]
        for ann in page.get("/Annots", [])
    ]
    targets = {ann["/Dest"][0].idnum for ann in contents if ann.get("/Dest")}
    for title in (
        "Durum atölyesi -", "Etkinlik planı atölyesi -", "İçe aktarma atölyesi -",
        "Derslik kodu atölyesi -", "Modül atölyesi -", "Program ağacı atölyesi -",
        "Bilet ücreti atölyesi -", "Kayıt defteri atölyesi -", "Etkinlik sıralama atölyesi -",
        "Eğitim listesi atölyesi -", "Önizleme hatası atölyesi -",
        "Son kayıt sınırı atölyesi -", "Geri çağırım bağlaması atölyesi -",
        "Boş yer önbelleği atölyesi -",
        "Salon gruplama atölyesi -",
        "Salon eşleme atölyesi -",
        "Saat değişimi atölyesi -",
        "Etkinlik düzenleme atölyesi -",
        "Başlık uzunluğu atölyesi -",
        "Metin değiştirme atölyesi -",
        "Modül sırası atölyesi -",
        "5. Yönlendirmeli laboratuvar - kanıt zincirini kurun",
    ):
        workshop = next((item for item in outline if item.title.startswith(title)), None)
        if workshop is None or reader.pages[reader.get_destination_page_number(workshop)].indirect_reference.idnum not in targets:
            raise AssertionError(f"Turkish contents do not link to {title.rstrip(' -')}")
    opening_links = [ann.get_object() for ann in reader.pages[12].get("/Annots", [])]
    if not any(ann.get("/Dest") and ann["/Dest"][0] == reader.pages[13].indirect_reference
               for ann in opening_links):
        raise AssertionError("Earlier Turkish contents do not link to the refreshed contents")
    for number in range(4, 9):
        matches = [item for item in outline if item.title.startswith(f"Oturum {number} -")]
        if len(matches) != 1:
            raise AssertionError(f"Expected one Turkish Chapter {number} bookmark, found {len(matches)}")
        page_number = reader.get_destination_page_number(matches[0])
        if reader.pages[page_number].indirect_reference.idnum not in targets:
            raise AssertionError(f"Contents do not link to Turkish Chapter {number}")

    annotations = sum(len(page.get("/Annots", [])) for page in reader.pages)
    if annotations < 1:
        raise AssertionError("Expected hyperlinks in the Turkish PDF")

    print(
        f"Turkish PDF verification passed: {len(reader.pages)} A4 pages; "
        f"hyperlink annotations {annotations}; file size {PDF.stat().st_size:,} bytes"
    )


if __name__ == "__main__":
    verify()
