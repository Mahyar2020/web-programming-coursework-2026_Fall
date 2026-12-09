# Week 7 extension laboratory

Complete this investigation after TODOs 1-12. For every activity, submit three
short items: your prediction, the evidence you observed, and your explanation.

1. Reload `concepts.html` with the Network panel open and draw the runtime module
   graph. Explain why a type-only import can disappear from browser requests.
2. Introduce and repair one resolution failure. Classify its loading phase and
   preserve the first Console and Network evidence.
3. Add one `increment()` call and explain the changed live-binding output.
4. Give `configuration.defaultCategory` an invalid literal, run the type checker,
   record the diagnostic, and repair it without an assertion.
5. Check the rule in `boundary.ts`: both counts must be nonnegative integers,
   and `registered <= capacity`. Test a full event, a fractional count, and
   an overbooked event. Do not write a chained comparison in JavaScript.
6. Compare all three HTML entries in `dist` and their shared/page-specific chunks.
7. Inspect the dependency tree, explain why Vite is installed, and create an SBOM.
8. Test keyboard use, 200% zoom, and an explicit failed-fetch state.

## Production delivery investigation

From the repository root, run the following commands. Leave the second command
running, then open `http://127.0.0.1:8077/` in a browser.

```text
npm run build:week07
node scripts/serve-static.mjs labs/solutions/week-07/dist 8077
```

1. Find the event-data request in the Network panel. Refresh while the panel is
   open. Write down its URL, status, and response type. It should return a
   `200` response with `application/json` and the fixture's event array.
2. Predict how a successful page response can coexist with missing event cards.
   Compare the document request with the separate data request. Explain how
   a literal `new URL("./data/events.json", import.meta.url)` identifies an
   asset to Vite, whereas a plain string passed to `fetch` is resolved by the
   browser at runtime and does not cause the file to be copied.
3. Stop the server with Ctrl+C. Run `npm run test:week07` and record the
   final status. Explain why an HTTP delivery check does not itself prove that
   the browser drew the cards. Include a screenshot of the rendered result.

Do not submit `node_modules` or hand-edited `dist` files. Submit source, tests,
the lockfile when it changed, and a concise evidence report.
