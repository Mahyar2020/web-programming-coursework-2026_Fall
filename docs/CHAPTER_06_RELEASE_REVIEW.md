# Chapter 6 Release Review

Initial review: 2 December 2026. Follow-up: 14 December 2026.
Scope: *Asynchronous JavaScript and Web APIs* and Week 6 laboratory

## Coverage audit

Chapter 6 follows the approved dependency path in `docs/BOOK_ARCHITECTURE.md`.
It begins with observable execution order and develops the browser event loop,
tasks, microtasks, rendering opportunities, timer limits, promise states and
chains, promise combinators, `async`/`await`, sequential and concurrent work,
top-level `await`, Fetch, response metadata, JavaScript Object Notation (JSON),
data validation, explicit interface states, cancellation, stale-response races,
retry policy, same-origin policy, Cross-Origin Resource Sharing (CORS), Web
Storage, storage events, and IndexedDB. Server implementation remains in
Chapter 8; workers and advanced performance engineering remain in Chapter 16.

The English and Turkish manuscripts share Tables 6.1-6.8, Figures 6.1-6.13,
guided practice, 54 exercises, 54 reasoned answers, a 50-item retrieval quiz,
an instructor guide, and annotated standards.
Every figure and table is introduced in the prose. Figures use chapter-local
numeric captions without alphabetic suffixes.

## Research basis

- The WHATWG HTML Standard provides the normative event-loop, task, and
  microtask model.
- ECMA-262 defines promises, jobs, async functions, and `await`.
- The WHATWG Fetch Standard defines requests, responses, body consumption,
  credentials, and CORS behavior.
- RFC 8259 defines the JSON interchange grammar and security considerations.
- MDN connects those standards to current browser practice.
- University of Washington CSE 154 and Stanford CS142 inform the university
  sequencing from asynchronous control flow to data-driven browser interfaces.
- *Eloquent JavaScript*, fourth edition, provides complementary practice and
  advanced reading.

Standards are used as the technical authority; university materials inform
sequencing and laboratory design. The source chapter records direct links and a
technical review date.

## Laboratory and evidence

`labs/starters/week-06/` contains twelve visible teaching tasks. The matching
`labs/solutions/week-06/` implementation separates the API boundary, storage
boundary, and DOM controller. It checks HTTP status and media type, validates
decoded data, exposes loading, empty, error, and ready states, cancels obsolete
requests with `AbortController`, rejects stale results with a request identity,
and synchronizes saved identifiers through the `storage` event.

Ten automated tests cover successful JSON, unsuccessful HTTP status,
representation mismatch, malformed data, cancellation identity, capped
exponential backoff with jitter, storage round trips, malformed storage, and
immutable save toggling, and storage quota failure. Figure 6.12 is an actual
headless-browser capture of the completed solution showing four fetched Campus
Hub events. Figures 6.1-6.11 are
deterministic vector teaching diagrams and are not presented as browser output.

The follow-up response workshop sends headers and an incomplete body before
students choose to release or abort it. It separates status, media type, decoding,
schema validation, cancellation and valid emptiness. Four focused tests verify
those gates using the real local HTTP server. Figure 6.13 is a teaching schematic;
the terminal trace is based on executable outcomes.

## Publication checks

- `npm test`: passed on 2 December 2026, including all ten Week 6 tests.
- `npm run pdf`: passed; generated the 332-page English PDF.
- `npm run pdf:verify`: passed; 332 A4 pages and 1,676 link annotations.
- `npm run pdf:tr` and `npm run pdf:tr:verify`: passed; 275 A4 pages and 514
  link annotations.
- All 332 English pages and 275 Turkish pages were rendered after the final
  builder changes and inspected as contact-sheet overviews. English Chapter 6
  pages 266-301 and Turkish Chapter 6 pages 248-274 were also rendered at a
  larger scale. No clipping, collision, broken arrowhead, missing caption, or
  Chapter 6 figure overflow was visible.

## Turkish edition status

The editable Turkish Chapter 6 source mirrors the English chapter's section
structure, figures, tables, laboratory, exercises, worked answers, quiz, and
references. `scripts/build_turkish_pdf.py` now renders both source-driven
Turkish Chapters 5 and 6, creates linked continuation entries and bookmarks,
and assembles them after the 214-page legacy translated checkpoint. Generated
PDF files remain outputs; corrections are made in Markdown or the builders.
