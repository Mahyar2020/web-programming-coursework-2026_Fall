"""Verify the generated course-book PDF structurally and textually."""

from __future__ import annotations

from pathlib import Path
import re

import pdfplumber
from pypdf import PdfReader

from pdf_distribution import verify_distribution_copy


ROOT = Path(__file__).resolve().parent.parent
PDF = ROOT / "output" / "pdf" / "web-programming-from-platform-to-production-foundations-edition-revised-v21.pdf"


def main() -> None:
    if not PDF.exists():
        raise SystemExit(f"PDF does not exist: {PDF}")

    verify_distribution_copy(PDF)
    reader = PdfReader(PDF)
    failures: list[str] = []
    metadata = reader.metadata or {}
    title = metadata.get("/Title", "")
    author = metadata.get("/Author", "")
    if "Web Programming" not in title or "Revised Foundations Edition" not in title:
        failures.append("PDF title metadata is missing or incorrect")
    if author != "Dr. Mahyar Teymournezhad":
        failures.append("PDF author metadata is missing or incorrect")
    if len(reader.pages) < 30:
        failures.append(f"unexpectedly short PDF: {len(reader.pages)} pages")

    expected_width = 595.28
    expected_height = 841.89
    for number, page in enumerate(reader.pages, start=1):
        width = float(page.mediabox.width)
        height = float(page.mediabox.height)
        if abs(width - expected_width) > 1 or abs(height - expected_height) > 1:
            failures.append(f"page {number} is not A4: {width:.1f} x {height:.1f} points")

    with pdfplumber.open(PDF) as document:
        page_text = [(page.extract_text() or "").strip() for page in document.pages]
    combined = "\n".join(page_text)
    required_text = [
        "How the Web Works",
        "Prepare Your Web-Programming Workstation",
        "Table 0.6 - Student workstation readiness record",
        "web-programming-coursework-2026_Fall",
        "Include all branches checkbox unchecked",
        "enter Mahyar2020",
        "Preface",
        "About the author",
        "Internet Protocol version 6",
        "A mechanical way to compare two origins",
        "This is a fictional address, not a website to open.",
        "DNS_PROBE_FINISHED_NXDOMAIN",
        "hub.campus.example",
        "Cross-Origin Resource Sharing (CORS)",
        "Reading 2001:db8::40 as an IPv6 address",
        "Exercise 13 - Expand, compress, and interpret IPv6",
        "Table 1.4 - Common DNS resource record types",
        "Table 2.7 - Session 2 glossary",
        "Table 3.8 - Session 3 glossary",
        "JavaScript from First Principles",
        "Table 4.2 - JavaScript workstation tools and verification evidence",
        "Table 4.4 - Responsibilities of the Week 4 entry and source files",
        "Table 4.5 - First-run symptoms, meanings, and next checks",
        "Table 4.7 - Binding declarations and the differences that affect reasoning",
        "Table 4.8 - JavaScript loop forms and the questions they answer",
        "Table 4.9 - Common function call forms and their meaning",
        "Table 4.10 - Common array operations, results, and mutation behavior",
        "Table 4.15 - Session 4 glossary",
        "Figure 4.1. A first program moves through an observable",
        "Figure 4.3. The browser requests HTML",
        "Figure 4.4. Three JavaScript paths connect source files",
        "Figure 4.5. The ECMAScript language runs inside a host",
        "Figure 4.9. Array indexes begin at zero",
        "Figure 4.10. Filtering and mapping derive a result",
        "Figure 4.11. One tested browser page makes loop traces",
        "Figure 4.12. Primitive assignment copies a value",
        "Figure 4.14. Calls form a stack",
        "Figure 4.15. Property lookup follows prototype links",
        "Figure 4.16. Browser and test entries import the same domain module",
        "Figure 4.17. The tested JavaScript module transforms three event objects",
        "Model Campus Hub event availability",
        "npm run serve:week04",
        "node labs/week-04/hello.js",
        "Hello from Web Programming!",
        "Week 04 - events.js",
        "Week 04 - hello.js",
        "Answer 12",
        "Figure 0.2. The course workstation keeps editing",
        "Figure 0.3. npm searches for package.json",
        "Figure 0.4. JavaScript runs in browsers and Node.js",
        "Figure 0.5. A repository-first workflow",
        "Figure 0.6. The server and command terminals",
        "Figure 0.8. Network records requests",
        "Figure 0.9. A hypothetical ENOENT path",
        "Figure 0.10. The browser displays the orientation marker",
        "npm run serve:orientation",
        "produce an unexplained white page",
        "Figure 1.3. Client and server are roles within an exchange",
        "Figure 1.7. A page navigation coordinates naming",
        "Figure 1.14. Local development keeps the browser and development server",
        "Figure 2.1. Editing, saving, serving, requesting, and rendering",
        "Figure 2.4. An HTML element combines tags",
        "Figure 2.6. The browser output of the complete semantic form example",
        "Figure 2.8. Accessibility judgments combine automated",
        "labs/week-02/index.html",
        "npm run serve:week01",
        "npm run serve:week02",
        "npm run serve:week03",
        "This page is being edited in Visual Studio Code.",
        "Figure 3.1. A CSS rule connects a selector",
        "Figure 3.5. Logical inline and block axes",
        "Figure 3.6. Every rem length uses one root reference",
        "Figure 3.11. At a narrow viewport",
        "Figure 3.12. One component can adapt",
        "Figure 3.13. CSS debugging traces evidence",
        "The name rem is short for root em",
        "1rem must equal 16 pixels",
        "What DNS actually is",
        "The smallest useful HTML document",
        "Semantic HTML and Accessible Forms",
        "Cascading Style Sheets, Layout, and Responsive Design",
        "Guided laboratory",
        "Worked answers",
        "Retrieval quiz",
        "Answer 12",
        "Answer 14",
        "Answer 16",
        "Answer 10",
        "Dr. Mahyar Teymournezhad",
        "JavaScript is the course's primary programming language",
        "One language, two environments",
        "Appendix A - Tested laboratory reference solutions",
        "Appendix B - Quick commands",
        "Modules, Tooling, and TypeScript",
        "Table 7.6 - Tools, questions and evidence",
        "Figure 7.1. The browser entry imports boundary and domain modules",
        "Figure 7.10. The tested TypeScript Campus Hub displays validated events",
        "Figure 7.11. The tested concept-evidence page makes live bindings",
        "Figure 7.13. Static TypeScript checking and runtime data validation",
        "Figure 7.15. Read left to right",
        "Figure 7.16. The second import",
        "Figure 7.17. The missing dependency",
        "Figure 7.18. The browser rejects",
        "Figure 7.19. The browser reports",
        "Figure 7.20. The runtime-error module",
        "Figure 7.21. TypeScript checks",
        "Figure 7.22. The checked application",
        "Figure 7.23. The browser reads",
        "Figure 7.24. The JSON parses",
        "Figure 7.25. Both fields are numbers",
        "Figure 7.26. Both hosts",
        "Figure 7.27. The document loads",
        "Figure 7.28. On port 8089",
        "Figure 7.29. The build-base handler",
        "Appendix C - Campus Hub foundations clinic evidence",
        "Figure 1.19. The running HTTP lab",
        "npm run serve:http-journey",
        "Figure 2.9. The native GET form",
        "Figure 2.10. The POST response",
        "npm run serve:form-receipt",
        "Figure 3.14. At 1140 CSS pixels",
        "Figure 3.15. The two card frames",
        "npm run serve:layout-context",
        "Figure 4.18. Eight seat requests",
        "Figure 4.22. After the shallow copy writes Lab C",
        "Figure 4.23. The workshop shows which room is shared",
        "Figure 4.24. The search uses prepared keys",
        "Figure 4.25. The browser shows the original event title",
        "Figure 4.26. An import replaces the current list",
        "Figure 4.27. The browser shows a successful import",
        "Figure 4.28. Named groups capture the building",
        "Figure 4.29. The browser shows the selected room",
        "Figure 4.30. Two modules read the updated seat count",
        "Figure 4.31. After one reservation",
        "Figure 4.32. Each group returns the sum",
        "Figure 4.33. The browser shows the nested",
        "Figure 4.34. Decimal text becomes an exact total",
        "Figure 4.35. The browser shows the integer ticket total",
        "Figure 4.36. A public method checks the request",
        "Figure 4.37. After two seats are reserved",
        "Figure 4.38. Both events have two seats",
        "Figure 4.39. The seat-only ranking keeps B before A",
        "Figure 4.40. The overlap contains eligible participants",
        "Figure 4.41. The browser shows unique registrations",
        "Figure 4.42. The preview error keeps the constructor failure",
        "Figure 4.43. A failed preview keeps both error names",
        "Figure 4.44. The deadline is the first instant",
        "Figure 4.45. The faulty comparison passes",
        "Figure 4.46. After the loop, var callbacks read",
        "Figure 4.47. After reversal, the stored position",
        "Figure 4.48. Editing an object preserves its cache key",
        "Figure 4.49. After the in-place edit, the cached count is 3",
        "Figure 4.50. The same schedule forms different groups",
        "Figure 4.51. Copying the room creates a third reference group",
        "Figure 4.52. Repeated scans make six code comparisons",
        "Figure 4.53. The schedule keeps Design Studio visible",
        "Figure 4.54. New York skips an hour",
        "Figure 4.55. The two local readings show 01:30",
        "Figure 4.56. An omitted note keeps the current value",
        "Figure 4.57. A valid edit replaces three seats with zero",
        "Figure 4.58. Four grapheme clusters contain seven code points",
        "Figure 4.59. A three-grapheme preview preserves three whole symbols",
        "Figure 4.60. A replacement template expands a match token",
        "Figure 4.61. The string replacements expand the match token",
        "Figure 4.62. The first two graphs have the same cycle",
        "Figure 4.63. The early read fails",
        "Answer 47",
        "Answer 50",
        "Answer 53",
        "Answer 56",
        "Answer 58",
        "Answer 61",
        "Answer 64",
        "Answer 67",
        "Answer 70",
        "Answer 73",
        "Answer 76",
        "Answer 79",
        "Answer 82",
        "Answer 85",
        "Answer 88",
        "Answer 91",
        "Answer 94",
        "Answer 97",
        "Answer 100",
        "Answer 103",
        "Answer 106",
        "npm run test:state-workshop",
        "npm run test:seat-check",
        "Figure 5.12. The blank field",
        "Figure 5.13. The form receives",
        "Figure 5.15. The keyboard focus outline",
        "Figure 5.16. The saved card leaves",
        "Figure 5.17. The reset event runs before restoration",
        "Figure 5.18. The fields return to Campus",
        "Figure 5.19. The renderer reads",
        "npm run test:submit-trace",
        "Figure 6.13. The workshop holds",
        "Figure 6.14. Tab B's empty snapshot",
        "Figure 6.15. Tab A receives",
        "Figure 6.16. When Tab B reads",
        "Figure 6.17. A retry requires",
        "Figure 6.18. The first GET",
        "Figure 6.19. Cancellation stops",
        "Figure 6.20. B takes ownership",
        "Figure 6.21. Without an ownership check",
        "Figure 6.22. A's result is ignored",
        "Figure 6.23. Full protection",
        "Figure 6.24. The decoder waits",
        "Figure 6.25. Web Studio is visible",
        "Figure 6.26. All three records",
        "Figure 6.27. When the final object",
        "Figure 6.28. B settles",
        "Figure 6.29. A and B occupy",
        "Figure 6.30. B's failure",
        "Figure 6.31. The jobs settled",
        "Figure 6.32. The preview consumes",
        "Figure 6.33. The three-event preview",
        "Figure 6.34. Reading all events",
        "Figure 6.35. The second page repeats",
        "Figure 6.36. For one event address",
        "Figure 6.37. The second read",
        "Figure 6.38. The server records",
        "Figure 6.39. The old tag",
        "Figure 6.40. The probe",
        "Figure 6.41. The event is ready",
        "Figure 6.42. The network and sliced",
        "Figure 6.43. Inspect the middle",
        "Figure 6.44. The event has arrived",
        "Figure 6.45. The optional notice",
        "Figure 6.46. The notice has arrived",
        "Figure 6.47. A redirect chain",
        "Figure 6.48. The original event path",
        "Figure 6.49. The original path itself",
        "Figure 6.50. JSON decoding completes",
        "Figure 6.51. A valid events array",
        "npm run test:response-workshop",
        "Figure C.3.",
        "Runtime data must earn its type",
        "Session 8 - From an HTTP Listener to an Express API",
        "Figure 8.1. An event is stored",
        "Figure 8.2. The browser receives 200",
        "Figure 8.3. The server returns 201",
        "Figure 8.4. The submitted JSON is readable",
        "Table 8.1 - HTTP outcomes in the Campus Hub server",
        "Worked laboratory answer - room filter",
        "Answer 50",
    ]
    for text in required_text:
        if text not in combined:
            failures.append(f"required text not found: {text}")
    if "\ufffd" in combined:
        failures.append("replacement glyph found in extracted text")
    if "Text alternative:" in combined:
        failures.append("misleading visible Text alternative label found")
    if re.search(r"\bFigure 0\.1\b", combined):
        failures.append("the author's photograph must not have a numbered caption")

    for number, text in enumerate(page_text[1:], start=2):
        if len(text) < 20:
            failures.append(f"page {number} appears blank or nearly blank")

    link_annotations = 0
    misleading_example_links: list[str] = []
    for page in reader.pages:
        for annotation_ref in page.get("/Annots", []):
            annotation = annotation_ref.get_object()
            if annotation.get("/Subtype") == "/Link":
                link_annotations += 1
                action = annotation.get("/A")
                uri = str(action.get("/URI", "")) if action else ""
                if ".example" in uri or "YOUR_GITHUB_USERNAME" in uri:
                    misleading_example_links.append(uri)
    if link_annotations < 5:
        failures.append(f"too few hyperlink annotations: {link_annotations}")
    if misleading_example_links:
        failures.append(
            "fictional or placeholder address encoded as a PDF hyperlink: "
            + ", ".join(sorted(set(misleading_example_links)))
        )

    if failures:
        print("PDF verification failed:")
        for failure in failures:
            print(f"- {failure}")
        raise SystemExit(1)

    print(f"PDF verification passed: {len(reader.pages)} A4 pages")
    print(f"Hyperlink annotations: {link_annotations}")
    print(f"File size: {PDF.stat().st_size:,} bytes")


if __name__ == "__main__":
    main()
