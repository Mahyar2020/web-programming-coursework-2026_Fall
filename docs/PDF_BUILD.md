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
preserves pages 1-214 of the existing Turkish PDF as a legacy base, then rebuilds
Chapters 5-7 from `translations/tr/`. English edits to Chapters 0-4 do not flow
through to those legacy Turkish pages. The new Chapters 0-4 clinic material
lives in the editable Turkish Appendix C and its continuation contents entry.
The corrected and extended Turkish workstation procedure is in editable
Appendix D, linked prominently from the continuation contents. Follow that
guide instead of the Node.js 24 reference in the legacy orientation summary.
Editable Turkish Appendix E contains the Chapter 1 HTTP journey revisions
and is linked from the continuation contents.
Editable Turkish Appendix F contains the Chapter 2 native form receipt
and correction lab and is linked from the continuation contents.
Editable Turkish Appendix G contains the Chapter 3 layout workshop, worked
answers, and localized browser evidence. Open it from the continuation contents.
Editable Turkish Appendix H contains the Chapter 4 seat-request workshop,
including the reasoning, worked answers, and Turkish browser evidence.
Keep the existing Turkish PDF present
when building and migrate the early chapters to editable Turkish source before
claiming full bilingual source parity.
