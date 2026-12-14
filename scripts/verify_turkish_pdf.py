"""Verify the source-driven Turkish Chapters 5-7 publication assembly."""

from __future__ import annotations

from pathlib import Path

from pypdf import PdfReader


ROOT = Path(__file__).resolve().parent.parent
PDF = ROOT / "output" / "pdf" / "web-programming-from-platform-to-production-foundations-edition-revised-v21-tr.pdf"
LEGACY_BASE_PAGES = 214


def flatten_outline(items):
    for item in items:
        if isinstance(item, list):
            yield from flatten_outline(item)
        else:
            yield item


def verify() -> None:
    if not PDF.exists():
        raise FileNotFoundError(PDF)
    reader = PdfReader(str(PDF))
    if len(reader.pages) <= LEGACY_BASE_PAGES + 45:
        raise AssertionError(f"Turkish PDF is unexpectedly short: {len(reader.pages)} pages")

    page_width = float(reader.pages[0].mediabox.width)
    page_height = float(reader.pages[0].mediabox.height)
    if not (594 < page_width < 596 and 841 < page_height < 843):
        raise AssertionError(f"Expected A4 pages, got {page_width} x {page_height}")

    chapter_text = "\n".join((page.extract_text() or "") for page in reader.pages[LEGACY_BASE_PAGES:])
    required = [
        "Oturum 5 - Belge Nesne Modeli, Olaylar ve Formlar",
        "MutationObserver",
        "Shadow DOM",
        "multipart/form-data",
        "Yanıt 50",
        "Şekil 5.11",
        "Şekil 5.12",
        "Şekil 5.13",
        "npm run test:submit-trace",
        "Tablo 5.6",
        "Oturum 6 - Eşzamansız JavaScript ve Web API'leri",
        "Promise.allSettled",
        "AbortController",
        "Kaynak Paylaşımı (Cross-Origin Resource Sharing - CORS)",
        "Yanıt 40",
        "Şekil 6.12",
        "Şekil 6.13",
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

    outline_titles = [getattr(item, "title", str(item)) for item in flatten_outline(reader.outline)]
    chapter_outlines = [title for title in outline_titles if "Oturum 5" in title]
    if len(chapter_outlines) != 1:
        raise AssertionError(f"Expected one Turkish Chapter 5 bookmark, found {len(chapter_outlines)}")
    chapter6_outlines = [title for title in outline_titles if "Oturum 6" in title]
    if len(chapter6_outlines) != 1:
        raise AssertionError(f"Expected one Turkish Chapter 6 bookmark, found {len(chapter6_outlines)}")
    chapter7_outlines = [title for title in outline_titles if "Oturum 7" in title]
    if len(chapter7_outlines) != 1:
        raise AssertionError(f"Expected one Turkish Chapter 7 bookmark, found {len(chapter7_outlines)}")

    annotations = sum(len(page.get("/Annots", [])) for page in reader.pages)
    if annotations < 1:
        raise AssertionError("Expected hyperlinks in the Turkish PDF")

    print(
        f"Turkish PDF verification passed: {len(reader.pages)} A4 pages; "
        f"hyperlink annotations {annotations}; file size {PDF.stat().st_size:,} bytes"
    )


if __name__ == "__main__":
    verify()
