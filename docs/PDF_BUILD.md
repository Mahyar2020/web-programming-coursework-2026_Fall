# Building the PDF Edition

The PDF edition is generated from the Markdown chapters and tested source files.
Do not edit the PDF directly.

## Requirements

- Python 3.11 or later
- The packages pinned in `requirements-pdf.txt`
- DejaVu Sans, DejaVu Serif, and DejaVu Sans Mono fonts
- Poppler (`pdftoppm` and `pdfinfo`) for visual quality assurance

Install the Python dependencies in a virtual environment:

```powershell
python -m pip install -r requirements-pdf.txt
```

The builder searches common Windows, TeX Live, Linux, and macOS font locations.
Set `COURSE_BOOK_FONT_DIR` to a directory containing the DejaVu TTF files when
they are installed elsewhere.

## Build and verify

```powershell
npm run pdf
npm run pdf:verify
```

The final artifact is written to:

```text
output/pdf/web-programming-from-platform-to-production-foundations-edition-revised-v21.pdf
```

Each successful build also replaces the same-named student download under
`course-book/`. Both PDF verifiers check that the download and its build output
are byte-for-byte identical. Commit the two copies together when publishing an
edition to GitHub.

Intermediate rendered pages used for visual review belong in `tmp/pdfs/` and are
ignored by Git.

## Publication workflow

1. Update Markdown chapters and tested code assets.
2. Run `npm test`.
3. Run `npm run pdf` and `npm run pdf:verify`.
4. Render every PDF page with Poppler.
5. Inspect all rendered pages for overflow, collisions, broken glyphs, table
   readability, headers, footers, and section transitions.
6. Correct the source or builder and repeat until no defects remain.

The PDF builder appends every tested laboratory solution automatically so printed
code cannot drift from repository code.

## Turkish edition build boundary

Run `npm run pdf:tr` followed by `npm run pdf:tr:verify`. The current builder
uses pages 1-165 of the existing Turkish PDF as the legacy base for the front
matter and Chapters 0-3. It refreshes the contents from Chapter 4 onward and
rebuilds Chapters 4-8 and the appendices from editable sources. Edit the Turkish
Chapter 4 file under `translations/tr/` alongside its English source. English
edits to Chapters 0-3 do not flow through to the legacy Turkish pages. The
Chapters 0-4 clinic material lives in the editable Turkish Appendix C.
The corrected and extended Turkish workstation procedure is in editable
Appendix D, linked prominently from the continuation contents. Follow that
guide instead of the Node.js 24 reference in the legacy orientation summary.
Editable Turkish Appendix E contains the Chapter 1 HTTP journey revisions
and is linked from the continuation contents.
Editable Turkish Appendix F contains the Chapter 2 native form receipt
and correction lab and is linked from the continuation contents.
Editable Turkish Appendix G contains the Chapter 3 layout workshop, worked
answers, and localized browser evidence. Open it from the continuation contents.
The Turkish Chapter 4 manuscript includes the seat-request workshop and matching
browser evidence. Editable Appendix H provides its standalone teaching version.
Keep the existing Turkish PDF present
when building and migrate the early chapters to editable Turkish source before
claiming full bilingual source parity.
