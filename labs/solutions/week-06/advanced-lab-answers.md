# Week 6 Advanced Laboratory - Reference Discussion

These answers describe the required reasoning. Observed timings and CORS headers
may differ by browser and approved endpoint, so evaluate the quality of the
evidence rather than requiring one screenshot.

## Station 1

The order is `1`, `2`, `3`, `4`, `5`. The current script is one task and runs to
completion. `queueMicrotask` enqueues its callback before `.then` enqueues the
promise reaction, so the microtask checkpoint preserves that order. The timer is
a later task even with a requested delay of zero.

## Station 2

With the stated timings, `Promise.all` rejects with the 20 ms reason;
`allSettled` fulfills after every input settles and preserves input order in its
result array; `any` fulfills with the 10 ms value; and `race` also fulfills with
the 10 ms value because that is the first settlement. When every input to `any`
rejects, the combined promise rejects with `AggregateError`; its `errors` array
contains the input rejection reasons in input order.

## Station 3

An unobserved call produces host-level rejection evidence. The owned forms are
`await loadBrokenData()` inside `try`/`catch`, or
`void loadBrokenData().catch(reportFailure)`. A global listener may report a
programming omission, but it lacks the feature context needed to render the
correct recovery action.

## Station 4

After `json()` begins consuming the stream, `bodyUsed` is true and a second body
read rejects. `clone()` creates a second branch only when called before the body
is disturbed. The slower branch may cause buffering, so cloning is a deliberate
small-response decision rather than a general streaming strategy.

## Station 5

The timeout signal normally carries a timeout-specific DOM exception; explicit
controller abort carries the reason supplied by the application. `AbortSignal.any`
adopts the first abort. The interface may ignore replacement cancellation while
showing a specific timeout message. Compatibility failure is itself valid
evidence; a fallback uses one controller, one timer, and clears the timer in
`finally`.

## Station 6

A correct sheet distinguishes navigation from scripted reading. Navigation can
display a cross-origin resource without granting the calling page access to its
body. A non-safelisted method or authored header normally causes `OPTIONS`; the
server's response grants or refuses the actual method and headers. A custom
response header also requires exposure before script can read it.

## Station 7

The meaningful evidence is state exposed through the accessibility tree:
`role="status"` provides a polite announcement, `aria-busy` brackets coherent
updates, disabled prevents a duplicate current action, and focus does not jump
merely because cards were replaced. Visual animation alone does not satisfy the
contract.

## Station 8

Malformed JSON must fail closed to an empty validated set. A quota exception is
not permission to crash or claim success: keep the in-memory choice, announce
that it could not be saved, and offer retry or cleanup if appropriate.
`navigator.storage.estimate()` is approximate because browsers account for
compression and shared storage and reduce fingerprinting precision. Quota,
retention, scope, and trust remain separate questions.
