# Week 6 Laboratory - Asynchronous Campus Hub

This is the student laboratory for Chapter 6, *Asynchronous JavaScript and Web
APIs*. You will complete a Campus Hub page that loads event data without
freezing the browser, reports each observable state, cancels obsolete work, and
stores saved-event choices safely.

Do not begin in `labs/solutions/week-06`. That folder contains the instructor
reference implementation. Work in this folder and use the solution only for the
comparison step after you have preserved your own evidence.

## What you will build

The finished page will:

1. request `data/events.json` with the Fetch API;
2. distinguish a network failure, an unsuccessful HTTP response, an unexpected
   media type, malformed JSON, and invalid event data;
3. show loading, empty, error, and ready states explicitly;
4. cancel a previous request when a newer reload begins;
5. prevent an older response from replacing newer results;
6. save event identifiers in Web Storage without assuming storage always works;
7. synchronize saved choices between same-origin tabs; and
8. preserve accessible status announcements, busy state, and keyboard focus.

## The files and their responsibilities

| File | Responsibility |
| --- | --- |
| `index.html` | The page structure, controls, status region, result list, and reusable card template. |
| `styles.css` | The visible layout, card styling, focus indicator, and status presentation. |
| `api.js` | The network boundary: Fetch, HTTP checks, media-type checks, JSON decoding, validation, and retry-delay calculation. |
| `storage.js` | The persistence boundary: defensive reading, safe writing, and immutable saved-state updates. |
| `app.js` | The browser controller: interface state, rendering, cancellation, event handling, and tab synchronization. |
| `data/events.json` | The local teaching data returned by the static server. It behaves like a response body, but it is not a production API. |
| `advanced-lab.md` | Eight additional experiments about scheduling, promises, response bodies, cancellation, CORS, accessibility, and storage failure. |

The application is separated this way so that each boundary can be explained
and tested independently. `api.js` should not render HTML, and `app.js` should
not duplicate the rules for validating network data.

## Step 1 - Open the correct folder and identify two terminals

Open the repository folder in Visual Studio Code. The repository root is the
folder that contains `package.json`, `book`, `labs`, and `scripts`.

Open **Terminal > New Terminal**. This first terminal is the **server terminal**.
It will run continuously while the browser requests files. Verify the working
directory before starting the server:

```powershell
Get-Item package.json
Get-Location
```

The first command must find `package.json`. The second command must end with the
name of your course repository. If `package.json` is not found, change to the
repository directory before continuing.

Start the student application:

```text
npm run serve:week06
```

Leave this terminal running. It should print an address containing
`http://localhost:8000/`. Open that exact address in a browser.

Now open **Terminal > New Terminal** again. This second terminal is the **command
terminal**. Use it for tests and Git commands while the first terminal continues
to serve the page. A terminal is not inherently a “server terminal”; it earns
that name because the server process is currently running inside it.

## Step 2 - Inspect the request before editing JavaScript

Open browser Developer Tools with `F12` or `Ctrl+Shift+I`. Select **Network** and
reload the page. If the table is empty, reload once more while Network remains
open. Select the row named `events.json` and record:

- Request URL;
- status code;
- `Content-Type` response header;
- Response or Preview content; and
- Initiator.

The expected request succeeds with status `200` and a JSON media type. This is
evidence that the teaching server delivered the file. It does not prove that
the JavaScript has validated or rendered the data correctly.

## Step 3 - Complete `api.js` tasks 1-4

Open `api.js` and implement its four numbered teaching tasks.

- **TODO 1:** `validateEvents` must require an array and require every entry to
  satisfy the event-record contract.
- **TODO 2:** call the injected `fetchImpl` with the requested URL, the abort
  signal, and an `Accept: application/json` request header.
- **TODO 3:** reject an unsuccessful HTTP status, reject a non-JSON media type,
  decode the response body once, and validate the decoded value.
- **TODO 4:** calculate capped exponential backoff and bounded jitter without
  exceeding the configured cap.

Keep the injected `fetchImpl` parameter. Tests use it to provide controlled
responses without contacting a remote service.

## Step 4 - Complete `storage.js` tasks 5-7

Open `storage.js`.

- **TODO 5:** read the stored string inside `try`/`catch`. Accept only a JSON
  array containing strings and return a `Set`. Return an empty set for missing,
  malformed, or incorrectly shaped data.
- **TODO 6:** convert the set to an array, serialize it, and call `setItem`.
  Return `true` when writing succeeds and `false` when storage is unavailable or
  a quota error occurs.
- **TODO 7:** return a new set with the selected identifier toggled. Do not
  mutate the set supplied by the caller.

The in-memory choice may remain usable even when persistence fails. The page
must not tell the user that a choice was saved permanently when `setItem` failed.

## Step 5 - Complete `app.js` tasks 8-12

Open `app.js`.

- **TODO 8:** clone the HTML template and fill text, time, availability, and
  save-button state without assigning untrusted data to `innerHTML`.
- **TODO 9:** render loading, error, empty, and ready as distinct states. Keep
  `aria-busy` synchronized with loading and expose any storage warning.
- **TODO 10:** abort the previous request, create a new `AbortController`, and
  capture a new request number.
- **TODO 11:** await `fetchEvents`, ignore an aborted or stale result, commit only
  the newest result, and render through a `finally`-safe flow.
- **TODO 12:** delegate save-button activation, update the set, attempt storage,
  announce a storage failure honestly, render, and restore logical focus.

The existing `storage` event listener handles changes made in another tab. Open
two copies of `http://localhost:8000/` side by side and confirm that a saved
choice made in one tab appears in the other.

## Step 6 - Run the automated checks

In the command terminal, run:

```text
npm run test:week06
```

The final line should be:

```text
Week 6 asynchronous JavaScript, Fetch, storage, and resilience checks passed.
```

A failed test is diagnostic evidence. Read the test name, inspect the first
relevant error, correct the responsible boundary, and run the command again.

## Step 7 - Collect browser evidence

Before submission, verify all of the following:

- Network shows `events.json` with status `200` and a JSON media type.
- A visible loading state is followed by four event cards.
- Repeated Reload actions never duplicate the cards.
- Reloading the page preserves a successfully saved choice.
- A second same-origin tab receives saved-state changes.
- A temporary URL of `./data/missing.json` produces an HTTP error state.
- A temporary URL of `./index.html` produces a media-type error state.
- The Console contains no unexplained red errors after the correct URL is
  restored.
- Keyboard focus remains visible and logical after saving and re-rendering.
- The result region changes `aria-busy` from `true` to `false` during a load.

Restore `./data/events.json` after the failure experiments.

## Step 8 - Complete the advanced evidence activity

Continue with [`advanced-lab.md`](advanced-lab.md). It contains eight stations
covering task and microtask ordering, promise combinators, unhandled rejection,
one-use response bodies, cancellation reasons, Cross-Origin Resource Sharing
(CORS), accessible asynchronous state, and storage failures.

For every station, record a prediction, observed evidence, explanation, and
repair or engineering decision. Consult the instructor answer discussion only
after recording your own evidence.

## Step 9 - Compare, commit, and submit

Stop the student server with `Ctrl+C`. To compare behavior with the tested
reference implementation, run:

```text
npm run serve:week06:solution
```

Do not copy differences without explaining them. Classify each difference as a
scheduling, HTTP, data-contract, cancellation, rendering, storage, or
accessibility decision.

Commit your own work from the repository root:

```text
git status
git add labs/week-06
git commit -m "Complete Week 6 asynchronous Campus Hub lab"
git push
```

Submit the commit hash, the required Console and Network evidence, the
accessibility-state evidence, the storage-failure test, and your eight advanced
laboratory records. Remove tokens, personal data, and unrelated browser
notifications from screenshots.

## Common problems

- **`ENOENT` mentions `package.json`:** the terminal is in the wrong directory.
  Use `Get-Location`, change to the repository root, and verify with
  `Get-Item package.json`.
- **The browser says the site cannot be reached:** the server terminal is not
  running, the command failed, or the browser address does not match the printed
  port.
- **The page is blank:** inspect Console for the first error and Network for
  `index.html`, JavaScript modules, and `events.json`. Do not begin by changing
  random lines.
- **Changes do not appear:** confirm you edited `labs/week-06`, save the file,
  perform a hard reload, and check the Network initiator and response again.
- **Port 8000 is already in use:** stop the older server with `Ctrl+C` in its
  terminal before starting this one.

The Turkish version of this guide is available in [`README-tr.md`](README-tr.md).
