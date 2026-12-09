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
5. Add and test the invariant `0 <= registered <= capacity` at the JSON boundary.
6. Compare the two HTML entries and their shared/page-specific chunks in `dist`.
7. Inspect the dependency tree, explain why Vite is installed, and create an SBOM.
8. Test keyboard use, 200% zoom, and an explicit failed-fetch state.

Do not submit `node_modules` or hand-edited `dist` files. Submit source, tests,
the lockfile when it changed, and a concise evidence report.
