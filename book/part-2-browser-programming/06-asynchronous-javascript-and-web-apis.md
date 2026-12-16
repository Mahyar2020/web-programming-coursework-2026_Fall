# Session 6 - Asynchronous JavaScript and Web APIs

Chapter 5 ended with an interface whose data already existed in `model.js`. That
arrangement was useful while learning the Document Object Model (DOM), but a real
event list changes independently of the page. New events are published, seats are
reserved, and a service may be slow or temporarily unavailable. The browser must
request current data without freezing the interface, interpret the response, and
make uncertainty visible to the user.

This chapter develops that complete path. It begins with observable execution
order, builds a precise event-loop model, and then introduces promises,
`async`/`await`, the Fetch API, JavaScript Object Notation (JSON), cancellation,
Cross-Origin Resource Sharing (CORS), and browser storage. The continuing Campus
Hub example becomes a small data-driven application with explicit loading,
empty, error, and ready states.

## Session map

Table 6.1 shows the teaching sequence. Each row produces evidence that can be
inspected in source, tests, the browser, or Developer Tools.

**Table 6.1 - Session 6 learning sequence and inspectable evidence**

| Stage | Central question | Evidence |
|---|---|---|
| execution order | Why can later code finish before an earlier operation? | ordering trace and call stack |
| promises | How is a future result represented and transformed? | state diagram and chained result |
| `async`/`await` | What pauses, and what remains responsive? | suspension trace and returned promise |
| Fetch and JSON | How does a response cross the network and data boundary? | Network record, status, headers, and parsed data |
| resilience | How does the interface represent uncertainty and failure? | loading, empty, error, and ready states |
| cancellation | How are obsolete operations stopped or ignored? | aborted request and latest-request check |
| CORS | Why can a visible URL still be unreadable from script? | origin comparison and preflight exchange |
| storage | What may persist in this browser and origin? | Application panel and storage event |
| laboratory | Can the complete Campus Hub feature be explained and tested? | browser output, tests, and Git commit |

## Prerequisites

Before beginning, you should be able to:

- trace a JavaScript function call and call stack from Chapter 4;
- work with arrays, objects, functions, exceptions, modules, `Map`, and `Set`;
- distinguish a URL, origin, HTTP request, and HTTP response from Chapter 1;
- select elements, handle events, maintain state, and render the DOM from
  Chapter 5; and
- run an npm command from the repository root and inspect Console and Network.

## Learning outcomes

After completing this session, you will be able to:

1. distinguish synchronous execution, tasks, microtasks, rendering opportunities,
   and work performed outside the JavaScript call stack;
2. predict common timer and promise ordering without treating the event loop as a
   single first-in-first-out queue;
3. explain promise states, chaining, rejection propagation, settlement, and the
   behavior of `finally`;
4. write `async` functions and decide when independent work should run
   sequentially or concurrently;
5. request a resource with `fetch`, inspect the `Response`, check HTTP status,
   decode JSON, and validate the resulting JavaScript value;
6. distinguish transport, HTTP, representation, data-contract, application, and
   cancellation outcomes;
7. cancel obsolete work with `AbortController` and prevent stale results from
   replacing newer state;
8. explain same-origin policy, CORS response permission, preflight, credentials,
   and why `mode: "no-cors"` is not a general repair;
9. choose among memory, `sessionStorage`, `localStorage`, and IndexedDB while
   respecting performance, privacy, and security boundaries; and
10. implement and verify the asynchronous Campus Hub event loader.

---

# 1. Waiting without freezing the page

Consider a user who selects **Reload events**. The network may answer in 20
milliseconds, two seconds, or not at all. If JavaScript occupied the browser's
main execution path in a loop until the answer arrived, the Reload button could
not respond, keyboard input would appear frozen, and the browser could not paint
useful progress. Waiting is not the same as doing useful computation.

A browser therefore starts many host operations and lets JavaScript continue.
When an operation reaches a meaningful point, the host schedules JavaScript that
can handle the outcome. The JavaScript language supplies functions, promises,
and jobs; the browser host supplies timers, networking, user events, rendering,
and many other Web APIs. Figure 6.1 shows how those responsibilities cooperate.

<!-- figure:async-event-loop -->

The boxes in Figure 6.1 operate together. The call stack runs one JavaScript job
at a time. Browser facilities can wait for time, network, or user activity
without keeping a JavaScript frame on that stack. Queued work becomes eligible
later; it never interrupts the middle of a currently running JavaScript job.

## 1.1 A first ordering trace

Predict the output before running this module:

```js
console.log("A: script starts");

setTimeout(() => console.log("D: timer task"), 0);

Promise.resolve().then(() => console.log("C: promise microtask"));

console.log("B: script ends");
```

The deterministic order is:

```text
A: script starts
B: script ends
C: promise microtask
D: timer task
```

`setTimeout(..., 0)` does not mean “run now.” It asks the host to make a timer
task eligible after at least the requested delay. The current script finishes
first. Promise reactions run as microtasks at the microtask checkpoint that
follows the current task. Only then can a later timer task be selected.

## 1.2 Tasks, microtasks, and rendering opportunities

Table 6.2 gives a practical model. The HTML Standard is more precise: an event
loop can have multiple task queues selected according to defined task sources
and user-agent scheduling. Therefore, “one queue” is a teaching shortcut that
must not be mistaken for the complete browser algorithm.

**Table 6.2 - Browser scheduling categories and representative sources**

| Category | Representative source | When its JavaScript can run |
|---|---|---|
| current task | initial script, click handler, timer callback | until its stack becomes empty |
| microtask | promise reaction, `queueMicrotask`, mutation observer delivery | at a microtask checkpoint before the next ordinary task |
| later task | timer, many user interactions, networking steps | when selected after the current task and checkpoint |
| rendering opportunity | style, layout, paint | between suitable event-loop turns; not after every statement |
| parallel host work | network or other external activity | outside the current JavaScript stack; completion later schedules work |

Microtasks are useful for finishing a small consistency step before another task
observes state. They are dangerous when code keeps adding more microtasks. The
browser must empty the microtask queue at a checkpoint, so an endless or very
large chain can delay input and rendering. “Asynchronous” does not automatically
mean “fast,” “parallel JavaScript,” or “responsive.” Long computation on the main
thread still blocks the interface; workers are introduced in Chapter 16.

## 1.3 Timers express a minimum delay, not a deadline

The callback in `setTimeout(callback, 1000)` becomes eligible after roughly one
second; it may run later because another task is executing, microtasks are being
drained, the page is throttled, or the operating system is busy. Use a measured
timestamp when elapsed time matters:

```js
const startedAt = performance.now();

setTimeout(() => {
  const elapsed = performance.now() - startedAt;
  console.log(`The callback ran after ${Math.round(elapsed)} ms.`);
}, 1000);
```

Do not build an authoritative countdown by subtracting one on every timer tick;
delays accumulate. Derive the displayed remainder from a target timestamp.

Waiting for a network body is a different kind of wait. An `await` suspends
that function, not the browser's event loop. By contrast, a loop that keeps
asking whether the response has arrived occupies the thread the browser
needs to run your callback. In Section 8.11, the body remains incomplete
while the learner can still activate Release or Cancel. The wait did not
lock the page.

---

# 2. Promises represent future outcomes

A callback says, “run this function later.” A promise adds a stable object that
represents the eventual outcome. Code can return that object, store it, combine
it with other promises, or attach reactions without knowing when the operation
will finish.

A promise begins **pending**. It can become **fulfilled** with a value or
**rejected** with a reason. Fulfilled and rejected are the two settled states.
Once settled, it never changes state again. Figure 6.2 also shows that a promise
may be resolved to follow another promise before its final state is known;
“resolved” and “fulfilled” are therefore not perfect synonyms.

<!-- figure:promise-states -->

## 2.1 Consumers usually do not construct the promise

Many APIs already return promises:

```js
const responsePromise = fetch("./data/events.json");
```

The caller should not wrap that promise in `new Promise`. Promise construction is
appropriate when adapting a genuinely callback-based operation or defining a
new asynchronous primitive. An unnecessary wrapper adds failure paths and often
forgets to forward rejection or cancellation.

## 2.2 Chaining transforms outcomes

`then` returns a new promise. Its callback's completion determines that new
promise:

- returning an ordinary value fulfills the next promise with that value;
- returning a promise makes the next promise adopt its eventual outcome;
- throwing an exception rejects the next promise; and
- omitting a handler lets the existing value or rejection continue.

```js
fetch("./data/events.json")
  .then(checkHttpStatus)
  .then((response) => response.json())
  .then(validateEvents)
  .then(renderEvents)
  .catch(renderFailure);
```

The `return` before `response.json()` is essential in a block-bodied callback.
Without it, the next link receives `undefined` before decoding finishes.

## 2.3 Rejection, catch, and finally

`catch(handler)` is equivalent to `then(undefined, handler)`. Place it where the
program can meaningfully recover or translate the failure. A catch handler that
logs and returns normally converts the chain to fulfillment; rethrow when the
caller must still observe failure.

`finally(handler)` is for cleanup that should happen after fulfillment or
rejection. Its callback receives no outcome argument. If it completes normally,
the original value or reason continues. If it throws or returns a rejected
promise, that new failure replaces the previous outcome.

```js
showSpinner();

loadEvents()
  .then(renderEvents)
  .catch(renderFailure)
  .finally(hideSpinner);
```

Avoid beginning an asynchronous operation without returning, awaiting, or
deliberately observing its promise. An unhandled rejection is evidence that a
failure escaped the program's intended boundary.

## 2.4 Combining independent promises

Table 6.3 compares the standard combinators. “First” means first to settle or
fulfill, not first in array order.

**Table 6.3 - Promise combinators and their decision rules**

| Method | Fulfills when | Rejects when | Useful question |
|---|---|---|---|
| `Promise.all` | every input fulfills; values preserve input order | the first input rejects | Do all results belong to one required outcome? |
| `Promise.allSettled` | every input settles | it does not reject because an input rejected | What happened to every independent operation? |
| `Promise.any` | the first input fulfills | every input rejects, with `AggregateError` | Can any source provide an acceptable result? |
| `Promise.race` | the first input settles | the first input settles by rejection | Which outcome settles first? |

Starting promises before awaiting them creates concurrency:

```js
const eventsPromise = fetchEvents();
const noticesPromise = fetchNotices();
const [events, notices] = await Promise.all([eventsPromise, noticesPromise]);
```

This is appropriate only when the operations are independent. If the second
request needs an identifier produced by the first, sequential awaits express the
real dependency.

The combinator observes operations. It does not cancel them.
If events fails first, `Promise.all` rejects even though the notice
request can continue. If that work is no longer needed, give it a
cancellation signal and settle its owner deliberately. Likewise,
racing a request against a timer's promise does not stop the losing
request. Ask separately which result you will use and which operations
should still be allowed to run.

## 2.5 Unhandled rejection is a diagnostic, not a recovery strategy

A promise rejection becomes *unhandled* when no rejection handler is attached
by the time the host checks it. Browsers report that situation through the
Console and the `unhandledrejection` event. The event is useful for centralized
telemetry and for finding missing ownership, but it is too late to serve as the
ordinary recovery path for a feature:

```js
window.addEventListener("unhandledrejection", (event) => {
  console.error("Unhandled asynchronous failure", event.reason);
});
```

Do not call `preventDefault()` merely to silence the Console. Repair the missing
`await`, `return`, or `catch` at the feature boundary. A fire-and-forget operation
must still state its policy explicitly—for example,
`void sendTelemetry().catch(logTelemetryFailure)`. The `void` operator documents
that the returned promise is intentionally not used; the attached `catch` still
observes failure.

`Promise.withResolvers()` is modern vocabulary for the less common case in
which an external event must settle a promise. It returns `{ promise, resolve,
reject }`. Most application code should continue to consume promises returned by
APIs rather than manufacture them. When compatibility with older environments
matters, check the project's browser baseline before using this newer method.

---

# 3. async and await preserve the promise model

The `async` keyword makes a function return a promise. Returning `42` fulfills
that promise with `42`; throwing rejects it. The `await` operator observes a
promise-like value inside an async function or at the top level of a module.

```js
async function loadTitles() {
  const events = await fetchEvents();
  return events.map((event) => event.title);
}

const titlesPromise = loadTitles(); // Promise, not Array
```

`await` does not block the browser or freeze all JavaScript. It suspends the
surrounding async function. That function's continuation is scheduled after the
awaited promise settles. Figure 6.3 distinguishes the suspended function from
the browser, which can continue processing other eligible work.

<!-- figure:async-await-suspension -->

## 3.1 Structured error handling

Use `try`/`catch` when this function owns recovery or must translate an error for
its caller. Use `finally` for cleanup that must happen in both paths.

```js
async function refreshEvents() {
  setLoading(true);
  try {
    const events = await fetchEvents();
    renderEvents(events);
  } catch (error) {
    renderFailure(error);
  } finally {
    setLoading(false);
  }
}
```

A broad catch should not turn programmer mistakes into a misleading “network
error.” Classify known failure types and preserve unexpected errors for
diagnosis.

Place the await inside the boundary that must handle its rejection.
Returning a promise from a `try` block is not the same as awaiting it
there. If the promise rejects later, the enclosing `catch` does not
handle that rejection unless the call is awaited in the block. Use
`return await` deliberately when this function must translate that
failure. Outside such a boundary, returning the promise can let its
caller own recovery.

## 3.2 Sequential and concurrent await

This version is sequential:

```js
const events = await fetchEvents();
const notices = await fetchNotices();
```

If each request takes one second, the total is approximately two seconds. When
they are independent, start both first and await together. When the second
depends on the first, sequential execution is correct. Performance is not a
reason to erase a dependency.

## 3.3 Top-level await and module evaluation

Top-level `await` is available in modules, but an importing module waits for the
awaited module's evaluation. A slow top-level network request can delay an entire
module graph and complicate failure handling. Application startup functions are
often clearer because they provide an explicit place to render loading and error
states.

---

# 4. Fetch crosses an HTTP boundary

The Fetch API accepts a URL or `Request` and returns a promise for a `Response`.
The response becomes available after the browser has response status and headers;
reading its body is another asynchronous operation. Figure 6.4 shows these
separate boundaries.

<!-- figure:fetch-pipeline -->

```js
async function fetchEvents({ signal } = {}) {
  const response = await fetch("./data/events.json", {
    headers: { Accept: "application/json" },
    signal,
  });

  if (!response.ok) {
    throw new Error(`HTTP ${response.status}`);
  }

  const value = await response.json();
  return validateEvents(value);
}
```

## 4.1 A fulfilled fetch can still carry an HTTP failure

`fetch` normally rejects for a request that cannot produce a usable response,
for example a network failure, an abort, or a CORS failure. It normally fulfills
for HTTP responses such as `404 Not Found` and `503 Service Unavailable`.
Therefore, check `response.ok` or the specific status contract.

`response.ok` is true for status codes from 200 through 299. Do not assume every
successful API uses exactly `200`; creation may return `201`, and a successful
request may intentionally return `204` with no body.

Do not send every successful response straight to `json()`. When the
endpoint promises 204, finish that action without decoding. An empty
body and the JSON value `[]` are not interchangeable. The first is no
representation. The second is a representation of an empty collection.
The workshop uses both deliberately. The control request returns 204,
while the data request can return 200 with an empty list.

## 4.2 Headers describe the representation

The `Content-Type` response header describes the body's media type. A server or
proxy may return an HTML error page even when the client expected JSON. Checking
the media type makes that boundary failure clearer:

```js
const contentType = response.headers.get("content-type") ?? "";
const mediaType = contentType.split(";")[0].trim().toLowerCase();
if (mediaType !== "application/json") {
  throw new TypeError(`Expected JSON; received ${contentType || "unknown"}.`);
}
```

The first part of `application/json; charset=utf-8` is the media type.
The semicolon separates parameters. An endpoint may deliberately support
other JSON-based media types such as `application/problem+json`, but
decide that in the contract instead of searching for a substring.

The `Response` body is a stream and is normally consumable once. After
`response.json()`, `response.bodyUsed` is true. Clone before consumption only
when two consumers are genuinely required; cloning does not make an unbounded
stream free.

## 4.3 JSON is text, then an untrusted JavaScript value

JavaScript Object Notation is a language-independent text format. It can encode
strings, numbers, booleans, `null`, arrays, and objects. It does not directly
encode `undefined`, functions, `BigInt`, `Map`, `Set`, dates, cyclic object
graphs, or class behavior.

```js
const text = '{"title":"Robotics night","capacity":80}';
const value = JSON.parse(text);
```

Successful parsing proves syntax, not meaning. `value.capacity` could be
negative, a string, or absent in a different response. Validate the data contract
before domain logic or DOM rendering. TypeScript types in Chapter 7 will improve
development-time checking, but network data still requires runtime validation.

In the workshop, `{"events":"not an array"}` is readable JSON, but it is
not a list of events. A syntactically invalid body never reaches this test.
If the contract asks for an array of events, validate the array and its
members. An empty array can pass both checks and has a useful meaning of
its own.

Never parse JSON with `eval`. JSON is data, not executable code.

## 4.4 Request method, query, headers, and body

Use `URL` and `URLSearchParams` rather than hand-concatenating user input:

```js
const url = new URL("/api/events", location.origin);
url.searchParams.set("category", "technology");
url.searchParams.set("limit", "20");
const response = await fetch(url);
```

For a JSON request body, serialize explicitly and declare the media type:

```js
await fetch("/api/events", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ title: "Robotics night", capacity: 80 }),
});
```

Client code does not grant authorization by choosing a method or hiding a
button. The server chapters will validate authentication, authorization, method,
media type, and body data at the trust boundary.

**Table 6.4 - Fetch objects and distinct responsibilities**

| Object or value | Responsibility | Common evidence |
|---|---|---|
| `URL` | structured resource address and query parameters | final address in Network |
| `Request` | method, URL, headers, body, mode, credentials, signal | request row and headers |
| `Response` | status, headers, body stream, response type | status and response headers |
| parsed JSON value | JavaScript representation of response text | debugger value |
| validated domain data | value proven to satisfy application rules | tests and rendered state |

## 4.5 A response body is a one-use stream

The status and headers can be inspected without consuming the body. Calling
`response.json()`, `response.text()`, or another body-reading method consumes
the response stream. Afterwards `response.bodyUsed` is `true`, and a second
read rejects. This often surprises a developer who logs the body and then tries
to parse it again.

```js
const response = await fetch("./data/events.json");
console.log(response.status, response.headers.get("content-type"));

const events = await response.json();
console.log(response.bodyUsed); // true
```

If two genuine consumers need the same small response, clone it *before* either
consumer reads it:

```js
const response = await fetch("./data/events.json");
const auditCopy = response.clone();

const events = await response.json();
const auditText = await auditCopy.text();
```

Figure 6.9 shows the branch created by `clone()`. Cloning is not free unlimited
storage: unread data may be buffered for the slower consumer. For large bodies,
design one streaming pipeline instead of cloning casually.

Two separate promises are involved even if the server sends the entire
reply in one burst. The first provides an inspectable response. The second
consumes the body. If the connection ends while the body is incomplete,
the first promise can already be fulfilled and the second can still reject.
If a complete body arrives but is not valid JSON, decoding rejects for
a different reason. Section 8.11 separates these boundaries.

<!-- figure:fetch-body-lifecycle -->

---

# 5. Failure is a set of different outcomes

“The API failed” is too vague to guide a repair. Figure 6.5 and Table 6.5 classify
the boundaries in order. The user message may remain concise, but diagnostic
evidence should preserve which boundary failed.

<!-- figure:async-failure-boundaries -->

**Table 6.5 - Failure taxonomy for an asynchronous data feature**

| Boundary | Example | Evidence | Typical response |
|---|---|---|---|
| request construction | invalid URL or unsupported option | thrown exception before Network row | repair client code |
| transport or policy | offline, DNS, TLS, CORS, connection reset | rejected fetch; Console and Network | retry option or policy/server repair |
| HTTP outcome | `404`, `429`, `503` | fulfilled fetch with non-ok status | status-specific message or controlled retry |
| representation | expected JSON, received HTML | `Content-Type`; parse failure | report server/proxy mismatch |
| data contract | parsed value lacks required fields | validator error and captured value | reject data; fix producer/contract |
| application rule | event is full or user lacks permission | valid data with domain outcome | explain outcome, do not call it network failure |
| cancellation | request intentionally aborted | `AbortError` or signal reason | usually no error announcement |

## 5.1 Loading, empty, error, ready, and stale

A data-driven interface needs more than “data or no data.” Model explicit states:

- **idle** - no operation has started;
- **loading** - a current request is pending;
- **empty** - the request succeeded and valid data contains no results;
- **error** - the current attempt cannot produce usable data;
- **ready** - valid current data is available; and
- **stale** - older data is displayed while refresh is underway or has failed.

Empty and error must not share one blank box. An empty result is successful
information. An error means the application cannot know the result. If stale
data is shown, label when it was last updated and avoid presenting it as current.

Accessible status text should describe meaningful state changes without
announcing every decorative update. Keep controls keyboard-operable while
preventing accidental duplicate actions where appropriate.

## 5.2 Cancellation stops work that no longer matters

`AbortController` owns a signal. Pass the signal to operations that support it,
then call `abort()` when the result is obsolete or the owning interface is
removed.

```js
const controller = new AbortController();
const request = fetch("./data/events.json", { signal: controller.signal });

controller.abort(new DOMException("View closed", "AbortError"));
await request;
```

Aborting is cooperative. It does not roll back a server-side change that may
already have occurred. It prevents the client from continuing to wait for or
consume the operation according to that API's cancellation contract.

The same signal can also stop consumption after `fetch()` has fulfilled.
An abort does not undo the fact that the client already received HTTP 200.
Instead, the pending body read rejects. Do not label this “bad JSON.”
In this case decoding never completed.

## 5.3 Prevent stale-response races

Suppose request A starts, request B starts later, B finishes first, and then A
finishes. Without protection, A can replace the newer B result. Figure 6.6 shows
two complementary defenses: abort the superseded operation and also compare a
monotonic request identifier before committing state.

<!-- figure:async-cancellation-race -->

Cancellation may arrive too late or an API may not support it, so the identifier
check remains valuable:

```js
const currentRequest = ++requestNumber;
const events = await fetchEvents({ signal: controller.signal });
if (currentRequest !== requestNumber) return;
state.events = events;
```

Apply the ownership check to error handling and cleanup as well as success.
If request A is superseded, its late `catch` must not show an error over
request B, and its late `finally` must not re-enable B's controls. Capture
the controller and identity for each run. Compare the run with the current
run after each await before changing visible state.
Section 8.14 isolates these writes by letting both requests finish in
an order you choose.

## 5.4 Retry only with a policy

Retries increase traffic and can repeat side effects. A safe policy answers:

1. Is the operation safe or idempotent to repeat?
2. Is the failure plausibly temporary, such as selected `429` or `503` outcomes?
3. Did the server provide `Retry-After`?
4. What is the attempt limit and total time budget?
5. How will cancellation stop the wait and the next attempt?

A common delay model is capped exponential backoff with jitter:

```text
rawDelay = min(cap, base * 2^attempt)
actualDelay = rawDelay * random value between 0.5 and 1.0
```

For `base = 250 ms`, attempts 0, 1, and 2 have raw delays of 250, 500, and
1000 ms before the cap. Jitter prevents many clients from retrying at exactly the
same instant. This formula is an engineering policy, not a universal protocol
rule.
Section 8.13 lets you observe the server's requested delay, the client budget,
and cancellation in the browser's request log.

## 5.5 Compose cancellation reasons deliberately

One operation can become obsolete for several reasons: the user starts a newer
request, leaves the view, presses Cancel, or exceeds a product timeout. Modern
browsers provide `AbortSignal.timeout(milliseconds)` and
`AbortSignal.any(signals)` for composing these policies:

```js
const viewController = new AbortController();
const signal = AbortSignal.any([
  viewController.signal,
  AbortSignal.timeout(5000),
]);

await fetch("./data/events.json", { signal });
```

The signal exposes `aborted` and `reason`; `throwIfAborted()` lets an API fail at
a deliberate checkpoint. Preserve the reason because “user replaced the
request” and “service exceeded five seconds” may require different logging and
different messages. A timeout is a product policy, not proof that the server is
down. Cancellation support belongs to the underlying API; promises themselves
do not contain a general cancel operation.

## 5.6 Loading state must be perceivable, not merely visible

A spinner without text may be meaningless to a screen-reader user and may be
missed by anyone with low vision or reduced attention. The Campus Hub uses a
status element for concise announcements and marks the changing results region
busy while a current request is pending. Set `aria-busy="true"` before a group
of related changes and return it to `false` only after the region represents one
coherent state.

```js
eventList.setAttribute("aria-busy", String(state.phase === "loading"));
status.textContent = state.phase === "loading"
  ? "Loading current events..."
  : `Loaded ${state.events.length} events.`;
```

Figure 6.10 follows one request through the states users can perceive. Disabling
Reload while the same request is active prevents accidental duplicate work, but
unrelated navigation should remain available. Do not move keyboard focus on
every refresh; announce the result and preserve the user's place unless the
action truly changes context.

<!-- figure:accessible-async-state -->

---

# 6. Same-origin policy and CORS

Chapter 1 defined an origin as scheme, host, and port. Browser scripts are
normally restricted from reading cross-origin responses. Cross-Origin Resource
Sharing is an HTTP-header protocol through which a server can grant selected
origins permission to read a response. CORS is not an authentication system and
does not prevent requests from every non-browser client.

Figure 6.7 shows the two relevant paths. Same-origin requests do not need a CORS
grant. A qualifying cross-origin request may first trigger an `OPTIONS` preflight;
the browser sends the actual request only when the server's response permits the
method and headers.

<!-- figure:cors-preflight -->

## 6.1 CORS is controlled by the responding server

Application JavaScript cannot repair a missing
`Access-Control-Allow-Origin` response header. The service must intentionally
allow the page's origin. Never install a browser extension that disables web
security as a normal development solution; it removes evidence and creates an
unsafe environment.

`mode: "no-cors"` is not a way to fetch readable JSON. It produces an opaque
response whose body and most metadata are unavailable to JavaScript. That mode
serves specialized “send without reading” and service-worker cases.

## 6.2 Credentials require a narrow contract

Cross-origin `fetch` does not include credentials by default. With
`credentials: "include"`, the server must allow the exact origin and credentials;
the wildcard origin cannot authorize a credentialed response. Cookie policy and
`SameSite` rules still apply. Broadly reflecting arbitrary origins while allowing
credentials can expose private data. Authentication and Cross-Site Request
Forgery protections are developed in Chapter 11.

Network is not identical to what script may read. Developer Tools may
display a response that the page cannot inspect. Conversely, script
receiving a generic fetch rejection does not prove the server never got
the request. Compare the request row and Console diagnosis with the
server's logs for a service you control. Do not loosen an origin policy
just because the Console mentions a network error.

## 6.3 Preflight is not the business request

A preflight asks whether the actual method and request headers are permitted. It
must not create the event, charge a card, or perform the requested business
action. In Developer Tools, inspect both rows. A successful `OPTIONS` response
followed by a failing `POST` means permission negotiation succeeded but the
actual operation failed later.

## 6.4 “Simple request” is a precise protocol category

A cross-origin request avoids preflight only when it satisfies the CORS
safelisted constraints: it uses a safelisted method (`GET`, `HEAD`, or `POST`),
only safelisted request headers, and—when `Content-Type` is authored—one of the
safelisted media types. Adding `Authorization`, using `PUT`, or sending
`application/json` normally moves the exchange to the preflight path. “Simple”
does not mean secure, authenticated, or harmless.

The server may also need `Access-Control-Expose-Headers` before JavaScript can
read a non-safelisted response header. A header visible in the Network panel is
not automatically readable through `response.headers`. Diagnose CORS by writing
down the page origin, target origin, method, authored request headers,
credentials mode, preflight response, and actual response—not by changing
options at random.

---

# 7. Browser storage is local, scoped, and untrusted

Memory disappears when the page is discarded. Sometimes the interface should
remember a preference or draft. Figure 6.8 compares the lifetimes and scopes used
in this chapter.

<!-- figure:browser-storage-scopes -->

**Table 6.6 - Choosing a browser-side storage mechanism**

| Mechanism | Lifetime and scope | Interface | Suitable examples |
|---|---|---|---|
| ordinary memory | current page execution | JavaScript values | current request, selected filter |
| `sessionStorage` | origin plus one tab session | synchronous string key/value | tab-specific wizard progress |
| `localStorage` | origin; persists across browser restarts subject to policy | synchronous string key/value | small non-sensitive preference |
| IndexedDB | origin; persistent structured records subject to policy | asynchronous database requests/transactions | larger searchable offline data |

## 7.1 Web Storage stores strings

Serialize structured values deliberately:

```js
const key = "campus-hub:saved-event-ids:v1";
localStorage.setItem(key, JSON.stringify([...savedIds]));

const parsed = JSON.parse(localStorage.getItem(key) ?? "[]");
```

Storage can be absent, blocked, full, corrupted, or edited by the user. Wrap
access at an application boundary and validate parsed values. A version suffix
in the key makes a future migration explicit.

Web Storage is synchronous. Large reads, writes, or repeated serialization can
block the main thread. Use it for small values, not as a replacement for a
server database or an unbounded cache.

The failure boundary starts before `getItem()` or `setItem()`.
Access to `window.localStorage` itself can throw when the browser's
policy disallows storage for the document. A helper that catches only
`setItem()` will not catch an error while its argument is evaluated.
Acquire the storage object inside the guarded operation, and give
the in-memory version of the feature a clearly labeled fallback.

## 7.2 The storage event coordinates other documents

When one same-origin document changes Web Storage, other relevant documents can
receive a `storage` event. The document that made the change does not use that
event as confirmation of its own write. The Week 6 solution updates its own state
directly and uses `storage` only to synchronize another tab.

## 7.3 Storage is not a secret vault or authority

Do not store passwords, private keys, long-lived bearer tokens, or authoritative
permissions in Web Storage. Script running in the origin can read it, and users
can edit their own browser data. A saved event identifier is a preference, not a
reservation. The server remains authoritative for seats and identity.

Storage is also a privacy decision. Collect only what the feature needs, explain
its purpose, define retention, and offer deletion. Private browsing, user
settings, quota rules, and eviction mean persistence is best effort rather than
permanent.

## 7.4 IndexedDB belongs in the mental model

IndexedDB stores structured records and supports indexes and transactions with
an asynchronous API. It is appropriate when data is larger or requires queries.
This chapter introduces the choice but does not build an offline database;
service workers, Cache Storage, and offline-first architecture belong to Chapter
23. Browser storage does not replace PostgreSQL in Part III because it belongs to
one browser profile and is not shared authority for all users.

## 7.5 Quota, eviction, and partitioning weaken “persistent”

Browser-managed storage is best effort by default. The user can clear it;
private browsing usually discards it at the end of the private session; storage
pressure can evict it; and privacy defenses may partition an embedded third-party
origin. Exact quotas vary by browser and device, so application logic must not
depend on one memorized number.

`navigator.storage.estimate()` reports approximate usage and quota. Approximate
is intentional: compression, deduplication, and anti-fingerprinting measures make
byte-perfect reporting inappropriate.

```js
if (navigator.storage?.estimate) {
  const { usage = 0, quota = 0 } = await navigator.storage.estimate();
  console.log(`Using about ${usage} of ${quota} bytes.`);
}
```

Writes can throw `QuotaExceededError`, so storage adapters need `try`/`catch`
and a feature-specific fallback. Figure 6.11 separates four independent facts:
scope determines who can see the data; quota limits how much may be stored;
retention policy determines whether the browser may evict it; and authority
determines whether the data is trusted. Persistence does not imply any of the
other three.

<!-- figure:storage-reliability-boundaries -->

---

# 8. Guided laboratory: live Campus Hub events

The laboratory upgrades the event explorer from Chapter 5. The HTML shell loads
first, `app.js` requests `data/events.json`, `api.js` enforces the network and
data contract, and `storage.js` preserves saved identifiers. Figure 6.12 shows the
tested solution after the JSON response reaches the ready state.

<!-- media:week-06-browser-output -->

## 8.1 Begin in the repository root

In a new VS Code terminal, verify the project marker:

```powershell
Get-Item package.json
```

Then run the starter:

```text
npm run serve:week06:starter
```

Leave the server terminal running and open `http://localhost:8000/`. A white page
or `ERR_CONNECTION_REFUSED` means you should inspect the terminal and address
before editing JavaScript.

## 8.2 Inspect the request before implementing it

Open Developer Tools, select **Network**, reload, and select `events.json`. Record
the Request URL, status, `Content-Type`, response body, and initiator. This proves
that the static teaching server can deliver JSON; it does not make that server a
production API.

## 8.3 Complete the API boundary

In `api.js`:

1. make `validateEvents` require an array of event-shaped records;
2. call the injected `fetchImpl` with the URL, `Accept` header, and signal;
3. throw `HttpError` when `response.ok` is false;
4. require a JSON media type;
5. decode the body exactly once and validate it; and
6. implement capped exponential retry delay with jitter.

Dependency injection through `fetchImpl` lets tests supply deterministic
responses without contacting a real service.

## 8.4 Complete storage behavior

In `storage.js`, parse the stored JSON inside `try`/`catch`, require an array of
strings, and return a `Set`. Serialize the set as an array. Make `toggleSaved`
return a new set rather than mutating its input.

## 8.5 Render the four observable outcomes

In `app.js`, complete `createCard` and `render`. The state machine must produce:

- a loading message with an empty result list;
- an error message that offers a useful next action;
- an empty message that says the request succeeded but returned no events; and
- a ready list with safe text, formatted time, availability, and saved state.

Do not represent loading by leaving old content unexplained. If you intentionally
keep stale content during refresh, label it as previously loaded.

## 8.6 Add cancellation and stale-result protection

Before each load, abort the previous controller and increment `requestNumber`.
After awaiting data, compare the captured number with the current number before
committing state. Treat `AbortError` as expected cancellation, not a service
failure. Keep the final `render()` conditional on the same current request.

## 8.7 Connect saved state and other tabs

Delegate save-button clicks from the event list, persist the new set, render, and
restore focus to the replacement button. Handle `storage` for the saved key so a
second same-origin tab can update. Test with two tabs side by side.
Section 8.12 shows what the notification can tell you when two tabs write
whole lists to the same key.

## 8.8 Run tests and collect evidence

In a second terminal, run:

```text
npm run test:week06
```

The expected final line is:

```text
Week 6 asynchronous JavaScript, Fetch, storage, and resilience checks passed.
```

Then verify:

1. the Network panel shows `events.json` with status 200 and JSON media type;
2. four cards appear after a visible loading state;
3. Reload never duplicates cards;
4. saved state survives reload;
5. a second tab receives saved-state changes;
6. changing the URL temporarily to `./data/missing.json` produces an HTTP error
   state rather than an unhandled rejection;
7. changing the URL temporarily to `./index.html` produces a media-type error;
8. the Console has no unexplained red errors in the repaired version; and
9. keyboard focus remains visible and logical.

Restore the correct URL after the failure experiments.

## 8.9 Compare with the reference solution

Stop the starter with `Ctrl+C`, then run:

```text
npm run serve:week06:solution
```

Explain each difference in terms of a contract: scheduling, HTTP, data shape,
cancellation, rendering state, storage, or accessibility. Commit with a message
such as `Complete Week 6 asynchronous event loader` and push the coursework
repository.

## 8.10 Complete the resilience and evidence laboratory

The first laboratory builds the feature. The second asks whether you can explain
and test its boundaries without relying on the happy path. Open
`labs/week-06/advanced-lab.md` and complete the eight stations:

1. predict a task/microtask trace before running it;
2. compare all four promise combinators;
3. observe and then repair an unhandled rejection;
4. prove that a response body is one-use and cloning must happen first;
5. distinguish timeout, replacement, and explicit cancellation reasons;
6. document a CORS preflight from Network evidence;
7. verify `aria-busy`, status announcements, and preserved keyboard focus; and
8. force malformed and quota-failure storage paths without losing the page.

Record a prediction, observed evidence, explanation, and repair for every
station. The reference discussion is in
`labs/solutions/week-06/advanced-lab-answers.md`; read it only after preserving
your own evidence.

---

## 8.11 Response workshop - Separate headers, body, and a usable result

A Campus Hub request shows HTTP 200 in the Network panel, but the event
card is missing. It is too early to say the server gave the page a usable
event. Is the body still arriving? Is it readable JSON? Does it contain
the data promised by the endpoint? Figure 6.13 maps the decisions. The
workshop lets you observe them one at a time without using an external
service or guessing how long the network will take.

<!-- figure:response-workshop-gate -->

### Step 1 - Start the local server and inspect two requests

In Visual Studio Code, select **File > Open Folder** and open the
coursework folder containing `package.json` and `labs`. Select
**Terminal > New Terminal** and run the following there.

```text
dir package.json
npm run serve:response-workshop
```

The first command confirms the folder. The second starts the local
server in `labs/week-06-response/server.mjs`. A successful start shows
`Open http://127.0.0.1:8086/`. Leave the terminal running and type
that address into a browser. Use **Türkçe** for the translated interface.
If 8086 is already in use by another service, run
`node labs/week-06-response/server.mjs 8186` and open
`http://127.0.0.1:8186/` instead.

Open Developer Tools with **F12** or **Ctrl+Shift+I**. In **Network**,
turn on recording, clear older entries, and select **Fetch/XHR**. If that
filter is unavailable, keep **All** and look for `events?run=`. The
browser sends `GET /api/events` to obtain data. **Release body** sends
a separate `POST /api/release` with the same run identifier. The second
request is a teaching control, not part of a production events endpoint.

### Step 2 - Observe the waiting body, then release it

Leave **Valid event** selected and choose **Start request**. The server
sends 200, the headers, and the opening bytes of an unfinished JSON
object. In the trace, the browser reports the status, then starts the
body read. The event still cannot be shown. Look at **Headers** and
**Timing**. The status can be visible while the transfer remains pending.
The server closes a run left open for 90 seconds so an abandoned
experiment does not hold resources indefinitely.

Open `lifecycle.js` to find the two separate awaits. This excerpt
isolates their responsibilities. The complete file checks status and
media type before it attempts to decode JSON.

```js
const response = await fetch(url, { signal });
// A response with status and headers is available here.
const data = await response.json();
// Only here has the complete body been decoded.
```

Choose **Release body**. The control request returns 204 with no body.
The original data request is still the same 200, but its body now
finishes. The trace continues through decoding and validation.
Compare the test's observed stages before and after release.

```text
Before release  headers → waiting
After release   headers → waiting → decoded
Validated       { id: "wc-01", title: "Web Studio" }
```

### Step 3 - Cancel after headers and then try replacing a request

Start a new valid request. Once the body is waiting, select **Cancel
request** instead of releasing it. The trace keeps the HTTP 200 that
already arrived and then reports cancellation. It must not display
a decoded record. Browser versions may label the Network row
differently. The durable evidence is that the program received a
response but did not commit a usable result.

Keep the valid case selected and start again. While its body waits,
select **HTTP 503** and start a new request. In `app.js`, follow
the separate request identities. The older cancellation must not
alter the newer request's trace or enable its controls. Compare the
success, error, and cleanup ownership checks.

### Step 4 - Identify the earliest failing boundary

Try **HTTP 503**, **HTTP 200, HTML body**, **Invalid JSON syntax**,
**Valid JSON, wrong data shape**, and **Valid empty list**. Release the
body for each case that waits. Record the status, whether body reading
started, whether JSON decoding finished, and the page's outcome.

- **503** stops at the status check. Inspect `Retry-After` before
   deciding whether to retry.
- **200 with HTML** passes the status check and fails the media-type
   check. Reading it as JSON would discover the problem too late.
- **Invalid syntax** reaches the body read but not the decoded stage.
   Correct the response format, not the renderer.
- **Wrong shape** reaches the decoded stage and fails validation. A
   valid JSON string in `events` does not satisfy an array contract.
- **Valid empty** passes every check. Show an empty state, not a
   retry error.

Open a second terminal in the course folder and run the following.

```text
npm run test:response-workshop
```

Expect four passing tests. The first test waits for the read stage,
verifies the result is pending, releases the body, and checks the value.
It does not guess how long to sleep. Other tests abort after headers
and check the status, representation, syntax, shape, and empty paths.
Use the [response workshop files](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall/tree/main/labs/week-06-response)
to reproduce the steps.

**Instructor checkpoint.** Ask which stage last completed for an invalid
JSON body and then for a valid JSON body with the wrong structure. Have
students state what evidence would distinguish the two without guessing
from an error's wording.

## 8.12 Two-tab storage workshop - Trace an overwritten save

Open Campus Hub in two tabs. Each tab has its own JavaScript memory,
while both can read the same `localStorage` entry. Imagine that Tab B
copies an empty saved list into a variable. You save Robotics in Tab A,
then save Web Workshop in Tab B using that earlier copy. If Tab B writes
the entire resulting array, Tab A's save disappears. Both clicks ran
successfully. The second write replaced the whole value of a shared key
with a list computed from outdated information.

### Follow one key across two tabs

Figure 6.14 follows the two writes. Initially the workshop key is
absent. Tab B represents that absence as an empty array in memory.
Tab A writes the string `["robotics"]`, and the browser queues a
`storage` notification for Tab B. Tab B can reread the latest saved list
and still hold a separate, older snapshot. Its demonstration button
adds `"web"` to that snapshot and writes `["web"]` as the whole value.
Tab A receives a notification whose old value contains Robotics and
whose new value contains Web Workshop. The old snapshot was a useful
record of the past. It became a problem when code used it as the starting
point for a new write.

<!-- figure:two-tab-storage-flow -->

In a browser profile that permits storage, tabs at the same origin
can share this `localStorage` area. The URL's scheme, host, and port
must agree. The `tab=A` or `tab=B` query parameter gives the page a
label while keeping the same origin. A writer updates its own view after
`setItem()` succeeds. Other documents sharing the storage area receive
the event asynchronously. Their handlers check `event.storageArea`
and `event.key` before doing any work. The workshop records `oldValue`
and `newValue` for evidence, then rereads the current entry because
another update may have occurred by the time the handler runs.

For a new key, `oldValue` is `null`. For a removal through
`removeItem()`, `newValue` is `null` and `key` still names the entry.
A storage-wide `clear()` gives `key === null`. The workshop removes
only its own key so other examples at the origin can keep their data.
Writing the same string again leaves the value unchanged and produces
no new notification. These details help explain what students see in
the event fields. [MDN storage event reference](https://developer.mozilla.org/en-US/docs/Web/API/Window/storage_event)

### Apply the change to a fresh read

The fresh-read button in `labs/week-06-storage-tabs/views.js` uses
the shared list at the moment of the click. The snapshot button passes
the earlier array in place of `readSaved()`.

```javascript
save("web", readSaved(),
  tr ? "Web, güncel listeden kaydedildi." : "Saved Web from a fresh read.");
```

`readSaved()` reads the string and validates the decoded array.
`save()` adds the identifier to that array, removes duplicates with a
`Set`, then serializes the resulting list and writes it. After a
successful write it updates the writer's own display. The event listener
rereads storage and updates its display without writing the same value back.
This arrangement keeps the two paths easy to inspect.

The fresh read preserves both events **in the controlled order of this
lab**, where A's write finishes before B reads. Two tabs can still read
the same value before either writes. The read, modification, and write
form separate steps with no shared transaction around them. For stronger
guarantees, keep independent preferences in separate keys when their
updates are independent, or use transactional storage or a server-side
operation when changes must be coordinated. Separate keys still need a
rule for competing changes to the same preference. [HTML Standard, Web Storage](https://html.spec.whatwg.org/multipage/webstorage.html#introduction)

### Laboratory - Compare two writes and their evidence

From the repository root, run
`node scripts/serve-static.mjs labs/week-06-storage-tabs 8189`.
Keep that terminal running. Open [Tab A](http://localhost:8189/?tab=A)
and [Tab B](http://localhost:8189/?tab=B) in separate tabs in the same
browser profile. Both tabs should show a saved list, their own local
actions, and a panel for events from the other tab.

1. In A, select **Remove workshop data**. In B, wait until the saved list shows `[]`, then select **Capture current list**. The snapshot in B now shows `[]`. Wait for each visible change before starting the next action.
2. In A, select **Save Robotics**. B should display `["robotics"]` in the current view, while the captured snapshot remains `[]`. A updates immediately after its write. A's received-event count stays unchanged during its own action.
3. In B, select **Save Web from snapshot**. Figure 6.15 shows A after the event arrives. Its current list is `["web"]`. Compare `oldValue` and `newValue` to identify the lost entry.
4. Remove workshop data in A, capture the empty list again in B, then save Robotics in A. This time, choose **Save Web from latest read** in B. Figure 6.16 shows both identifiers in A. Compare the new value in A's event with the snapshot, which is still empty in B.
5. Remove the workshop data in A. In B check that `key` still names the workshop entry and `newValue` is `null`. The visible list displays `[]` because the application interprets a missing key as an empty saved list.

<!-- media:storage-tabs-overwritten -->

<!-- media:storage-tabs-fresh -->

**Instructor checkpoint.** Ask students to write the two bases and the
two resulting strings side by side. Then ask what would happen if the
tabs both read the latest value before either wrote. An answer that
identifies the remaining race explains why cross-tab notification and
transactional consistency are different guarantees. The
[two-tab workshop files](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall/tree/main/labs/week-06-storage-tabs)
include the executable example in both languages.

## 8.13 Retry workshop - Respect the server's delay and the user's time

Suppose a student opens Campus Hub and the event service replies
with Hypertext Transfer Protocol (HTTP) status 503 and
`Retry-After: 3`. The response arrived successfully at the browser.
It says the service is temporarily unavailable and suggests waiting
three seconds before a follow-up request. An immediate retry would
send more work to a service that has asked for time. An unbounded
wait could leave the student wondering whether the page is still
working. The client decides whether one more attempt fits the
operation and the time it can spend. [RFC 9110, Retry-After](https://www.rfc-editor.org/rfc/rfc9110.html#section-10.2.3)

### Make the retry decision in order

Figure 6.17 follows one failed response through the policy. The
workshop reads a list with `GET` and considers two temporary
responses, 429 and 503. A 429 reports that the client has sent too
many requests within a period, and it can include `Retry-After`.
For a 404, the demonstration stops and reports the status. Retrying
the same request on that outcome would hide a resource or routing
problem. A booking request that changes server state requires a
separate design. An automatic repeat is appropriate only when the
operation is known to be safe to repeat or the client can determine
that the original request was never applied. [RFC 6585, 429](https://www.rfc-editor.org/rfc/rfc6585.html#section-4)
and [RFC 9110, idempotent methods](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2)

<!-- figure:retry-workshop-gate -->

The workshop's limit of two attempts includes the original request
and at most one retry. It uses a five-second budget across both
attempts and any waiting in between. For calculation, an integer
`Retry-After: 3` means `3 × 1000 = 3000` milliseconds after the
response arrives. An HTTP date can express the same target. If the
value is `Wed, 16 Dec 2026 10:00:05 GMT` and the client clock reads
10:00:02 Greenwich Mean Time (GMT), the computed interval is also
3000 milliseconds. A date in the past contributes zero delay. The
workshop accepts the standard GMT form shown here and treats an
absent or invalid field as having no usable server delay.

The excerpt from `retry-policy.js` makes the comparison visible.
The client uses a 250-millisecond minimum in this demonstration.

```javascript
const serverDelay = retryAfterMs(retryAfter, now) ?? 0;
const delay = Math.max(localDelayMs, serverDelay);
if (delay >= remainingMs) return { action: "budget", delay };
return { action: "wait", delay };
```

The larger of the local delay and valid server delay determines
when the client may retry. If the server asks for 15 seconds,
cutting that value down to five seconds would send the follow-up too
early. Instead, the client explains that the retry cannot fit.
The remaining budget is measured with `performance.now()`. The
date conversion uses `Date.now()` because an HTTP date refers to
a point on the wall clock. Once the delay finishes, the client checks
the same deadline again before starting another request because a
busy browser can run a timer callback late.

### Cancel during the wait

The fetch and the wait both receive the signal from the same
`AbortController`. When a student presses **Cancel run**, the signal
interrupts a pending fetch or rejects the pending retry wait.
The wait helper also clears its timer. The enclosing operation stops
before making another request. Cancellation affects the work still
under the client's control. The first response remains in the
Network log. The two-run comparison in Figures 6.18 and 6.19 shows
exactly which request was sent in each case. [MDN AbortSignal reference](https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal)

### Laboratory - Count requests and explain each stop

From the repository root, run `npm run serve:response-workshop`.
Leave that terminal open and visit
[the local retry workshop](http://127.0.0.1:8086/retry.html).
Open the browser's developer tools with F12 or the browser menu.
Select **Network**, click its filter box, and type `retry-events`.
Clear the request list before each trial so you can count requests for
that run. The local server generates the selected outcome. The
`attempt` query parameter tells the teaching fixture which response
to send.

1. Choose **503 then success** and press **Start**. Inspect the 503 response headers. Expect `Retry-After: 3`, a planned 3000-millisecond wait, then a second GET with status 200. Figure 6.18 shows the validated event after the second response.
2. Run the same case again and press **Cancel run** while the page says it is waiting. Figure 6.19 shows the first GET and the cancellation. Wait at least three seconds and confirm that a second GET never appears for this trial.
3. Choose **429 with a 15-second delay**. Expect one GET and a budget message. The policy preserves the requested delay by declining the retry. Then choose **404 missing events** and confirm that the client stops for a different reason.
4. Choose **503 on both attempts**. The first response has no retry header, so the local delay is 250 milliseconds. The second 503 ends the run at the attempt limit. Count two GET requests in total.

<!-- media:retry-workshop-recovered -->

<!-- media:retry-workshop-canceled -->

**Instructor checkpoint.** Have students predict whether a 4500-millisecond
server delay fits after 700 milliseconds have already elapsed. The
remaining budget is 4300 milliseconds, so they should stop before
scheduling the wait. Ask them to explain why a calculation using
the original five-second budget would lead to the wrong decision.
The [workshop files](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall/tree/main/labs/week-06-response)
include both pages and the tests for delay parsing, cancellation, and
the attempt and time boundaries.

## 8.14 Response ownership workshop - Protect results, errors, and cleanup

Imagine asking Campus Hub for Robotics Night, then immediately asking
for Web Studio. The two requests can finish in either order. Call the
earlier request A and the newer request B. If B finishes first, showing
Web Studio is correct. A's response can still be valid data for A and
outdated for the student's current selection. The view follows the
latest request made for that view. Completion order alone cannot tell
the application which selection the student meant to see.

### Keep request order separate from completion order

Figure 6.20 shows B taking ownership when it starts. A keeps its own
identifier while suspended at `await`. When A eventually resumes, it
compares that captured identifier with the latest identifier. B owns
the view, so A's result is obsolete for this interaction. A background
diagnostic trace can still record the result and explain why the page
did not use it.

<!-- figure:response-ownership-order -->

The same decision applies to failures. If A receives invalid JavaScript
Object Notation (JSON) while B is pending, A's error belongs to A.
Publishing it would tell the student that the newer selection failed
even though B is still in progress. Cleanup also has consequences for
the view. An older `finally` can clear a busy indicator while B's
response body is still being read. The workshop displays both the
pending bodies and the actual `aria-busy` attribute on the results
region so that you can see this disagreement. [MDN try…catch and finally](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/try...catch)
and [MDN aria-busy](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-busy)

### Give shared writes an owner

The workshop's `ownership.js` allocates an identity with
`const request = ++latest` before starting each load. It uses this
comparison for success, error, and the shared part of cleanup. In the
fully guarded mode, the cleanup branch from the source reduces to
the following check.

```javascript
if (request === latest) {
  update({ busy: false });
}
```

The comparison reads the latest identity at the time of the write.
Capturing the comparison into a Boolean before awaiting would preserve
an earlier answer, so repeat the comparison after an asynchronous
step whenever another action could have changed ownership. Apply it
to shared interface state. Each operation can still release its own
private resources, such as its timer or its entries in a pending-work
map. The lab keeps both data requests alive so that you can inspect
late success and late failure. In an application, cancel obsolete
work too when the producer supports cancellation. [MDN AbortController.abort()](https://developer.mozilla.org/en-US/docs/Web/API/AbortController/abort)

### Laboratory - Change the order of two real responses

From the repository root, run `npm run serve:response-workshop`.
Leave the server terminal running and open
[the local ownership workshop](http://127.0.0.1:8086/ownership.html).
The local server sends each response's headers, then holds its body.
The two release buttons each send a separate control request so
you can finish the chosen data response. A represents the earlier
Robotics Night selection. B represents the newer Web Studio selection.

1. Choose **No ownership check** and **Robotics Night**. Select **Start A, then B** and wait for both release buttons. Release B first and wait for **Web Studio**. Then release A. Figure 6.21 shows how **Robotics Night** replaces the newer selection when completion order controls publication.
2. Choose **Protect outcomes only** and start both requests again. Release A while B is held. In Figure 6.22 the trace shows that A's result was ignored, but `aria-busy` is `false` while **Bodies still pending** lists B. Release B to finish the trial. The remaining bug was in shared cleanup.
3. Choose **Protect outcomes and cleanup**. Set A to **Invalid JSON body**, start both requests, then release A first. Figure 6.23 shows A's error and cleanup being ignored. B stays the owner and `aria-busy` stays `true`. Release B. Only then should Web Studio appear and the busy attribute become `false`.
4. Keep full protection, restore **Robotics Night**, and release B before A in a new trial. Compare the final view with trial 1. Web Studio remains visible even after A finishes successfully.

<!-- media:ownership-overwritten -->

<!-- media:ownership-premature -->

<!-- media:ownership-protected -->

**Instructor checkpoint.** Ask which evidence proves that B was still
waiting in trial 2. A quiet result panel is inconclusive. The pending
label shows B, while the trace shows A clearing the busy state and no
completion for B. The automated tests in `ownership.test.mjs` control
the settlement order with two promises and check the full interface
state after each settlement. They can reproduce the bug without sleeps
or unreliable network timing. [Workshop source and run instructions](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall/tree/main/labs/week-06-response)

# 9. Advanced asynchronous engineering

## 9.1 Timeout is a cancellation policy

Modern environments can combine a request signal with a timeout signal, but the
design question remains: who chose the deadline and what should happen next?
A timeout should abort the underlying wait, preserve a distinct diagnostic
reason, and avoid silently launching overlapping retries.

Budget the operation you actually care about. If the product promises
usable data within five seconds, account for headers, body transfer,
and validation before committing state. Clearing a manual timer at the
first `await fetch()` ends that policy too early. A signal cannot preempt
a synchronous loop already occupying the JavaScript thread. Size limits
and a deliberate processing design still matter.

## 9.2 Streams avoid waiting for an entire body

`Response.body` is a `ReadableStream`. A stream lets a consumer process chunks
and supports backpressure so a fast producer does not overwhelm a slower
consumer. Methods such as `json()` buffer and decode the complete body, which is
appropriate for the small Week 6 file. Large media, incremental text, and
streaming protocols require a different design. A streamed JSON array is not
automatically parseable one network chunk at a time because chunk boundaries do
not necessarily match JSON tokens.

The bytes of one character can also straddle chunks. Use a streaming
text decoder such as `TextDecoderStream`, then apply the framing rules
of the protocol. For line-delimited records, keep an unfinished line
for the next chunk. Do not assume each read returns a complete line.

### 9.2.1 Streaming workshop - Turn bytes into complete event records

Suppose Campus Hub can display each event as its information arrives.
The first title, **Web Studio**, is complete. The second title, **Göl
Atölyesi**, has only begun to arrive. The server can send some of its
bytes now and finish the line later. The browser needs two kinds of
memory. The text decoder holds a partial UTF-8 character, while the
application holds decoded text belonging to an incomplete event line.
Keeping those two buffers separate lets the page show Web Studio without
inventing a second record.

#### Find the character boundary and then the record boundary

The lab uses newline-delimited JavaScript Object Notation (NDJSON).
Each line is a complete JSON value followed by a line feed (LF,
`\n`). A parser also accepts a carriage return followed by that line
feed (CRLF, `\r\n`). This workshop expects an event object on every
line, rejects blank lines, and uses `application/x-ndjson` as the
response's media type. The newline defines the record boundary. A single
read can return bytes belonging to part of a line or to several lines.
The server's writes, the transport's packets, the browser's reads, and
the application's records have their own boundaries. [NDJSON specification](https://github.com/ndjson/ndjson-spec/blob/master/README.md)

Figure 6.24 shows the split inside `ö`, encoded as hexadecimal
bytes `C3 B6` in Unicode Transformation Format with eight-bit
code units (UTF-8). The first delivery includes `C3` at the end.
A decoder with `stream: true` retains that unfinished sequence.
It emits `ö` after the next delivery supplies `B6`. Separately,
the application keeps the decoded beginning of the second line,
which ends in `G` at the first pause. When it sees the next `\n`,
it can parse the complete line and validate the event.
[Encoding Standard, TextDecoder](https://encoding.spec.whatwg.org/#interface-textdecoder)

<!-- figure:ndjson-record-boundaries -->

#### Read, decode, frame, validate, and publish

After checking the response status and media type, the lab reads
`response.body` with one stream reader. Each `read()` returns
`{ done, value }`. While `done` is false, `value` contains bytes.
The core loop in `ndjson.js` passes those bytes to the same decoder
and then hands the returned text to the line consumer.

```javascript
while (true) {
  const { done, value } = await reader.read();
  if (done) break;
  bytes += value.byteLength;
  consume(decode(value, true));
}
ended = true;
consume(decode(undefined, false));
```

`consume()` appends new text to the unfinished line, removes each
complete line in turn, and applies `JSON.parse()` to one line at a
time. The parser then checks that the record contains nonempty string
`id` and `title` fields before showing it. It limits an unfinished
or complete line to 4096 UTF-16 code units before the line feed. That
limit bounds the retained line, while a larger production feed would
also need a policy for the number of rows kept on screen.

When the reader reports `done`, the decoder flushes any remaining
state. With the lab's `fatal: true` setting, an incomplete UTF-8
sequence then fails instead of producing a replacement character.
After the flush, any remaining text without a line feed is a framing
failure under the lab's NDJSON contract. The parser only announces a
complete list after both checks succeed. If decoding or parsing fails
before the stream ends, it cancels the reader, then releases its lock.
This leaves one path to cleanup after either success or failure.
[MDN TextDecoder.decode()](https://developer.mozilla.org/en-US/docs/Web/API/TextDecoder/decode)
and [WHATWG Streams Standard](https://streams.spec.whatwg.org/#rs-get-reader)

#### Laboratory - Observe a partial line and an incomplete list

From the repository root, run `npm run serve:response-workshop`.
Leave the server terminal running and open
[the local stream workshop](http://127.0.0.1:8086/stream.html).
The server sends the body in three controlled parts. The button becomes
available when the current part's bytes have been read. Those byte
offsets are a teaching control. The line parser itself works with any
chunk division.

1. Choose **All records end with a newline** and select **Start stream**. In Figure 6.25, Web Studio is already visible. **Decoded text waiting for a newline** shows the start of the second object through `G`. The list is still partial.
2. Select **Send next part**. **Göl Atölyesi** appears with its correct spelling. The previous text buffer is empty now that the second line has ended. Send the final part. Figure 6.26 shows **Music Lab** and the complete-list notice.
3. Repeat with **Final record has no newline**. Send both remaining parts. Figure 6.27 shows only the first two events, even though the pending text contains a complete-looking third JSON object. The page reports a partial list because the stream ended before that line's delimiter.
4. Start a final run and cancel after the first event appears. The first event remains visible with a cancellation notice that describes the list as partial. Compare this user action with the missing delimiter in trial 3.

<!-- media:ndjson-pending -->

<!-- media:ndjson-complete -->

<!-- media:ndjson-unterminated -->

**Instructor checkpoint.** Ask students what it would take to reproduce
the split without relying on the network. The tests pass the same encoded
records to the parser as one large chunk and as one byte per chunk.
Both arrangements must produce the same titles and empty buffer.
They also check that an unterminated final record never reaches the
display. [Workshop source and run instructions](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall/tree/main/labs/week-06-response)

## 9.3 Limit concurrency instead of starting everything

`Promise.all(items.map(loadItem))` starts every mapped operation immediately.
That may overload a service, exhaust browser connections, or create memory
pressure. A concurrency limiter maintains at most `k` active operations. The
algorithm keeps a queue of pending inputs; when one active promise settles, it
starts the next. Choose `k` from evidence and service policy, not from a magical
universal number.

### 9.3.1 Concurrency workshop - Admit the next request when a slot opens

Campus Hub needs four event responses. If it calls
`Promise.all(items.map(loadItem))`, `map()` calls `loadItem` for
every entry before passing its array to `Promise.all()`. Each call
can start a request. `Promise.all()` then observes their results.
It has no setting that tells it to start only the first two. The
workshop lets you see what changes when the application keeps work
in a queue and starts it only when capacity is available.
[MDN Array.map()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/map)
and [MDN Promise.all()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/all)

#### Follow the queue and count the active work

Figure 6.28 models two slots and four jobs, A through D. A and B
start while C and D wait. If B settles first, its slot becomes
available and C starts right away, even while A is still waiting.
A fixed group of two would hold C until both A and B had finished.
The pool instead puts a free slot to work as it becomes available.
Each slot covers a complete load, including the response body and
validation. A successful status header alone cannot release it.

<!-- figure:concurrency-admission -->

The limiter can be written as several async functions, each
responsible for one slot. In `concurrency.js` each worker takes
an index, claims it by incrementing `next`, and awaits that job
before taking another. The claim runs before the first `await`,
so another worker in the same JavaScript execution context sees
the advanced index. Each worker has at most one active load.
Creating at most `limit` workers gives a corresponding upper
bound on active loads. These workers are ordinary async
functions. They yield while their current operations are waiting.

```javascript
const workers = Array.from({ length: Math.min(limit, items.length) }, () => worker());
await Promise.all(workers);
```

This time `Promise.all()` joins the workers. The loop inside each
worker controls when an individual load starts. The pool stores
each outcome at its input index, so the results array remains in
input order while reports appear in settlement order. A rejected
load produces an error outcome and frees its slot, just as a
fulfilled load frees its slot. This suits an event dashboard that
can use the other results when one feed fails.

#### Decide what cancellation means for queued work

When the user cancels, the same abort signal reaches all current
fetches. The worker loop checks the signal before claiming
another index. A started job can be marked **Canceled**. An
unclaimed job is marked **Not started** because the lab never
sent its request. This distinction makes the Network log and the
interface agree. A concurrency limit bounds how many jobs are
active together. A rate limit bounds how many starts occur in
a time window. A pool of two can still begin many requests
in one second if they settle quickly. [MDN AbortController.abort()](https://developer.mozilla.org/en-US/docs/Web/API/AbortController/abort)

#### Laboratory - Change a slot's occupant and keep results in order

From the repository root, run `npm run serve:response-workshop`.
Keep the terminal running and open the
[local concurrency workshop](http://127.0.0.1:8086/concurrency.html).
The server holds each data response body until you release it.
The **Active now** count includes loads waiting for those bodies.
You can filter **Network** by `/api/events` to count the data
requests. Each release also sends a separate control request
to `/api/release`.

1. Select **Two at a time**, check **Give B invalid JSON**, and start the batch. Figure 6.29 shows A and B active at the same time. C and D are queued and their release buttons stay disabled. Wait for A and B's release buttons before continuing.
2. Select **Release B**. When C's release button becomes available, compare the view with Figure 6.30. B failed during decoding, C started, and A is still active. The active count is still two. D remains queued.
3. Release C, then wait for D's button. Release A and wait for its result before releasing D. Figure 6.31 shows **B → C → A → D** in settlement order, and the table still reads A, B, C, D from top to bottom. The peak is two.
4. Start a fresh batch with the same limit and cancel while A and B are held. C and D should be marked **Not started**. Then compare with **All four at once**. With the bodies held, the peak reaches four. Cancel that run to close the pending data requests.

<!-- media:concurrency-queued -->

<!-- media:concurrency-replaced -->

<!-- media:concurrency-settled -->

**Instructor checkpoint.** Ask students to predict which job starts
after C settles while A remains active. They should identify D and
explain why the pool does not need to wait for A. The tests in
`concurrency.test.mjs` control the promises directly. They verify
that the peak stays within the limit, a rejection frees a slot,
results keep their original positions, and queued jobs never start
after cancellation. [Workshop source and run instructions](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall/tree/main/labs/week-06-response)

## 9.4 Async iteration represents a sequence over time

An async iterable produces promises for successive iteration results. `for
await...of` is useful for paginated or streamed values, but it awaits each
iteration in sequence. It does not make an ordinary array loop concurrent.

### 9.4.1 Pagination workshop - Fetch the next page on demand

The Campus Hub preview needs three events. The server returns at
most two per response, so the browser reads the first page and
then the second. It shows **Web Studio**, **Robotics Night**, and
**Music Lab**. The second page also contains **Design Lab**.
That event has already crossed the network, but the preview can
stop once it has three records. **Data Clinic**, on the third page,
requires a new request. This is the difference between fetching a
page and consuming individual events from it.

#### Follow the continuation value

Each response in the workshop carries an `events` array and a
`nextCursor` value. The first request omits the `cursor` query
parameter. After processing a page, the client sends the exact
continuation value to ask for the next one. The value is opaque to
the client. It can include characters such as `/` and `+`, as in
the fixture's `m2/X+` token. `URLSearchParams.set()` encodes
those characters in the query and the server reads the original
value. When `nextCursor` is `null`, the current page is the last.
An empty `events` array with a valid next cursor can still be
followed by another page.

Figure 6.32 traces the two requests of the three-event preview.
The continuation value is known when the second page arrives.
The loop can nevertheless finish before the generator needs that
value for another request.

<!-- figure:pagination-demand -->

#### Let the loop ask for one event at a time

`iterateEvents()`, defined with `async function*` in
`pagination.js`, returns an async generator. Creating the
generator leaves its body suspended until the consumer requests a
value. The `for await...of` loop calls the iterator's `next()`
method and awaits the resulting promise. The generator awaits the
page, validates its shape, and yields records one at a time. Its
local variables retain the current page and position between calls.
Only after the consumer asks past the final event in that page does
the generator use the next cursor to fetch more data.
[MDN for await...of](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/for-await...of)

The preview uses the same consumption loop as the complete list.
The visible limit is the value of `take`. The JavaScript excerpt
below omits only the creation and insertion of the list item.

```javascript
const pages = iterateEvents((cursor, signal) =>
  loadPage(cursor, signal, fixture), { report });
for await (const event of pages) {
  // Display event.title.
  shown += 1;
  if (shown === take) break;
}
```

When the loop exits through `break`, it calls the iterator's
`return()` and awaits cleanup. The generator's `finally` block
then records **Iterator closed**. This loop stops between delivered
events. If another application needs to interrupt a request that is
already being awaited, it can pass an abort signal to that request.
[MDN AsyncGenerator.return()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncGenerator/return)

#### Bound a faulty continuation chain

The generator checks each validated page for nonempty event
identifiers and titles and a continuation value of the expected
type. It remembers cursors that have already been requested.
If a page sends a repeated cursor, the generator reports an
error when the consumer asks to continue. A separate limit of
20 requests bounds this tutorial even when a faulty server keeps
returning new cursors. The page holds previously displayed events
and labels them partial on failure. The request trace shows
which requests actually ran.

#### Laboratory - Compare early exit, exhaustion, and a repeated cursor

From the repository root, run `npm run serve:response-workshop`.
Keep the terminal running and open the
[local pagination workshop](http://127.0.0.1:8086/pagination.html).
In the browser's Network panel, filter by `event-pages` and clear
the requests before each trial.

1. Select **First three events** and **Normal cursors**, then choose **Read events**. Figure 6.33 shows three displayed events, two page requests, and **Iterator closed**. The second response brought two events, so only the first event from that page was needed.
2. Select **All events** and keep **Normal cursors**. In Figure 6.34, three requests supply five events. The third response reports `nextCursor: null` and the loop finishes by exhausting the iterator.
3. Keep **All events** and select **Repeated cursor on page two**. Figure 6.35 shows four validated events with a partial-list notice. The second response's continuation matches the cursor used to retrieve it. The request count stays at two because the generator checks the repeated value before fetching it again.

<!-- media:pagination-stopped -->

<!-- media:pagination-complete -->

<!-- media:pagination-repeated -->

**Instructor checkpoint.** Ask why the three-event preview transfers
four records in two responses while displaying three. Students can
inspect the second response in Network and point to Design Lab in
the body. Then ask them to call `next()` three times on a fresh
iterator with a controlled page loader, close it with `return()`,
and assert that the loader was called twice. The
[workshop files and tests](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall/tree/main/labs/week-06-response)
demonstrate that sequence without relying on request timing.

## 9.5 Cache semantics remain HTTP semantics

Suppose two Campus Hub views ask for the same event list a few seconds
apart. If the browser can reuse the first response, the second view can
show the events without sending another request. The browser's Hypertext
Transfer Protocol (HTTP) cache stores eligible responses and decides when
to reuse them. Use the response's `Cache-Control` field to see what the
server permits. The application can also choose a cache mode for a
particular call to `fetch()`.

An address that changes on every call, for example by adding
`?timestamp=${Date.now()}`, gives the browser a different cache key each
time. Keep the address stable when you want to reuse or validate the
response for that resource. Service-worker caches and the Web Storage
examples in this chapter have their own storage rules.

### 9.5.1 HTTP cache workshop - reuse, verify, replace

The workshop begins with **Web Studio** in room A. The first successful
event request gives the browser the room, an entity tag (`ETag`) of
`"campus-r1"`, and the response directive `private, max-age=300` in
`Cache-Control`. Here `private` allows storage in a private cache such
as the browser's and disallows storage in a shared cache. The age
limit is in seconds. While this response is younger than 300 seconds
and remains stored, the ordinary read can use it immediately. HTTP
calls that saved response *fresh*. Freshness expresses permission to
reuse the response without checking. The event can move rooms during
that interval. When the freshness lifetime ends, the browser can still
retain the bytes and their tag for validation.
[HTTP Caching, freshness and validation](https://www.rfc-editor.org/rfc/rfc9111.html#section-4.2).

Figure 6.36 traces three paths from a read to the result shown in the
page. When you request revalidation, the browser can send the stored
tag in `If-None-Match`. That header asks the server whether the current
representation still matches the browser's copy. A matching tag yields
`304 Not Modified` without a message body. Fetch updates the stored
response's metadata from the check and delivers the cached success
response, including its body. Here `response.status` is `200` and
`response.json()` can still read the room. When the tag differs, the
server replies with a new `200`, a new tag, and the new room. That
response can replace the cached copy.
[HTTP Semantics, 304 Not Modified](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.4.5).
[Fetch Standard, HTTP-network-or-cache fetch](https://fetch.spec.whatwg.org/#http-network-or-cache-fetch).

<!-- figure:http-cache-workshop -->

In `cache-app.js`, each trial creates an event address with a unique
`run` value. The two read buttons keep this address fixed throughout
the trial and change only the cache mode. Read the central lines in
the `readEvent()` function.

```javascript
const previousGets = eventGets;
const reply = await fetch(eventsUrl, { cache });
if (!reply.ok) throw new Error(`Event request failed (${reply.status})`);
const event = await reply.json();
const observation = await observeServer();
```

Here `cache` is `"default"` for an ordinary read and `"no-cache"`
for an explicit revalidation. The browser supplies any conditional
request headers it needs. With an eligible fresh response, `default`
can reuse it. With an older response and a usable validator, the
browser can revalidate it. The `no-cache` mode asks for a check even
while the copy is fresh. If there is no usable copy to validate,
the browser makes an ordinary request. For an operation that must
bypass the HTTP cache and avoid updating it, Fetch provides
`"no-store"`. Response directives named `no-cache` and `no-store`
express server policy, while these Fetch options direct the behavior
of this call. [MDN, Request.cache](https://developer.mozilla.org/en-US/docs/Web/API/Request/cache).

The page compares two observations. The left card reads the status,
tag, and room from the response provided to JavaScript. The right
card reads the server's event-request count and most recent event
request through a separate observation endpoint. That observation
response uses `Cache-Control` with `no-store`, so the page can see the
current count. When the count stays the same, the last server status
still describes the previous transfer. Figures 6.37–6.39 show the
output of this code along the three paths.

**Laboratory.** Open a terminal in the coursework folder that contains
`package.json`, run `npm run serve:response-workshop`, and leave that
terminal running. Open the [local cache workshop](http://127.0.0.1:8086/cache.html).
The handout and code are in [the response workshop folder](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall/tree/main/labs/week-06-response).
If using Chrome or Edge Developer Tools, open **Network**, leave
**Disable cache** unchecked, and filter by `cache-events`. Complete
the reuse steps within five minutes of the response or validation.

1. Click **Read event**. Record room A and `"campus-r1"` on the left.
   The server card should show one event GET and a last status of `200`.
2. Click **Read event** again. Compare both cards with Figure 6.37.
   The left still shows `200`, while the right still counts one GET.
   That unchanged count is the evidence that this read used the cache.
3. Click **Revalidate now**. In Figure 6.38 the count reaches two,
   the server records `If-None-Match` with the first tag and a
   `304`, and Fetch still gives the code a successful response for
   room A. If you inspected Network, compare its transfer information
   with the status printed by JavaScript.
4. Click **Publish room B**, then click **Read event**. The server
   publishes B through a separate address. The left card can still show
   A because the saved event response is fresh. The server shows B and
   the GET count stays at two. Notice which card describes each copy.
5. Click **Revalidate now**. Figure 6.39 shows the third GET carrying
   the old tag. The server returns `200` with a new tag and room B.
   Click **Read event** again and check that B remains visible with
   the count still at three. **New trial** gives you a fresh address
   and resets the experiment.

<!-- media:cache-fresh -->

<!-- media:cache-validated -->

<!-- media:cache-updated -->

For a lab submission, record the five observations as pairs of
server GET count and displayed room. The expected sequence is
`(1, A), (1, A), (2, A), (2, A), (3, B)`. The third row's server
status is `304`. The fourth row retains that status from the previous
request. Ask a partner to identify the latest retrieval in which
the server sent representation bytes. In the last row the old and
new tags differ and the server supplies the new body. If the count
rises on both ordinary reads, confirm that **Disable cache** is
unchecked, the server has stayed running, and you have used the
same trial within its freshness window.

## 9.6 Measure asynchronous work on a timeline

A Campus Hub event takes about seven tenths of a second to appear.
During that interval, can the page respond to a click? It depends on
where the time went. While the application awaits a server response,
the browser's main thread can run other tasks. When a JavaScript loop
occupies that thread, input callbacks and rendering work may have to
wait. An elapsed time tells us how long the result took. A timeline
helps explain what happened while we waited.

### 9.6.1 Performance workshop - waiting and blocking

The workshop prepares the same event, **Web Studio, room B**, three
ways. The first asks the local server to wait about 700 milliseconds
(ms) before returning the event. The second uses one bounded loop to
simulate 630 ms of work on the main thread. The third divides the
simulation into 21 slices of 30 ms. Between slices the code awaits a
promise that a timer resolves in a later task. This creates
opportunities for other work, though the browser decides which task
to run and when to render. A loop that awaits `Promise.resolve()`
at every step resumes through microtasks and can keep the same
microtask checkpoint busy. Use a genuine task boundary when the
goal is to give input and rendering a chance to run.
[HTML Standard, event loops](https://html.spec.whatwg.org/multipage/webappapis.html#event-loops).

Figure 6.40 compares the three timelines. At the start of each trial,
the application schedules the same 100 ms timer as a *probe*. Its
delay is the time before the callback becomes eligible. The browser
can run the callback once a suitable task can execute. In the
continuous trial, the long task keeps the probe waiting until after
the result is prepared. In the sliced trial the probe can run
between slices, even if the result takes longer overall. The
probe shows how promptly this timer callback gets its turn.
Measuring real input and the next paint requires a trace of the
actual interaction. Chrome flags main-thread tasks that exceed 50 ms
as long tasks. Shorter slices give the browser more opportunities
to respond. Device speed and other work can still affect the result.
[web.dev, Optimize long tasks](https://web.dev/articles/optimize-long-tasks).

<!-- figure:timing-workshop -->

The browser records the start, the probe callback, and the moment
when the event has been written into the Document Object Model
(DOM). The calls to `performance.mark()` in `timing-app.js`
record these three milestones. The measure gives the interval from
start to ready. Here `run` holds the trial name and `startName` and
`readyName` hold its two mark names. Figure 6.41 shows the numbers
produced by the continuous trial.

```javascript
const start = performance.mark(startName);
const probeTime = new Promise(resolve => {
  timer = setTimeout(() => resolve(performance.mark(probeName).startTime), 100);
});

const event = await readEvent(mode);
eventTitle.textContent = event.title;
eventRoom.textContent = event.room;
performance.mark(readyName);
const interval = performance.measure(run, startName, readyName);
```

`interval.duration` is measured in milliseconds. The probe value
is the callback mark's `startTime` minus `start.startTime`, so both
numbers use the same starting point. The page rounds them for display.
The performance clock measures elapsed time independently of
wall-clock corrections, which makes it appropriate for this
comparison. The ready mark follows the browser-side DOM update.
It precedes any paint of that update and excludes the time the
original click may have spent waiting in the input queue. Name
your marks after the boundaries you actually recorded.
[W3C User Timing](https://www.w3.org/TR/user-timing/).
[W3C High Resolution Time, monotonic clock](https://www.w3.org/TR/hr-time-3/#sec-monotonic-clock).

**Laboratory.** Open a terminal in the coursework folder that
contains `package.json`. Run `npm run serve:response-workshop` and
keep the terminal open. In Chrome, open
[the local timing workshop](http://127.0.0.1:8086/timing.html).
The files and handout are in
[the response workshop folder](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall/tree/main/labs/week-06-response).
Keep the tab visible and use the same throttling settings across
trials.

1. Click **Run one long task**. When the control becomes available
   again, compare **Time to prepare result** and **100 ms timer
   actually ran at**. In Figure 6.41 the timer runs around the time
   the result is ready, hundreds of milliseconds after it became
   eligible. No event request is needed because this mode has the event
   in memory.
2. Click **Wait for the server**, then **Run short slices**. The
   probe should run well before the result in both trials. In
   Figure 6.42 the server wait and sliced work take roughly as
   long as the continuous loop, yet the timer runs much sooner.
   Record your own timings, which will vary with the browser,
   device, and other running work.
3. Open Chrome Developer Tools with `F12` on Windows or
   `Command+Option+I` on macOS. Select **Performance**. Click
   **Record**, run the three trials again, and click **Stop**.
   Use the recording overview to select one trial at a time.
   In **Timings**, locate the `campus-network`, `campus-continuous`,
   and `campus-sliced` measures. Expand the track if its entries
   are collapsed. The start, ready, and probe marks let you align
   each operation with the browser activity below it.
4. In the **Network** track select `timing-event` and inspect its
   request timing. A wide waiting segment, short transfer, and little
   activity in **Main** during the delay point toward the simulated
   server wait. Zoom in on `campus-continuous` and identify the
   long task in **Main**. Then inspect `campus-sliced` and find the
   shorter tasks and intervening gaps. In the separate **Network**
   panel you can also select `timing-event` and open its **Timing**
   tab to inspect the request alone.
   [Chrome DevTools Performance reference](https://developer.chrome.com/docs/devtools/performance/reference).
5. Repeat the runs and explain any differences. Keep one set of
   measurements and one trace showing the bottleneck. If your
   probe fires late during the network trial, verify that the tab
   is in the foreground. Check **Main** near the expected probe
   time to see whether other work ran there.

<!-- media:timing-blocked -->

<!-- media:timing-comparison -->

**Expected evidence.** The network trial has a request spanning most
of the measured interval and a probe before the ready mark. The
continuous trial has a long main-thread task spanning the intended
probe time, with the probe just after the ready mark. The sliced
trial has several smaller main-thread tasks and a probe between
them. Compare those relationships across runs. If a revision cuts
the probe's delay but slightly increases total duration, you can
reason about responsiveness and completion time as two separate
outcomes. Compare a representative set of runs and inspect slow
runs separately, since an average can hide occasional long tasks.

## 9.7 Test time, failure, and ordering as controlled inputs

An asynchronous test can give the application a result while another
result is still pending. That makes it possible to inspect what users
see in between. If a test waits for everything to finish and checks
only the final page, it can miss a long stretch when information was
available but the page still showed a spinner. Test the order,
individual failures, and the visible states that matter to the
visitor. Once a test exposes a defect, keep that sequence as a
*regression test* so future edits run the same check.
[MIT OpenCourseWare, Testing](https://ocw.mit.edu/ans7870/6/6.005/s16/classes/03-testing/).

### 9.7.1 Controlled completion workshop - test intermediate states

Campus Hub shows the name of an event and may add a practical note
about the room. Here the event is required. The room notice depends
on it for context. Both sources start together, and either source can
finish first. Once the event is available, show its name immediately.
If its notice is still pending, show that the notice is loading. If
the notice fails, leave the event in place and show a message about
the notice. When the event itself fails, show the event error and keep
any notice hidden.

Figure 6.43 follows two orders from left to right. The cell after the
first completion is a checkpoint. In the event-first case, the visitor
sees **Web Studio** before the notice settles. In the notice-first
case, the input can contain a successful notice while the view still
waits for the event. A test that checks only a final successful event
cannot distinguish when it appeared. If the product contract gives
each source a different role, test those roles at the first completion
as well as at the end.

<!-- figure:panel-order -->

The panel accepts the functions `loadEvent` and `loadNotice` as inputs.
Passing those functions into the panel is *dependency injection*.
In an application the supplied functions might call Fetch, inspect
the Hypertext Transfer Protocol (HTTP) status, and decode a response.
In this workshop the supplied functions return promises the test
controls. `Promise.withResolvers()` gives each test a new promise
and the functions `resolve` and `reject` that belong to it. A plain
value passed to `resolve` fulfills the promise. Calling `reject`
with an error rejects it. The handler runs asynchronously after
settlement. Create fresh promises for each trial and attach the
panel's handlers before triggering a failure.
[ECMAScript, Promise.withResolvers](https://tc39.es/ecma262/#sec-promise.withresolvers).

Read the following checkpoint from `panel.test.mjs`. The `arrange()`
function creates both promises, starts the panel, and saves the
published snapshots. The test resolves the event's promise.
`eventDone` belongs to the panel. It completes after the panel has
read the event and published the new view.

```javascript
trial.event.resolve(title);
await trial.eventDone;
assert.deepEqual(trial.snapshots.at(-1), {
  event: { status: "ready", text: title },
  notice: { status: "pending" },
});
```

At the assertion, the test has done nothing to the notice promise.
It is still pending, even on a fast machine. `assert.deepEqual()`
checks both nested states and the event text. The browser workshop
uses the same `panel.js` logic. Figures 6.44–6.46 show its visible
checkpoints. In the automated test, await `eventDone` or
`noticeDone` before checking the corresponding update. Returning
or awaiting the test's work lets the Node.js test runner observe
assertion failures that occur after the asynchronous step.
[Node.js test runner](https://nodejs.org/api/test.html).

If a developer combines the two sources with `Promise.all()` and
publishes only the resulting array, the early-ready checkpoint fails.
The array can be produced only after both inputs fulfill. Rejecting
the optional promise also rejects the combined promise. Waiting for
`Promise.allSettled()` gives access to both outcomes and still holds
the combined result until both inputs finish. This interface needs
separate updates. It uses `Promise.all()` in the test page only to
enable a new trial once both handlers have finished publishing.

**Laboratory.** From the coursework folder that contains `package.json`,
run `npm run serve:response-workshop`. Leave that terminal running
and open [the local testing workshop](http://127.0.0.1:8086/panel.html).
The code and directions are in
[the response workshop folder](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall/tree/main/labs/week-06-response).
The local server delivers the files. The two simulated sources run
entirely in the page and issue no API requests.

1. Click **Start a trial**. In **Controlled inputs**, both sources
   should be pending. The visitor view waits for the event and
   hides the notice. Click **Deliver event** and stop there.
   Figure 6.44 shows the checkpoint. The event title is visible
   even though the notice is still loading.
2. Click **Fail notice**. Compare with Figure 6.45. Both inputs
   have settled, but only the notice has an error. **Web Studio**
   stays on the page. The last two entries in the trace show how
   the visitor view changed after each outcome.
3. Start a new trial and click **Deliver notice** before touching
   the event buttons. Figure 6.46 shows the notice fulfilled on
   the input side and hidden on the visitor side. Click
   **Deliver event**. Now both the event and the notice appear.
4. Repeat the notice-first trial, then click **Fail event**.
   Expect the event error and a hidden notice. For one more
   variation, start again, fail the notice first, then deliver
   the event. The notice error becomes visible alongside the
   event when the event arrives.
5. Open a second terminal in the same coursework folder. Run
   `node --test labs/week-06-response/panel.test.mjs`. The
   focused run reports four tests, four passes, and zero
   failures. Find the test that checks the exact intermediate
   state from step 1. Point to the assertion and the later line
   that settles the notice promise.

<!-- media:panel-event-first -->

<!-- media:panel-notice-failed -->

<!-- media:panel-notice-first -->

**Expected evidence.** Submit a trace for the event-first failure
scenario and the notice-first success scenario. For the first,
the visible states are waiting, event ready with notice loading,
and event ready with the notice error. For the second, the view
still shows waiting after the notice finishes, then displays
both pieces when the event arrives. The two middle states show
why the tests must wait for one specific update and inspect the
view before releasing the second promise.

**Choose the test boundary.** A controlled promise isolates the
application's interpretation of a result. A retry policy test can
similarly inject a delay function and record the requested delay
instead of sleeping for it. Check actual response headers, body
reading, and cancellation with a local HTTP fixture like the
earlier response workshop. Add a real browser test for user
actions, focus, and visible states. In that test, wait for an
observable state or event and use a bounded test timeout to
detect a hang. A fixed sleep guesses when the browser will be
ready. A controlled input or an observable completion gives the
assertion a reason to run.
[Playwright, test isolation and web-first assertions](https://playwright.dev/docs/best-practices#use-web-first-assertions).

---

# 10. Debugging clinic

**Table 6.7 - Symptoms, likely meanings, and first evidence**

| Symptom | Likely meaning | First evidence |
|---|---|---|
| `await is only valid...` | code is outside an async function or module context | script tag and enclosing function |
| `Unexpected token < in JSON` | HTML was decoded as JSON | status, `Content-Type`, response preview |
| fetch fulfilled for 404 | status was never checked | `response.status` and `response.ok` |
| spinner never stops | cleanup path was skipped or promise never settles | pause, call stack, pending Network row |
| older search replaces newer | stale-response race | request start/finish timeline and identifiers |
| `AbortError` shown as outage | expected cancellation was misclassified | signal state and error name/reason |
| CORS message in Console | server did not grant readable cross-origin access | origins, preflight, response headers |
| `no-cors` response has status 0 | response is opaque by design | `response.type` |
| saved data becomes `[object Object]` | value was stored without JSON serialization | Application panel storage value |
| storage works in one tab only | own-tab update or event-key logic is wrong | storage event listener and key |
| page remains unresponsive | long synchronous work or microtask starvation | Performance panel long task |

Debug from evidence outward. A Console message alone may combine several causes;
correlate it with Network, Sources, Application, and Performance.

---

## 10.1 Response diagnosis workshop - follow the final address

Imagine a student reports that the Campus Hub event list vanished.
They show you a request with status `200`. That status tells you the
server handled a request successfully at the HTTP level. You still
need to identify the response the event reader received. Table 6.7
suggests where to start when the Console shows a JSON error.
Read the requested address, status, and response headers. Then
inspect the response at the final address and compare its contents
with what the event reader expects.

Figure 6.47 traces two ways to receive HTML in this workshop. In the
first, the application asks for the event list. The server sends
`302 Found` with `Location` set to `/clinic-sign-in`. Fetch follows the
redirect using its default redirect mode. The local demonstration
destination sends an HTML page with status `200`. Fetch presents the
final response to the program. Its `redirected` flag is true, and
`response.url` gives the final address. The browser stays on the
workshop page because the redirect occurred inside a Fetch request.
[RFC 9110, 302 Found](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.4.3).
[MDN, Response.redirected](https://developer.mozilla.org/en-US/docs/Web/API/Response/redirected).

In the second path, the event address itself returns a generic
navigation view with status `200`. The final address stays the same.
This simulates a site whose page fallback handled an address meant
for an application programming interface (API). Both paths reach
the same media-type check. The redirect chain tells you which route
to investigate. For the redirect, inspect why the API request was
sent to a page destination. For the fallback, inspect which handler
served the original API path. In the lab, both HTML responses come
from the same local teaching server.

<!-- figure:clinic-response-paths -->

The request header `Accept: application/json` says which representation
the client wants. Inspect the response's `Content-Type` to see what the
server actually sent. In the reader, `response.ok` checks for a
successful HTTP status. The media-type check then limits this
particular endpoint to `application/json`. The response can include
a parameter such as `charset=utf-8`. The check compares the type
before the semicolon. Other APIs may define different media types.
Match the check to the endpoint's contract.
[Fetch Standard, Response](https://fetch.spec.whatwg.org/#response-class).

Read this excerpt from `lifecycle.js`, the same reader used earlier
in the chapter. The workshop captures response metadata before using
the two guards. Figures 6.48–6.51 show the program's observations
from test requests to the local server.

```javascript
const contentType = response.headers.get("Content-Type");
// The workshop records the status, final address, and redirect flag here.
if (!response.ok) throw new ResponseProblem("http", String(response.status));
const mediaType = (contentType ?? "").split(";")[0].trim().toLowerCase();
if (mediaType !== "application/json") {
  throw new ResponseProblem("media", mediaType || "(none)");
}
```

When both guards pass, `response.json()` reads the body and parses
its JavaScript Object Notation (JSON). A syntax error at this point
means those bytes failed JSON parsing. A *contract error* happens
later. The decoded value can be perfectly valid JSON yet have the
wrong field names or value types. This reader requires an `events`
array and a nonempty string `id` and `title` for each event. An
object with a `name` field where the reader expects `title` fails
that check. An empty `events` array satisfies the contract and leads
to an empty result. These cases require different messages and
different repairs. [MDN, Response.json()](https://developer.mozilla.org/en-US/docs/Web/API/Response/json).

**Laboratory.** Open a terminal in the coursework folder that contains
`package.json` and run `npm run serve:response-workshop`. Leave the
terminal open. In Chrome or Edge, open
[the local response diagnosis workshop](http://127.0.0.1:8086/clinic.html).
The materials are in
[the response workshop folder](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall/tree/main/labs/week-06-response).
Open Developer Tools, select **Network**, and type `clinic-` in
the filter box. Use **Clear** between runs for one request history at
a time. Select a request and use **Headers** to inspect its status
and fields. Open **Response** to read the body. The page's
**Observed response** panel shows the same request's evidence as
seen by JavaScript. [Chrome DevTools, Network reference](https://developer.chrome.com/docs/devtools/network/reference).

1. Run **Event list** as a baseline. Find the request in Network.
   The reader displays **Web Studio**. Compare the request's
   `Accept` header with the response's `Content-Type`. The
   requested and final paths agree and JSON decoding completes.
2. Run **Redirect to HTML**. Keep both Network rows visible.
   Select the first row, find `302` and `Location` in **Headers**,
   then select the sign-in row. Inspect its `200` status and HTML
   body. Compare the final path and **Redirect followed** value
   with Figure 6.48. The reader stops before decoding JSON.
3. Run **HTML at the original address**. In Figure 6.49 the media
   type and final `200` match the previous scenario. Check
   that the original path served the HTML and a single request
   appears in Network. Explain why the evidence points to a
   different server handler.
4. Run **Missing event route**, then **JSON with the wrong fields**.
   The first stops at `404`, even though the error body is
   JSON. For the second, status and media type pass, and the
   JSON decoder completes. Use the raw response body to locate
   the `name` field. Figure 6.50 shows a contract error after
   successful decoding.
5. Run **Valid empty list**. The page recovers from the previous
   error and reports a valid empty list. Confirm in Figure 6.51
   that decoding completed. Select **Event list** again and
   verify that the title appears. In another terminal in the
   coursework root, run `node --test labs/week-06-response/clinic.test.mjs`
   to verify the response checks. Expect four passing tests.

<!-- media:clinic-redirect -->

<!-- media:clinic-fallback -->

<!-- media:clinic-shape -->

<!-- media:clinic-empty -->

**Expected evidence.** Record the original and final paths, the
final status, the media type, and the first failed check for each
case. The two HTML cases stop at the media-type check. The
redirected case includes an extra `302` response and a final sign-in
path. The direct HTML case has one request at the original path.
The missing route stops at the status check, and the wrong field
case stops at the contract check after decoding. The populated
and empty lists pass all checks. When your report names a cause,
point to one observed fact that distinguishes it from a case
with the same final status.

## Foundations clinic 6 - Distinguish waiting, a missing resource, and recovery

Select **Try a missing file**. Inspect the 404 response in Network, then select **Reload data** without reopening the document. The Fetch API normally resolves to a response for an HTTP error status. Here the explicit `response.ok` check identifies that the file was not found. A connection or parsing failure reaches the catch path instead. A zero-match result is neither of these failures.

The code creates an `AbortController` whenever a new load begins. It stops waiting for the old request and also checks that the response still belongs to the current controller before updating the interface. The identity check protects against stale completion after another request took ownership. When teaching this, use Network throttling to make the waiting message observable. A quick response may make that message too brief to see, so do not treat its absence from one screenshot as evidence that loading state does not exist.

Run this checkpoint in the [Foundations clinic](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall/tree/main/labs/foundations-clinic). Figures C.1 and C.3 in the clinic appendix show the relevant browser evidence.

# 11. Exercises

1. Predict the output order of the first ordering trace and justify every move.
2. Explain why `setTimeout(callback, 0)` cannot interrupt the current function.
3. Give one example of microtask starvation and its visible effect.
4. Distinguish browser parallel work from parallel execution of application
   JavaScript on the main thread.
5. Draw the three promise states and permitted transitions.
6. Explain the difference between a fulfilled promise and a resolved promise.
7. Repair a promise chain whose block callback calls `response.json()` without
   returning it.
8. Explain how a catch handler can accidentally convert rejection to fulfillment.
9. State what `finally` receives and what outcome normally continues afterward.
10. Choose among `all`, `allSettled`, `any`, and `race` for four stated goals.
11. Rewrite a two-step promise chain with `async`/`await` and `try`/`catch`.
12. Explain what pauses at an `await` expression and what does not.
13. Calculate the approximate sequential and concurrent duration of independent
    700 ms and 900 ms requests, ignoring overhead.
14. Identify one valid and one risky use of top-level `await`.
15. Explain why `fetch` normally fulfills for HTTP 404.
16. Write a reusable `checkStatus(response)` function that preserves the status.
17. Explain why checking `Content-Type` improves a JSON error message.
18. Name five JavaScript values or structures that JSON does not preserve
    directly.
19. Validate that an API value is an array of objects with string `id` fields.
20. Construct `/api/events?category=arts&limit=10` with `URL` APIs.
21. Classify an offline error, HTTP 503, malformed JSON, and a missing `title`.
22. Design messages for empty and error states that do not confuse the two.
23. Explain why aborting a POST does not prove that the server did nothing.
24. Trace the A-then-B race and show where an identifier check belongs.
25. Calculate raw exponential delays for base 300 ms, attempts 0-4, and cap
    2000 ms.
26. Explain why jitter helps a recovering service.
27. Decide whether an automatic retry is appropriate for GET event data and for
    POST payment creation.
28. Compare same-origin access with cross-origin access allowed by CORS.
29. Explain what a CORS preflight asks and what it must not do.
30. Explain why `mode: "no-cors"` does not repair a JSON reader.
31. State the CORS requirements for a credentialed cross-origin response.
32. Choose memory, session storage, local storage, or IndexedDB for four example
    requirements.
33. Write defensive code that reads a JSON array of strings from local storage.
34. Explain why local storage cannot prove that a user reserved an event.
35. Describe when a `storage` event fires and which document does not receive it.
36. Explain why repeated large Web Storage operations can harm responsiveness.
37. Design a state object for loading, empty, error, ready, and stale data.
38. Diagnose `Unexpected token <` by listing the Developer Tools evidence to
    collect before editing code.
39. Explain why a streamed response cannot assume one chunk equals one JSON item.
40. Design the complete failure and cancellation policy for Campus Hub refresh.
41. Explain what an `unhandledrejection` event proves and what it does not repair.
42. Compare `Promise.any` rejection with `Promise.race` rejection.
43. Demonstrate `bodyUsed` and place `clone()` at the only safe point.
44. Combine view-lifetime and timeout cancellation while preserving the reason.
45. Design accessible loading, success, empty, and error announcements without
    moving focus unnecessarily.
46. Decide whether a cross-origin JSON `POST` with `Authorization` needs
    preflight and list the evidence to inspect.
47. Explain why a response header visible in Network may be unreadable in code.
48. Handle `QuotaExceededError` without losing the current in-memory choice or
    falsely claiming that it was saved.
49. Explain why `navigator.storage.estimate()` is approximate.
50. Design a deterministic test that resolves request B before request A and
    proves that A cannot replace the newer result.
51. In the workshop, the data request has status 200 and the body is paused.
    Which promise has fulfilled? What else must be true before rendering?
52. Explain the difference between the release request's 204, a valid empty
    event list, and a 200 response with invalid JSON.
53. After successful headers, the user cancels while `json()` is pending.
    What outcome should the page display? Why is it not a syntax error?
54. Design a test that starts A, receives its headers, replaces it with B,
    and proves neither old cleanup nor old failure changes B.
55. Tab B captures an empty preference list. Tab A then stores
    `["robotics"]`. B saves Web from its earlier copy. Predict what A
    sees in `oldValue`, `newValue`, and its event list.
56. Two tabs both read an empty list, then each writes an array containing
    its own different event. Explain why reading immediately before a
    write helps in one order and fails to guarantee both saves.
57. A tab removes the workshop key. Explain why the receiving tab can
    report `newValue === null` while showing `[]` in the interface.
58. A 503 response arrives after 900 milliseconds. It carries
    `Retry-After: 5`. Decide whether a five-second budget permits
    a retry and explain how to report the result.
59. Compare a 404, a 429 that requests a 15-second wait, and a second
    consecutive 503 in the retry workshop. Name the earliest stopping rule
    for each and count the GET requests.
60. Design a browser test that proves cancellation during the delay
    prevented a second request. Identify the evidence beyond the status text.
61. A and B start in that order. B publishes Web Studio, then A resolves
    with Robotics Night. Predict the final view with and without full protection.
62. A's success is ignored while B waits, yet the busy attribute changes
    to `false`. Identify the likely write and propose a deterministic test.
63. Which cleanup actions may a superseded request still perform, and
    which require ownership of the view? Give one example of each.
64. A chunk ends with `C3` and the next begins with `B6`. Explain
    what the decoder and the line buffer each retain before the second chunk.
65. Two valid lines have been published when the stream ends with
    `{"id":"x","title":"Music Lab"}` and no newline. Predict the view
    and explain why the last object is treated as incomplete.
66. Design a test that proves record output is independent of the chunk
    sizes chosen by the transport. Include a multi-byte character and CRLF.
67. With a limit of two and input order A, B, C, D, suppose B rejects
    while A is still waiting. What starts next, and how many loads are active
    once the new one begins?
68. Suppose C settles before A. Explain how the pool can report C's
    completion immediately while returning A before C in its results array.
69. A and B have started when the user cancels a four-job pool with a
    two-job limit. Explain how to distinguish the outcomes of A and B
    from those of C and D in the interface and Network log.
70. A preview shows the first three records from a feed that delivers
    two per page. Count the requests and records transferred. Explain
    when a third request would start.
71. The second page returns two valid records and repeats the cursor
    used to fetch it. Describe the visible result and request count
    when consuming the entire iterable.
72. One page has an empty events array and a nonempty next cursor.
    Explain what the generator does and which separate check bounds
    an endless sequence of distinct cursors.
73. The cache workshop shows room A and Fetch status `200`. The server
    shows `304` and its event GET count has increased. Explain where the
    room data came from and which response carried it.
74. Predict the room and event GET count if you change the event address
    to a new `run` value after publishing B in the old trial. Compare
    this with revalidating the old address.
75. A directory may be reused for 60 seconds, while a room-change notice
    must be checked before every read. Choose a cache policy for each.
    Explain how keeping an entity tag helps the second policy.
76. Two runs both finish in about 700 ms. In run A the probe fires
    at 105 ms and the Network track shows a request waiting for a
    response. In run B the probe fires at 700 ms and the Main track
    shows one long task. What should you investigate in each?
77. A developer changes the sliced-work loop to use
    `await Promise.resolve()` between slices. Predict what can happen
    to the probe and explain the scheduling difference.
78. The `ready` mark follows an assignment to `textContent`.
    A developer reports the measured interval as the time from
    physical click to painted pixels. What evidence would you
    collect before making that claim?
79. The event and notice both eventually fulfill. Write the exact
    sequence of actions and assertions that would expose a version
    that waits for both before showing the event.
80. The notice succeeds before the event rejects. What should a
    test assert after each completion? Explain why testing only
    the final title could miss a defect.
81. A retry test sleeps for three seconds and then counts calls
    to `fetch()`. Explain how to replace the sleep in a unit test
    and which behavior needs a separate integration test.
82. Two event requests have final status `200` and media type
    `text/html`. One has `redirected === true` and ends at
    `/clinic-sign-in`. The other ends at the original API address.
    Describe what Network should show and which route you would
    investigate first in each case.
83. In one response, the bytes are valid JSON and the event object
    has `name` instead of `title`. In another response, the JSON
    ends halfway through the array. Identify the first failed
    check for each and the evidence you would use to distinguish them.
84. An event endpoint responds with `404` and a valid JSON object
    containing an `error` field. Another responds with `200` and
    `{"events":[]}`. Explain what the client should display for
    each and why the two outcomes should remain separate.

---

# 12. Worked answers

## Answer 1

The order is A, B, C, D. A and B belong to the current script task. The fulfilled
promise queues its reaction as a microtask, and the timer queues a later task.
After the script stack empties, the browser performs the microtask checkpoint
before selecting the timer task. “Zero milliseconds” changes eligibility, not
the rule that current JavaScript runs to completion.

## Answer 2

JavaScript does not preempt a running function to execute the timer callback.
The timer asks the host to schedule a task after a minimum delay. That task can
run only after the current task finishes and the relevant microtask checkpoint
completes.

## Answer 3

A microtask that queues another microtask indefinitely prevents the checkpoint
from emptying. Input tasks and rendering opportunities can be delayed, so the
page appears frozen even though each individual callback is short. The repair is
to bound the work or yield through an appropriate task boundary.

## Answer 4

The browser may perform networking or other host algorithms away from the
current JavaScript stack. The callback or promise continuation still returns to
the relevant JavaScript agent and runs one job at a time. Workers can create
additional JavaScript agents, but ordinary async code does not create them.

## Answer 5

A promise begins pending and may transition once to fulfilled with a value or
rejected with a reason. Fulfilled and rejected are settled. There is no transition
back to pending or from one settled state to the other.

## Answer 6

Fulfilled is a final state with a value. Resolved means the promise's fate has
been determined; it may be following another still-pending promise. Everyday
teaching often uses “resolved” for fulfilled, but the distinction matters when
explaining promise adoption.

## Answer 7

Return the decoding promise: `.then((response) => response.json())` or use a
block with `return response.json();`. Otherwise the callback returns `undefined`,
so the next link runs without waiting for or receiving the decoded value.

## Answer 8

A catch callback that logs the error and returns normally fulfills the promise
returned by `catch` with its return value, often `undefined`. If recovery is not
complete, throw the error again or return a rejected promise so callers still
observe failure.

## Answer 9

`finally` receives no fulfillment value or rejection reason. If its callback
completes normally, the prior outcome passes through. If cleanup throws or
returns a rejected promise, the cleanup failure becomes the new rejection.

## Answer 10

Use `all` when every result is required, `allSettled` when a report must include
every success and failure, `any` when the first successful source is enough, and
`race` when the first settlement of either kind determines the outcome. The
choice expresses product semantics, not merely speed.

## Answer 11

```js
try {
  const response = await fetch(url);
  const data = await response.json();
  render(data);
} catch (error) {
  renderFailure(error);
}
```

This preserves the same promise model; it does not make the operations
synchronous. A production version must still check `response.ok` before parsing.

## Answer 12

The surrounding async function is suspended. The browser, event loop, and other
eligible tasks are not suspended. After the awaited promise settles, the
function continuation is scheduled as promise-related work.

## Answer 13

Sequential execution is approximately 700 + 900 = 1600 ms. Starting both
independent requests together makes the total approximately the slower duration,
900 ms. Network and scheduling overhead may change measurements, and the
concurrent form is wrong if the second request depends on the first.

## Answer 14

A valid use is loading small initialization data in a leaf module whose importers
must not proceed without it. A risky use is a slow remote request in a widely
imported module, because it delays evaluation of the dependent module graph and
hides loading/error UI behind module startup.

## Answer 15

Fetch treats 404 as a completed HTTP exchange, so it fulfills with a `Response`.
The application must inspect `response.ok` or `response.status`. Rejection is
reserved for failures that prevent a usable response, policy failures, and
cancellation.

## Answer 16

```js
function checkStatus(response) {
  if (response.ok) return response;
  const error = new Error(`HTTP ${response.status} ${response.statusText}`);
  error.status = response.status;
  throw error;
}
```

Keeping the status lets later code distinguish 404, 429, and 503 rather than
flattening them into one message.

## Answer 17

An HTML error page can have a successful transport path but fail JSON parsing.
Checking media type identifies the representation mismatch before a confusing
token error and directs investigation toward the URL, server, proxy, or route.

## Answer 18

Examples include `undefined`, functions, `BigInt`, `Map`, `Set`, `Date` identity,
and cyclic references. Dates may become strings when custom serialization is
used, but parsing does not automatically recreate a `Date` object.

## Answer 19

```js
function validate(value) {
  if (!Array.isArray(value)
      || !value.every((item) => item && typeof item === "object"
        && typeof item.id === "string")) {
    throw new TypeError("Expected an array of records with string ids.");
  }
  return value;
}
```

Parsing alone cannot provide this guarantee.

## Answer 20

```js
const url = new URL("/api/events", location.origin);
url.searchParams.set("category", "arts");
url.searchParams.set("limit", "10");
```

The URL object handles escaping and separates query structure from punctuation.

## Answer 21

Offline is a transport failure and normally rejects fetch. HTTP 503 is a
fulfilled fetch with an unsuccessful status. Malformed JSON is a representation
decoding failure. A missing `title` after valid JSON is a data-contract failure.
Different evidence and repair owners make the distinctions useful.

## Answer 22

An empty message can say, “The request succeeded, but no events are available.”
An error message can say, “Events could not be loaded. Check the connection and
try again.” The first reports known zero results; the second reports uncertainty.

## Answer 23

Abort stops the client-side operation according to the API contract. The request
may already have reached the server and committed a change. Safe mutation design
needs server idempotency or a request identifier, not an assumption that client
cancellation rolled back remote work.

## Answer 24

Capture `const myRequest = ++requestNumber` before awaiting. When the result
arrives, commit it only if `myRequest === requestNumber`. Starting B increments
the number, so late A fails the comparison. Aborting A reduces wasted work, while
the number check protects state even if cancellation is late.

## Answer 25

The raw sequence is 300, 600, 1200, 2000, 2000 ms. Attempt 3 would calculate
2400 but the 2000 ms cap applies; later attempts remain capped before jitter.

## Answer 26

Without jitter, many clients that fail together retry on the same exponential
schedule and can overload the recovering service again. Random variation spreads
attempts across an interval. It reduces synchronization; it does not guarantee
success or replace an attempt limit.

## Answer 27

A GET for event data is normally safe to retry within a bounded policy. A payment
creation POST may duplicate a charge unless the server supports an idempotency
key and defined replay semantics. The HTTP method name alone is not proof; use
the service contract.

## Answer 28

Same-origin script access is allowed by the browser's ordinary policy.
Cross-origin script access requires the responding server to grant the requesting
origin through CORS headers. CORS controls browser readability, not whether every
possible client on the Internet can send a request.

## Answer 29

The browser's `OPTIONS` preflight asks whether the origin, intended method, and
request headers are permitted. It must not perform the business operation. The
actual request follows only after permission succeeds.

## Answer 30

`no-cors` returns an opaque response. JavaScript cannot read its JSON body,
status, or most headers, so the original requirement remains unsatisfied. The
server must grant CORS access or an authorized same-origin server component must
make the remote request.

## Answer 31

The client requests `credentials: "include"`. The server must return the exact
allowed origin rather than `*` and must return
`Access-Control-Allow-Credentials: true`. Cookie and `SameSite` policies still
apply, and the server must defend authenticated actions against CSRF.

## Answer 32

Use memory for a current request controller, session storage for one tab's
temporary multi-step form, local storage for a small non-sensitive theme or saved
identifier preference, and IndexedDB for a larger structured offline catalogue.
The deciding properties are scope, lifetime, size, query needs, and sensitivity.

## Answer 33

```js
function readIds(storage, key) {
  try {
    const value = JSON.parse(storage.getItem(key) ?? "[]");
    if (!Array.isArray(value) || !value.every((id) => typeof id === "string")) {
      throw new TypeError("Invalid saved identifiers");
    }
    return new Set(value);
  } catch {
    return new Set();
  }
}
```

The code handles absence, invalid JSON, and the wrong parsed shape.

## Answer 34

Local storage is controlled by the browser profile and editable by the user or
same-origin script. It cannot reserve shared capacity or prove authorization. It
can remember that this browser would like to display an event as saved; the
server must confirm any real reservation.

## Answer 35

Other same-origin documents using the affected storage area receive the event.
The document that performed the write does not receive that event as its own
notification. It should update its local state directly.

## Answer 36

Web Storage methods are synchronous. Large serialization and storage work occupy
the main thread, delaying input and rendering. Batch small preference updates or
choose an asynchronous store such as IndexedDB for larger structured data.

## Answer 37

A useful state is `{ phase, data, error, lastUpdatedAt, requestId }`, where
`phase` is one of idle, loading, empty, error, ready, or stale. Keeping data and
freshness separate permits stale data to remain visible with an honest label
while a refresh or failure is handled.

## Answer 38

Inspect the request URL, status, response `Content-Type`, response preview,
redirects, and initiator. An HTML login page, 404 document, or development-server
fallback often begins with `<`, which explains the JSON parser message. Repair
the route or response contract rather than the parser.

## Answer 39

Network chunks are transport units chosen by buffering and timing. A JSON token
or object may cross chunk boundaries, and one chunk may contain several values.
A streaming format needs framing, such as newline-delimited records, plus an
incremental decoder designed for that framing.

## Answer 40

Campus Hub should abort the preceding GET before refresh, increment a request
identifier, and commit only the latest result. It should classify abort as
expected, transport/CORS as unavailable, non-ok HTTP by status, wrong media type
as a representation error, invalid fields as a contract error, and zero valid
events as empty success. The interface should expose loading and a retry control,
preserve clearly labelled stale data only by design, cap any safe GET retries
with jitter, honor `Retry-After`, and log diagnostic detail without exposing
private data. A POST mutation would require a separate idempotency policy.

## Answer 41

The event proves that a rejection reached the host without a handler at the
host's checking point. It is valuable evidence of missing ownership, but it does
not know which component should show a retry button, ignore cancellation, or
preserve stale data. Repair the originating feature with `await`, `return`, or
an explicit `catch`; keep the global event for diagnostics rather than routine
recovery.

## Answer 42

`Promise.any` rejects only after every input rejects, and its reason is an
`AggregateError` whose `errors` collection preserves all input reasons.
`Promise.race` adopts the first settlement, so one fast rejection can reject the
combined promise even while another input may later fulfill. The choice asks
whether the product wants the first success or the first outcome.

## Answer 43

After `await response.json()`, `response.bodyUsed` is true and another call such
as `response.text()` rejects because the stream is disturbed. If two consumers
are genuinely required, `const copy = response.clone()` must execute before
either body-reading method. The original and clone can then be consumed once
each; large bodies still require a buffering and backpressure decision.

## Answer 44

Create the view controller, create a timeout signal, and pass
`AbortSignal.any([viewController.signal, timeoutSignal])` to the operation.
Inspect the combined signal's `reason` in the rejection path. Replacement or
view removal may be silently expected; timeout may deserve a “taking too long”
message. In unsupported environments, one controller plus a cleared timer
implements the same ownership explicitly.

## Answer 45

Use a concise `role="status"` message, set `aria-busy="true"` on the changing
results region during the request, and set it to false only after one coherent
success, empty, or error update. Disable only the duplicate action. Preserve the
current focus unless the action navigates or opens a new context. This exposes
state through text and the accessibility tree rather than through animation
alone.

## Answer 46

The request normally requires preflight because `Authorization` is not a CORS
safelisted request header and `application/json` is not a safelisted authored
content type. Inspect page and target origins, the `OPTIONS` row, requested
method and headers, allow-origin/method/header responses, credentials mode, and
the actual `POST`. A successful preflight grants permission to try the request;
it does not guarantee business success.

## Answer 47

Developer Tools can display network metadata available to the browser while the
same-origin policy still restricts what page JavaScript can expose. A
non-safelisted response header generally needs to be named by
`Access-Control-Expose-Headers`. Visual presence in Network is diagnostic
evidence, not a script-access grant.

## Answer 48

Catch the storage exception at the adapter boundary and return an explicit
failure result. Keep the new choice in application memory so the current page
continues to work, but announce that it could not be saved for later sessions.
Offer retry or cleanup only when meaningful. Never display “saved” after the
write failed.

## Answer 49

Browsers may compress, deduplicate, partition, or pad storage accounting, and
they intentionally reduce precision to limit fingerprinting. Device space and
browser policy can also change. The estimate supports monitoring and graceful
decisions; it is not a reserved byte allowance or durability guarantee.

## Answer 50

Inject a fake loader that returns two externally controlled promises. Start A,
start B, fulfill B and assert that B becomes visible, then fulfill A and assert
that the visible state remains B. The test must not use real network delays; the
settlement order is an input. The implementation can pass through both an abort
signal and a monotonic request identity, with the identity assertion providing
the final stale-write defense.

---

## Answer 51

The promise returned by `fetch()` has fulfilled, while the promise for
`response.json()` is still pending. HTTP 200 does not say that the body
is complete, its JSON syntax is valid, or the decoded object meets the
event contract. Wait for body consumption and validation before
publishing a result.

## Answer 52

The release request's 204 is a successful control response without
content. Do not call `json()` on it. An empty event list is actual JSON
data that can pass the event contract and produce the empty state.
Invalid JSON with 200 passes the status check but fails decoding.
Showing “no events” in the last case would invent a valid result.

## Answer 53

Show cancellation. The headers had arrived, but the read stopped before
a complete body could be decoded. The status check already passed.
A syntax error requires an attempted decode of invalid JSON. Check the
signal for cancellation and preserve its reason if different reasons
have different product meanings.

## Answer 54

Start A with a body-read gate and observe headers and waiting. Start
B with its own controller, then record B's result. Explicitly settle
or abort A after B. Assert that A cannot change B's trace, content,
loading indicator, or control availability from its rejection or
cleanup handlers. Checking only which request finished first can
miss a late cleanup write.

## Answer 55

Tab B writes `["web"]`, because its base was the empty snapshot. The
event in A contains the previous stored string `["robotics"]` and
the replacement string `["web"]` in `oldValue` and `newValue`.
A rereads storage and displays only Web Workshop's identifier. The
event tells A about the replacement. It cannot recover the writer's
intent to preserve or overwrite Robotics.

## Answer 56

When A completes before B reads, B starts from the list already containing
Robotics. Its later write can include both identifiers. If A and B both
read the empty value first, each prepares a one-item array. Whichever
whole-array write takes effect last determines the shared entry. Both
tabs may then display that entry consistently even though one save
was lost. A notification coordinates displays after changes. Preserving
concurrent updates requires a suitable data model or transaction.

## Answer 57

The event describes a removal, so the stored value is absent and the
receiver sees `newValue === null`. The program's `readSaved()` function
maps that absence to an empty array so it has a consistent in-memory
representation. A stored string containing `[]` would be a present key
with a value. The workshop evidence can distinguish these two cases.

## Answer 58

The header requests 5000 milliseconds after the response, but the original
5000-millisecond budget has only 4100 milliseconds left. Stop after the
first request and report that the requested delay exceeds the remaining
budget. A shorter wait would disregard the server's guidance, and
waiting the full five seconds would overshoot the user's budget.

## Answer 59

A 404 is outside the lab's eligible statuses, so that run uses one GET.
The first 429 is eligible by status, but its 15000-millisecond delay
exceeds the budget, so that run also uses one GET. In the last run the
first 503 permits a retry. The second 503 reaches the two-attempt limit.
The distinction comes from which rule stops the run, even when several
cases end with a similar error message.

## Answer 60

Clear Network and start **503 then success**. Wait until the trace shows
the 503 headers and the scheduled delay. Cancel before the delay ends.
Keep observing after the three-second delay would have expired. There
should be no request with `attempt=2` in Network and no second request
entry in the trace. As a comparison, let an identical run finish
without canceling and confirm it sends the second GET. This tests the
scheduled action as well as the cancellation message.

## Answer 61

Without the ownership check, A publishes after B and the view shows
Robotics Night. With full protection, B's published Web Studio stays
visible. The comparison uses request identity at the moment of
publication, so A's later success has no authority to replace B.

## Answer 62

A's `finally` likely clears the shared busy attribute without
checking whether A still owns the view. Start two controlled
promises and keep B pending. Resolve A. Check that its data did not
appear, that the owner is still B, and that the busy state remains
`true`. Then settle B and confirm its cleanup clears the busy state.
This test catches the error even if the event list itself looks right.

## Answer 63

A can clear its own timer or remove its own pending entry because
those actions release resources belonging to A. Clearing the shared
busy flag, replacing results, announcing an error, or enabling controls
for the current operation requires the current request's identity.
The distinction is what a write affects. A `finally` block can
contain both kinds of cleanup, so check ownership for the shared changes.

## Answer 64

The decoder retains `C3` because that byte starts a two-byte
UTF-8 sequence. The application sees only the decoded characters
preceding it. If those characters belong to an unfinished line,
it keeps them in its text buffer. After receiving `B6`, the decoder
emits `ö`. The event is ready to parse only after the line delimiter
has arrived.

## Answer 65

The two validated rows remain visible with a notice that the list is
partial. The third object is valid-looking JSON text, but the stream
contract requires a newline to complete the record. After the decoder
flushes, the line buffer still contains the object. The parser
reports a framing error and leaves the third row unpublished.

## Answer 66

Encode two valid lines, one with `ö` in a title and one using
`\r\n`. Feed the bytes through the same reader in one chunk and
again as a separate chunk for each byte. The second test splits both
the UTF-8 sequence and CRLF. Assert that both runs yield the same
ordered records and finish with an empty line buffer. Also test an
unterminated final line to prove that closing the stream alone does
not cause a final record to appear.

## Answer 67

The worker handling B records its failure and takes the next
queued index, C. A and C are then active, so the count returns
to two. D waits until one of those two settles. Treating
rejection as a settled outcome lets the batch preserve the
failure and continue serving other independent feeds.

## Answer 68

The settlement report is an event that can be emitted as soon as
C finishes. The worker saves the outcome in the slot for C's
original input index. Once all workers finish, reading the
results array from the beginning yields A before C. A design that
appended each outcome to the array on completion would instead
encode settlement order.

## Answer 69

A and B are active when the abort signal reaches their fetches,
so the lab records canceled outcomes. Network shows their data
requests because each had already started. The workers check
the signal before claiming more items. C and D receive
`skipped` outcomes and the interface labels them **Not started**.
Their data requests never appear in Network. Any response control
requests in the log belong to the lab's release buttons.

## Answer 70

Two page requests transfer four records. The consumer shows both from
page one and the first from page two. Breaking after the third event
closes the iterator while it is suspended at that yield. A third page
request would start only if the consumer asked for another event after
consuming the two records delivered in page two.

## Answer 71

The iterator yields both validated pages, so four rows can be visible.
When the consumer next asks for a record, the generator finds that it
has already used the continuation cursor and raises a cycle error
before issuing another request. The list is partial, the request
count is two, and the cleanup trace shows the iterator closing.

## Answer 72

The page yields zero events. Its valid continuation can still point
to a page with events, so the generator follows it. Only a null cursor
marks the final page in this contract. If every cursor is distinct,
the repeated-cursor check will stay clear. The independent request
budget stops the lab after 20 page requests and reports a limit error
if another page is still needed.

## Answer 73

The additional GET was a conditional request. Its `If-None-Match`
value matched the current tag, so the server sent `304` with no body.
The browser refreshed the stored response's metadata and gave Fetch
the stored success response. The original `200` carried the room
bytes. JavaScript reads those bytes through the response object it
receives for this call, which also has status `200`.

## Answer 74

The new `run` value changes the address. The browser has no stored
entry for a brand-new trial. The fixture initializes that trial in
room A and records its first GET. Revalidating the old address instead
tests the original trial's saved tag against the now-published room B.
The server returns B and a new tag, and that trial's count increments.
Separate trial state lets you repeat this experiment without sharing
the publication state of another browser tab.

## Answer 75

For a browser-private directory response, the server can set
`Cache-Control` to `private, max-age=60`. A stored response can be reused
by an ordinary read while its age is below the limit. For the notice,
a `no-cache` response directive requires successful validation before
reuse. Keep an `ETag` that changes when the notice changes. It gives the
browser a conditional request when it has an earlier copy. An unchanged
notice then costs a validation round trip while saving a body transfer.

## Answer 76

In run A the main thread can run the probe while Fetch is awaiting
the response. Open the request's **Timing** tab to check how much
time passed before response bytes arrived and how much the transfer
took. If the application needs to distinguish server processing from
transport and intermediary delays, collect server-side timing as
well. In run B the task spans the probe's eligible time. Inspect
the call stack for that task in **Main** to find the work consuming
the thread, then measure a smaller or sliced version of that work.
The matching total durations alone give no basis to select a fix.

## Answer 77

Awaiting a fulfilled promise schedules the continuation as a
microtask. Each continuation can queue another one and keep the
same checkpoint busy until the loop finishes. The timer's callback
requires a task, so it may wait until after the last slice. In the
workshop the promise resolves from a timer task. That moves the
next slice to a later turn and gives other eligible tasks an
opportunity to run. Check the probe time and the **Main** track to
test your prediction.

## Answer 78

The start mark is written after the click handler begins, so the
measure excludes any time the click spent waiting for the handler.
The ready mark records a DOM change. The browser still needs a
rendering opportunity to display it. Record a real click in
**Performance** and inspect its interaction and rendering events.
An interaction trace lets you account for input delay, event
processing, and the time until the next paint. Use the custom marks
to locate the application's portion of that longer interval.

## Answer 79

Start the panel with two pending controlled promises. Fulfill the
event with **Web Studio** and await `eventDone`. Assert that the
event is visible and the notice is pending, while the test still
holds the notice promise. Only then fulfill the notice and await
`noticeDone`. Both fields should now appear. A version that waits
for the two results together fails the middle assertion, even
though it can pass the final one.

## Answer 80

Fulfill the notice and await `noticeDone`. Check that the event
is still pending and that the visible notice state is hidden.
Reject the event and await `eventDone`. Check the event error
and confirm that the notice remains hidden. A final title check
could pass even if an early notice briefly appeared without an
event. The intermediate assertion detects that state.

## Answer 81

Inject a replacement delay function that records the duration
and returns a promise the test can finish. After the first
failure, assert that the requested delay is 3,000 milliseconds
and that only one attempt has started. Complete the delay
promise, await the second attempt's start or completion, and
assert the next call. Use a separate integration test with a
local server to check that a real response is classified correctly
and that an abort reaches the actual request or body read.

## Answer 82

The first request should show a redirect response at the original
address and a second response at the sign-in path. Inspect the
first response's `Location` and check the server's redirect
decision for that API route. The second request should show one
HTML response at the API address. Investigate which handler or
page fallback serves that address. Both final representations
are incompatible with the event reader. The first redirect and
the second request's unchanged address distinguish the causes.

## Answer 83

The object with `name` decodes successfully. The contract check
fails because `title` is required. In the trace, JSON decoding
completes, and the raw body shows the unexpected field name.
The truncated array cannot be parsed, so the JSON reader rejects
with a syntax error before field validation. Inspect the raw body
and the recorded stage. In this case the parser started and
never reported successful decoding.

## Answer 84

The `404` indicates that the event resource was unavailable at
the requested address. Show a request error. If the application
understands the error body, it may use that body to explain the
failure, while keeping it separate from the event data. The
`200` response with an empty `events` array is a successful
answer containing zero records. Show an empty state and keep
normal controls available. The status and the data contract
together distinguish the two outcomes.

# 13. Retrieval quiz

1. What does asynchronous mean here? **An operation can complete later without
   keeping the current JavaScript call stack occupied.**
2. Does `setTimeout(fn, 0)` run `fn` immediately? **No.**
3. What must happen before another task runs? **The current task finishes and the
   applicable microtask checkpoint completes.**
4. Which normally runs first: a queued promise reaction or a zero-delay timer?
   **The promise reaction microtask.**
5. Can a long synchronous loop still freeze an async application? **Yes.**
6. What are the three promise states? **Pending, fulfilled, and rejected.**
7. Can a settled promise change state? **No.**
8. What does `then` return? **A new promise.**
9. What happens when a `then` callback throws? **The returned promise rejects.**
10. What does a normal catch return do? **It fulfills the next promise with that
    return value.**
11. Does `finally` receive the fulfillment value? **No.**
12. Which combinator fails fast when one required input rejects? **`Promise.all`.**
13. Which combinator reports every outcome? **`Promise.allSettled`.**
14. What does an async function always return? **A promise.**
15. Does `await` block the whole browser? **No; it suspends the surrounding async
    function.**
16. How do independent requests begin concurrently? **Start both before awaiting
    their combined result.**
17. What does `fetch` return? **A promise for a `Response`.**
18. Does HTTP 404 normally reject fetch? **No.**
19. What does `response.ok` cover? **HTTP status 200 through 299.**
20. Is reading `response.json()` synchronous? **No; it returns a promise.**
21. What does successful JSON parsing prove? **Valid JSON syntax, not the domain
    data contract.**
22. Why inspect `Content-Type`? **To verify the received representation matches
    the expected decoder.**
23. Can a response body normally be consumed twice? **No, unless an appropriate
    clone was made before consumption.**
24. What cancels a supported fetch? **An aborted `AbortSignal`.**
25. Does abort roll back a server action? **No.**
26. What prevents a late old result from replacing a new one? **A latest-request
    identity check, usually combined with cancellation.**
27. Is empty data an error? **No; it can be a successful empty outcome.**
28. What does exponential backoff change? **The delay grows by attempt up to a
    cap.**
29. Why add jitter? **To reduce synchronized retries.**
30. What does CORS stand for? **Cross-Origin Resource Sharing.**
31. Who grants readable cross-origin access? **The responding server through
    CORS response headers.**
32. What method commonly performs preflight? **`OPTIONS`.**
33. Does `no-cors` make response JSON readable? **No.**
34. Can wildcard origin be used with credentialed CORS? **No.**
35. What types does Web Storage store? **Strings.**
36. Is local storage asynchronous? **No; its API is synchronous.**
37. Does local storage belong to every website? **No; it is origin-scoped.**
38. Does the writing document receive its own `storage` event? **No.**
39. Which browser database is asynchronous and structured? **IndexedDB.**
40. May browser storage contain authoritative permissions? **No.**
41. What does `unhandledrejection` reveal? **A rejection escaped its intended handler boundary.**
42. What rejects `Promise.any`? **Every input rejecting, producing `AggregateError`.**
43. When must `Response.clone()` run? **Before either response body is consumed.**
44. Does a promise itself provide general cancellation? **No; the underlying operation must support it.**
45. What combines several cancellation signals? **`AbortSignal.any()`.**
46. What indicates a results region is being coherently updated? **`aria-busy="true"`.**
47. Does `application/json` normally remain CORS-safelisted as an authored content type? **No.**
48. What may expose a non-safelisted response header to script? **`Access-Control-Expose-Headers`.**
49. Can browser-managed storage be evicted? **Yes, unless applicable policy guarantees otherwise.**
50. How should a stale-response race be tested? **Settle controlled promises out of order.**
51. Why does the workshop reread the key after inspecting `event.newValue`?
    **The event records one change. Reading the key obtains the value
    present when the listener runs.**
52. Does a fresh read before writing make the pair a transaction?
    **The two operations remain separate. Another tab can act between them.**
53. A server requests a longer delay than the remaining budget. When should
    the workshop retry? **It stops the automatic retry for this run.**
54. Which two operations observe cancellation in the retry lab?
    **The HTTP fetch and the wait before the next attempt.**
55. Why does A still need an ownership check in `finally` after
    skipping publication? **Cleanup still runs and could change B's
    shared state.**
56. Which request owns a single results view after B starts?
    **B, even while A is still working and regardless of which finishes first.**
57. Which boundary tells this parser when it can parse a record?
    **The newline in decoded text, after any preceding carriage return.**
58. When should the page announce a complete streamed list?
    **After the body ends, the decoder flushes successfully, and all
    record lines have passed framing and validation.**
59. In `Promise.all(items.map(loadItem))`, when is `loadItem` called?
    **During evaluation of `map()`, before its result is passed to
    `Promise.all()`.**
60. If one load rejects, can the next queued load start in this pool?
    **Yes. The failure settles the active job and makes its slot available.**
61. When does this async generator request a following page?
    **When the consumer asks for another event after the current page
    has been consumed and a continuation cursor exists.**
62. What does early `break` do to this generator?
    **The loop awaits iterator closure, allowing the generator's
    `finally` block to run.**
63. Which observation proves the second ordinary read used the cache
    in the workshop?
    **The event GET count stays at one while Fetch returns the room.
    A status of `200` alone can accompany either a cached or a newly
    downloaded response. The count distinguishes them in this fixture.**
64. What does `cache: "no-cache"` do with a fresh response and a usable
    tag?
    **It requests validation. The browser can use that tag in a
    conditional GET, reuse the stored body after a `304`, or store a
    changed response after a new `200`.**
65. Why can the 100 ms probe fire around 630 ms?
    **The browser can schedule the timer callback after its delay
    has elapsed. A continuous task can keep the main thread occupied
    until around 630 ms, so the eligible callback waits for a turn.**
66. Which track contains the workshop's marks, and which shows a
    long JavaScript task?
    **In Chrome Performance, Timings contains the User Timing marks
    and measures. Main shows tasks and their child activities.
    Aligning the two lets you see which task overlapped a mark or
    a measured interval.**
67. When should the test check that a required event is visible
    while the notice is pending?
    **After resolving the event and awaiting `eventDone`,
    while the notice promise is still pending. That is the state a
    final-only assertion would miss.**
68. Why does the test await `eventDone` after calling `resolve`?
    **Resolving the input lets its waiting continuation resume.
    The completion promise tells the test when the panel has
    published the resulting view, so the assertion sees the update.**
69. Which evidence distinguishes two final HTML responses with `200`?
    **Compare the requested and final addresses and inspect the
    redirect chain in Network. A redirect can end at another
    address. A direct HTML reply stays at the original address.**
70. The reader completes JSON decoding and then rejects because
    `title` is missing. Which check failed?
    **The event contract check. JSON syntax permits the object.
    The application requires a specific field name and type
    before it can display an event.**

---

# 14. Summary and glossary

Asynchronous browser programming coordinates uncertain operations without
blocking the current JavaScript call stack. Tasks, microtasks, rendering
opportunities, and host work have distinct roles. Promises represent future
outcomes; `async`/`await` gives that same model structured syntax. Fetch exposes
an HTTP response boundary, while JSON decoding and domain validation remain
separate responsibilities. Professional interfaces distinguish loading, empty,
error, ready, and stale states; cancel obsolete work; reject stale results; and
retry only under a bounded idempotent policy. CORS is a server-granted browser
permission protocol. Browser storage is local preference state, not secret or
authoritative server data.

**Table 6.8 - Session 6 glossary**

| Term | Meaning |
|---|---|
| asynchronous operation | work whose outcome is observed later without occupying the current stack while waiting |
| task | event-loop work such as a script, timer callback, or user interaction |
| microtask | high-priority checkpoint work used by promise reactions and related mechanisms |
| promise | object representing an eventual fulfillment or rejection |
| settlement | transition from pending to fulfilled or rejected |
| `async` function | function that returns a promise and may use `await` |
| Fetch API | browser and worker interfaces for HTTP-style requests and responses |
| JSON | text format for portable structured data |
| data contract | required runtime shape and meaning of exchanged data |
| cancellation | cooperative request to stop work whose result is no longer needed |
| stale response | older result that arrives after a newer operation has become current |
| backoff | retry policy that increases delay between attempts |
| jitter | random delay variation that reduces synchronized retries |
| CORS | server-declared permission for browser scripts to read selected cross-origin responses |
| preflight | browser `OPTIONS` request that checks cross-origin method/header permission |
| opaque response | restricted response whose status, headers, and body are unreadable to script |
| Web Storage | synchronous origin-scoped string key/value storage |
| IndexedDB | asynchronous origin-scoped structured browser database |
| `unhandledrejection` | host diagnostic event indicating a rejection escaped its intended ownership boundary |
| `bodyUsed` | response flag showing that body consumption has started |
| storage quota | browser-managed approximate limit on an origin's stored data |
| performance mark | named timestamp that records a point in the application |
| performance measure | named elapsed interval between specified boundaries |
| controlled promise | test input whose fulfillment or rejection is chosen by the test |
| regression test | retained check that reproduces conditions under which a defect occurred |

## Instructor guide

Allow 16-18 contact hours plus independent laboratory time. In the first meeting,
trace call-stack, microtask, timer, and rendering order with predictions before
running code. In the second, transform the same request through promise chains and
`async`/`await`, emphasizing that syntax changes do not change the underlying
promise contract. In the third, use Network evidence to separate fetch rejection,
HTTP status, body decoding, and data validation. In the fourth, demonstrate
cancellation, stale-result defense, CORS with two origins, and Web Storage across
two tabs before the integrated laboratory.

Common misconceptions are that async means parallel main-thread JavaScript, a
zero-delay timer runs immediately, fetch rejects for 404, JSON is trusted after
parsing, CORS is a client option, abort rolls back a server action, and local
storage is a secure database. Grade the laboratory from tests, Network evidence,
keyboard behavior, visible state transitions, failure experiments, and the
student's explanation of boundaries. Do not grade from a final screenshot alone.
Offer a prerecorded Network-panel demonstration and textual request/response
transcript for students who cannot use the standard visual tooling.

For the timing workshop, ask students to predict when the probe
will run before showing each result. Accept the on-page readings
and a written explanation of when the callback ran if a student
cannot use the Performance panel. Grade the explanation of what
the start and ready marks capture and how each workload changes
the probe's position. The absolute time can vary across devices.

For the controlled completion workshop, ask students for one
assertion that would pass at the end but fail at an intermediate
checkpoint. Have them change the arrival order and explain which
inputs and assertions should change. Evaluate that explanation
using the view trace and the focused test.

In the response diagnosis workshop, show the two HTML cases without
their scenario names. Ask students to find which response changed
the address and to defend the first check they would make on the
server. Accept a written record of the response addresses, status
codes, and media types alongside or in place of a Network screenshot.

## Standards and further study

- WHATWG, [HTML Standard: Web application APIs and event loops](https://html.spec.whatwg.org/multipage/webappapis.html).
   The normative browser event-loop, task-source, and microtask-checkpoint model.
- ECMA International, [ECMAScript Language Specification](https://tc39.es/ecma262/).
   The language authority for jobs, promises, async functions, and `await`.
- WHATWG, [Fetch Standard](https://fetch.spec.whatwg.org/). The normative
   request, response, body, CORS, credentials, and fetch algorithms.
- IETF, [RFC 8259: The JSON Data Interchange Format](https://www.rfc-editor.org/rfc/rfc8259).
   The interoperable JSON grammar and security considerations.
- MDN, [JavaScript execution model](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model),
   [Using promises](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises),
   and [Using Fetch](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch).
   Practical explanations and examples that connect the specifications.
- MDN, [Cross-Origin Resource Sharing](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS)
   and [Web Storage API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Storage_API).
   Current browser guidance for cross-origin permission and synchronous storage.
- MDN, [AbortSignal](https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal),
   [Promise.withResolvers()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/withResolvers),
   and [Storage API](https://developer.mozilla.org/en-US/docs/Web/API/Storage_API).
   Current guidance for cancellation composition, external promise settlement,
   approximate quota, persistence, and eviction.
- W3C, [WAI-ARIA: aria-busy](https://www.w3.org/TR/wai-aria/#aria-busy).
   The accessibility contract for presenting a changing region as one coherent update.
- University of Washington CSE 154, [Async/Await](https://courses.cs.washington.edu/courses/cse154/20su/lectures/lec11-async-await/)
   and [APIs, JSON, Fetch](https://courses.cs.washington.edu/courses/cse154/20sp/lectures/lec13-apis-json-fetch/).
   A university teaching sequence that moves from promises to HTTP data and
   explicit error handling.
- Stanford CS142, [Web Applications lecture materials](https://web.stanford.edu/class/cs142/lectures.html).
   A complementary full-stack sequence connecting asynchronous browser work to
   server communication.
- University of Helsinki, [Full Stack Open: Getting data from server](https://fullstackopen.com/en/part2/getting_data_from_server/).
   Compare its application-driven sequence with the workshop's direct Fetch
   boundary. It uses a client library, so check the error contract of the
   particular interface you call.
- Marijn Haverbeke, [Eloquent JavaScript, 4th edition, Chapter 11](https://eloquentjavascript.net/11_async.html).
   Work through asynchronous bugs, error handling, and the event loop.
   This session's technical review date is 14 December 2026.
