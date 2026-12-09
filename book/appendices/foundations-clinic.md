# Appendix C - Campus Hub foundations clinic evidence

The [student investigation](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall/tree/main/labs/foundations-clinic)
includes commands and source. Compare its design with the [W3C Forms Tutorial](https://www.w3.org/WAI/tutorials/forms/),
the [Fetch Standard](https://fetch.spec.whatwg.org/), and the
[MDN JavaScript modules guide](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules).

The screenshots come from the completed lab served locally on port 8078.
They show the same application at the checkpoints in Chapters 0-7. The
browser and local-server illustration labels the two endpoints, with an
outgoing request and returning response shown as arrows. Every asset may
in fact use a separate exchange.

Figure C.1 shows the initial threshold of 2. The card with exactly 2 seats is
retained, making the inclusive comparison visible.

<!-- media:clinic-ready -->

Figure C.2 shows the same cards in one column. The filter wraps without
changing the order of the controls in the document.

<!-- media:clinic-narrow -->

Figure C.3 shows what happens after requesting a missing fixture. The
document and controls remain, the list is cleared, and an explicit status
reports the separate failed data request.

<!-- media:clinic-error -->
