# Week 6 Advanced Laboratory - Resilience and Evidence

Complete this laboratory after the Campus Hub loader works. Do not begin by
copying the reference answers. For every station, record four items in your lab
notes: **prediction**, **observed evidence**, **explanation**, and **repair or
decision**.

## Station 1 - Task and microtask trace

Paste this code into the browser Console, but predict all five lines first:

```js
console.log("1 script");
setTimeout(() => console.log("5 timer"), 0);
queueMicrotask(() => console.log("3 queued microtask"));
Promise.resolve().then(() => console.log("4 promise reaction"));
console.log("2 script");
```

Explain why the two microtasks retain their enqueue order and why the zero-delay
timer cannot interrupt the script.

## Station 2 - Promise combinator matrix

Create three promises: one fulfills after 40 ms, one rejects after 20 ms, and one
fulfills after 10 ms. Run `Promise.all`, `Promise.allSettled`, `Promise.any`, and
`Promise.race` with the same three inputs. Record whether each combined promise
fulfills or rejects, its value or reason, and whether input order still matters.

Then repeat `Promise.any` with three rejected promises and inspect
`AggregateError.errors`.

## Station 3 - Own every rejection

Run this function and inspect Console:

```js
function loadBrokenData() {
  return Promise.reject(new Error("Demonstration failure"));
}

loadBrokenData();
```

Repair it twice: first by awaiting it inside `try`/`catch`, then as an explicitly
observed fire-and-forget operation. Explain why a global `unhandledrejection`
listener is useful diagnostic evidence but not the feature's normal recovery.

## Station 4 - One-use response body

Fetch `./data/events.json`, call `json()`, and record `response.bodyUsed`. Attempt
`text()` on the same response and record the rejection. Repeat the experiment,
but create `const copy = response.clone()` before either read. Explain why a
clone is appropriate for this small teaching file but not an unlimited solution
for large streams.

## Station 5 - Cancellation has a reason

Create one `AbortController` for view lifetime and combine it with
`AbortSignal.timeout(100)` using `AbortSignal.any`. Observe `signal.reason` after
the timeout. Repeat by aborting the controller first with a distinct
`DOMException`. Record how the two reasons differ. If the current browser lacks
either static method, record the compatibility evidence and describe the manual
controller-and-timer fallback instead of installing a polyfill during the lab.

## Station 6 - CORS evidence sheet

Choose an instructor-approved cross-origin endpoint. In Network, record:

- page origin and target origin;
- method and application-authored request headers;
- whether an `OPTIONS` row appears;
- `Access-Control-Allow-Origin`, allowed methods, and allowed headers;
- credentials mode; and
- whether JavaScript can read the response and any custom response header.

Do not disable browser security. Explain why a URL can open in the address bar
while a script still cannot read its response.

## Station 7 - Accessible asynchronous state

Use the Accessibility or Elements panel while reloading Campus Hub. Verify that
the status has `role="status"`, the results region changes `aria-busy` from
`true` to `false`, the Reload control exposes its disabled state during the
current request, and keyboard focus remains visible and predictable. Record the
exact announcement text; “spinner visible” is not sufficient evidence.

## Station 8 - Storage is fallible

In Application, replace the saved identifier value with malformed JSON and
reload. The application must recover to an empty set. Next, test the storage
adapter with a fake object whose `setItem()` throws a `QuotaExceededError`.
Design a user-facing fallback that keeps the current page usable without
claiming that the preference was saved. Finally, run
`navigator.storage.estimate()` and explain why its values are estimates rather
than contractual limits.

## Submission evidence

Submit the eight four-part records, one Console trace, one Network capture, one
accessibility-state capture, the storage failure test, and the Git commit hash.
Remove personal data, tokens, and unrelated browser notifications from captures.
