"""Assemble the Turkish book from the legacy opening and editable Chapters 4–8.

Pages 1–165 carry the opening and Chapters 0–3. Refresh their contents pages
for Chapter 4 onward when assembling the source-driven continuation.
"""

from __future__ import annotations

from io import BytesIO
from pathlib import Path
import re

from pypdf import PdfReader, PdfWriter
from pypdf.annotations import Link
from pypdf.generic import ArrayObject, NameObject
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfgen import canvas
from reportlab.platypus import Frame, PageBreak, PageTemplate

import build_pdf as book
from pdf_distribution import refresh_distribution_copy


ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "output" / "pdf" / "web-programming-from-platform-to-production-foundations-edition-revised-v21-tr.pdf"
TRANSLATIONS = ROOT / "translations" / "tr"
CHAPTERS = [TRANSLATIONS / name for name in (
    "chapter-04-javascript-from-first-principles.md",
    "chapter-05-dom-events-and-forms.md",
    "chapter-06-asynchronous-javascript-and-web-apis.md",
    "chapter-07-modules-tooling-and-typescript.md",
    "chapter-08-http-listener-and-express-api.md",
)]
APPENDICES = [TRANSLATIONS / name for name in (
    "foundations-clinic.md",
    "orientation-workstation.md",
    "http-request-journey.md",
    "accessible-form-receipt.md",
    "responsive-layout-workshop.md",
    "seat-request-workshop.md",
)]
TEMP_DIR = ROOT / "tmp" / "pdfs"
CHAPTER_PDF = TEMP_DIR / "chapters-04-08-tr-source-build.pdf"
ASSEMBLED = TEMP_DIR / "web-programming-v21-tr-assembled.pdf"
LEGACY_BASE_PAGES = 165
CONTENTS_START = 13


def draw_turkish_numbered_page(canvas, page_number) -> None:
    canvas.saveState()
    canvas.setStrokeColor(book.RULE)
    canvas.setLineWidth(0.5)
    canvas.line(book.LEFT_MARGIN, A4[1] - 15 * mm, A4[0] - book.RIGHT_MARGIN, A4[1] - 15 * mm)
    canvas.line(book.LEFT_MARGIN, 14 * mm, A4[0] - book.RIGHT_MARGIN, 14 * mm)
    canvas.setFillColor(book.MUTED)
    canvas.setFont("BookSans", 6.8)
    canvas.drawString(book.LEFT_MARGIN, A4[1] - 11.5 * mm, "WEB PROGRAMLAMA - PLATFORMDAN ÜRETİME")
    canvas.drawRightString(A4[0] - book.RIGHT_MARGIN, A4[1] - 11.5 * mm, "TEMELLER BASKISI")
    canvas.drawString(book.LEFT_MARGIN, 9.5 * mm, "Bilgisayar Mühendisliği Programı")
    canvas.drawRightString(A4[0] - book.RIGHT_MARGIN, 9.5 * mm, str(page_number))
    canvas.restoreState()

def draw_turkish_body_page(canvas, doc) -> None:
    draw_turkish_numbered_page(canvas, LEGACY_BASE_PAGES + doc.page)


def add_contents_link(writer, source, target, rect):
    annotation = writer.add_annotation(page_number=source, annotation=Link(
        rect=rect, target_page_index=target,
    ))
    annotation["/Dest"][0] = writer.pages[target].indirect_reference


def outline_destinations(reader):
    """Yield title and zero-based destination in reading order."""
    stack = list(reversed(reader.outline))
    while stack:
        item = stack.pop()
        if isinstance(item, list):
            stack.extend(reversed(item))
        else:
            yield item.title, reader.get_destination_page_number(item)


def refresh_contents(writer, generated, refresh_opening_link):
    destinations = list(outline_destinations(generated))
    session5 = next(i for i, (title, _) in enumerate(destinations) if title.startswith("Oturum 5 -"))
    chapter = destinations[:session5]
    chapter_headings = {
        "Oturumun yol haritası", "Ön koşullar", "Öğrenme çıktıları",
        "Alıştırmalar", "Gerekçeli yanıtlar", "Hata ayıklama kliniği", "Kısa sınav",
        "Oturum özeti", "Temel kaynaklar ve ileri okuma", "Öğretim elemanı rehberi",
    }
    chapter_main = [
        (title, dest) for title, dest in chapter
        if title in chapter_headings or re.match(r"^\d+\. ", title)
        or title.startswith((
            "Oturum 4 -", "Yönlendirmeli laboratuvar", "Yer isteği atölyesi",
            "Durum atölyesi", "Etkinlik planı atölyesi", "İçe aktarma atölyesi",
            "Derslik kodu atölyesi", "Modül atölyesi", "Program ağacı atölyesi",
            "Bilet ücreti atölyesi", "Kayıt defteri atölyesi", "Etkinlik sıralama atölyesi",
            "Eğitim listesi atölyesi", "Önizleme hatası atölyesi",
            "Son kayıt sınırı atölyesi", "Geri çağırım bağlaması atölyesi",
            "Boş yer önbelleği atölyesi",
            "Salon gruplama atölyesi",
            "Salon eşleme atölyesi",
            "Saat değişimi atölyesi",
            "Etkinlik düzenleme atölyesi",
            "Başlık uzunluğu atölyesi",
            "Metin değiştirme atölyesi",
            "Modül sırası atölyesi",
        ))
    ]
    chapter_details = [(title, dest) for title, dest in chapter if re.match(r"^\d+\.\d+ ", title)]
    later = [(title, dest) for title, dest in destinations[session5:]
             if re.match(r"^(?:Oturum [5-8]|Ek [A-H]) -|^11\.1 Klavye odağı atölyesi|^11\.2 Formu sıfırlama atölyesi|^8\.12 İki sekmeli depolama atölyesi|^8\.13 Yeniden deneme atölyesi|^8\.14 İstek sahipliği atölyesi|^9\.2\.1 Akış atölyesi|^9\.3\.1 Eşzamanlılık atölyesi|^9\.4\.1 Sayfalama atölyesi|^9\.5\.1 HTTP önbelleği atölyesi|^9\.6\.1 Performans atölyesi|^9\.7\.1 Kontrollü sonuçlanma atölyesi|^10\.1 Yanıt tanılama atölyesi|^9\.1 Yerel modüllerde hata tanılama atölyesi|^9\.2 JavaScript tür denetimi atölyesi|^9\.3 Dağıtım yolu atölyesi|^5\. Yönlendirmeli laboratuvar - kanıt zincirini kurun", title)]
    labels = ("Oturum 4 - İçindekiler", "Oturum 4 - Alt bölümler", "Oturumlar 5–8 ve ekler")
    for offset, (label, entries) in enumerate(zip(labels, (chapter_main, chapter_details, later))):
        index = CONTENTS_START + offset
        target_page = writer.pages[index]
        target_page.replace_contents(None)
        target_page.pop("/Annots", None)

        buffer = BytesIO()
        overlay = canvas.Canvas(buffer, pagesize=A4)
        draw_turkish_numbered_page(overlay, index + 1)
        right = A4[0] - book.RIGHT_MARGIN
        overlay.setFont("BookSans-Bold", 17)
        overlay.setFillColor(book.NAVY)
        overlay.drawString(book.LEFT_MARGIN, 762, label)
        font_size = 8.2
        spacing = min(21, 640 / len(entries))
        links = []
        for entry, (title, dest) in enumerate(entries):
            y = 730 - entry * spacing
            physical_page = LEGACY_BASE_PAGES + dest
            if pdfmetrics.stringWidth(title, "BookSans", font_size) > book.CONTENT_WIDTH - 35:
                raise ValueError(f"Contents entry does not fit: {title}")
            overlay.setFont("BookSans", font_size)
            overlay.setFillColor(book.BLUE)
            overlay.drawString(book.LEFT_MARGIN, y, title)
            overlay.drawRightString(right, y, str(physical_page + 1))
            links.append((physical_page, (book.LEFT_MARGIN, y - 3, right, y + 10)))
        overlay.save()
        buffer.seek(0)
        target_page.merge_page(PdfReader(buffer).pages[0])
        for target, rect in links:
            add_contents_link(writer, index, target, rect)

    index = CONTENTS_START - 1
    page = writer.pages[index]
    page[NameObject("/Annots")] = ArrayObject(
        ref for ref in page.get("/Annots", [])
        if float(ref.get_object()["/Rect"][3]) > 239.5
    )
    if refresh_opening_link:
        # The final original contents page for Chapters 0–3 also includes
        # obsolete Chapter 4 rows below y=239. Keep the earlier entries.
        buffer = BytesIO()
        overlay = canvas.Canvas(buffer, pagesize=A4)
        overlay.setFillColorRGB(1, 1, 1)
        overlay.rect(book.LEFT_MARGIN - 2, 49, book.CONTENT_WIDTH + 4, 190, stroke=0, fill=1)
        overlay.setFillColor(book.BLUE)
        overlay.setFont("BookSans-Bold", 10)
        overlay.drawString(book.LEFT_MARGIN, 220, "Oturum 4–8 ve eklerin güncel içindekileri")
        overlay.drawRightString(A4[0] - book.RIGHT_MARGIN, 220, str(CONTENTS_START + 1))
        overlay.save()
        buffer.seek(0)
        page.merge_page(PdfReader(buffer).pages[0])
    add_contents_link(writer, index, CONTENTS_START, (book.LEFT_MARGIN, 214, A4[0] - book.RIGHT_MARGIN, 234))


def build_chapter_pdf() -> Path:
    missing = [str(path) for path in CHAPTERS + APPENDICES if not path.exists()]
    if missing:
        raise FileNotFoundError(f"Turkish chapter source not found: {missing}")
    TEMP_DIR.mkdir(parents=True, exist_ok=True)
    book.register_fonts()
    styles = book.make_styles()
    frame = Frame(
        book.LEFT_MARGIN,
        book.BOTTOM_MARGIN,
        book.CONTENT_WIDTH,
        book.PAGE_HEIGHT - book.TOP_MARGIN - book.BOTTOM_MARGIN,
        id="turkish-body-frame",
        leftPadding=0,
        rightPadding=0,
        topPadding=0,
        bottomPadding=0,
    )
    doc = book.BookDocTemplate(
        CHAPTER_PDF,
        pagesize=A4,
        leftMargin=book.LEFT_MARGIN,
        rightMargin=book.RIGHT_MARGIN,
        topMargin=book.TOP_MARGIN,
        bottomMargin=book.BOTTOM_MARGIN,
        title="Web Programlama: Platformdan Üretime - Gözden Geçirilmiş Temeller Baskısı",
        author=book.AUTHOR,
        subject="Üniversite web programlama ders kitabı - Türkçe kaynak tabanlı bölümler",
        creator="Reproducible ReportLab Turkish chapter build pipeline",
    )
    doc.addPageTemplates([PageTemplate(id="body", frames=[frame], onPage=draw_turkish_body_page)])
    story = []
    for index, chapter in enumerate(CHAPTERS):
        if index:
            story.append(PageBreak())
        story.extend(book.markdown_to_flowables(chapter.read_text(encoding="utf-8"), styles, language="tr"))
    story.extend(book.appendix_solution(styles, language="tr"))
    for appendix in APPENDICES:
        story.append(PageBreak())
        story.extend(book.markdown_to_flowables(appendix.read_text(encoding="utf-8"), styles, language="tr"))
    doc.multiBuild(story)
    return CHAPTER_PDF


def assemble() -> Path:
    chapter_pdf = build_chapter_pdf()
    base = PdfReader(str(OUTPUT))
    if len(base.pages) < LEGACY_BASE_PAGES:
        raise ValueError(f"Turkish base has {len(base.pages)} pages; expected at least {LEGACY_BASE_PAGES}.")

    writer = PdfWriter()
    writer.append(base, pages=(0, LEGACY_BASE_PAGES), import_outline=True)
    generated = PdfReader(str(chapter_pdf))
    writer.append(generated, import_outline=True)
    refresh_contents(writer, generated, base.metadata.get("/TurkishContents") != "4-8")
    writer.add_metadata(
        {
            "/Title": "Web Programlama: Platformdan Üretime - Gözden Geçirilmiş Temeller Baskısı",
            "/Author": book.AUTHOR,
            "/Subject": "Üniversite web programlama ders kitabı - Türkçe baskı",
            "/Creator": "Reproducible ReportLab Turkish assembly pipeline",
            "/TurkishContents": "4-8",
        }
    )
    with ASSEMBLED.open("wb") as stream:
        writer.write(stream)
    ASSEMBLED.replace(OUTPUT)
    refresh_distribution_copy(OUTPUT)
    return OUTPUT


if __name__ == "__main__":
    result = assemble()
    print(f"Created {result}")
