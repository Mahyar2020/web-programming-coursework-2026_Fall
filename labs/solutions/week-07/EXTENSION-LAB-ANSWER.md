# Week 7 extension laboratory - instructor answer guide

Answers must cite observable evidence rather than reproduce these sentences.

1. The browser starts at `concepts.ts`, then follows value imports to `boundary`,
   `counter`, `model`, and the runtime category value in `types`. A type-only edge
   is erased and therefore cannot create a browser request by itself.
2. A wrong filename is normally a resolution/fetch failure. The failed Network
   URL and first Console diagnostic should agree; a successful response followed
   by a missing-export message would instead be a linking failure.
3. The output becomes 3 because the imported `count` is a live view of the
   exporter's binding, not the value copied when the import statement ran.
4. `satisfies` reports that the invalid literal is not assignable to `Category`
   while retaining the narrow inferred object. The repair is a valid domain
   literal, not `as Category`.
5. Both fields must be nonnegative integers, and registration cannot exceed
   capacity. With capacity 10, counts 10, 0.5 and 11 are accepted, rejected
   and rejected respectively. JavaScript evaluates chained comparisons one
   operation at a time rather than as a mathematical range check.
6. All three HTML files are entry points. Shared dependencies may become a shared
   chunk; page-specific entry code remains separate. Hashed output is generated
   evidence and must be rebuilt from source.
7. `npm ls` shows installation, `npm explain` shows causation, and an SBOM lists
   components. None proves absence of malicious behavior, legal suitability, or
   application correctness.
8. Focus order and meaning must remain usable without a mouse and under zoom. A
   failed fetch must enter the explicit error state, not leave stale loading or a
   blank document.

In the production investigation, the HTML and the JSON are separate responses.
A `200` for the document cannot rule out a `404` for the data. The build
rewrites the module-relative URL to a fingerprinted asset, and the HTTP test
checks that asset against the fixture. A successful browser screenshot answers a
different question: it confirms that parsing, validation and rendering also ran.
