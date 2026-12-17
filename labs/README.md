# Laboratories

This course-book source repository contains both student starters and tested
reference solutions. Students work instead in the personal private repository
they create from the
[Fall 2026 coursework template](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall).
The directly discoverable student activities use `labs/week-01` through
`labs/week-08`. The separate `labs/starters/` and `labs/solutions/` trees are
maintainer resources; instructors should tell students to work in the
corresponding direct `labs/week-NN` folder.

The solutions are formative learning resources. Instructors should use fresh
private variants for graded practical assessments.

## Student coursework commands

From the root of the student's personal coursework repository, run one of these
commands and then visit `http://localhost:8000/`:

```text
npm run serve:week01
npm run serve:week02
npm run serve:week03
npm run serve:week04
npm run serve:week05
npm run serve:week06
npm run serve:week07
```

Run only one server command at a time. Use `Ctrl+C` to stop it before serving a
different week. Run `npm test` to verify the student repository structure and
local servers.

## Week 8

The [Week 8 laboratory](week-08/README.md) starts with a native HTTP listener
and then explores an Express API using the browser's Network panel. From the
repository root, run `npm run serve:week08:native` and visit
`http://127.0.0.1:8090/health`. For Express, run `npm ci`, then
`npm run serve:week08` and open `http://127.0.0.1:8091/`. Add `?lang=tr` after
the slash for the Turkish interface. Run `npm run test:week08` for the three
integration tests.

## Course-book maintainer commands

The commands below work only in the course-book source repository because its
`package.json` deliberately exposes separate starter and solution scripts.

## Orientation

The [workstation lab](orientation/README.md) is a small first exercise before
Week 1. It works without npm dependencies already installed. Use separate
terminals for the local server and the diagnostic.

## Week 1

The [bilingual HTTP journey lab](week-01-http/README.md) supplements the
static Week 1 exercise. Start it with `npm run serve:http-journey` on port
8081 to see redirects and conditional responses.

- [Starter](starters/week-01/index.html)
- [Reference solution](solutions/week-01/index.html)
- Verification: run `npm test` from the course-book repository root with Node.js
  26 LTS.
- Local preview: run `npm run serve:week01:starter` or
  `npm run serve:week01:solution`, then visit `http://localhost:8000/`.

## Week 2

The [bilingual native form receipt lab](week-02-forms/README.md) traces
the controls included in a GET or POST and a server-rendered correction.
Run `npm run serve:form-receipt` on port 8082.

- [Starter](starters/week-02/index.html)
- [Reference solution](solutions/week-02/index.html)
- Focus: semantic landmarks, accessible forms, native validation, and keyboard
  evidence.
- Local preview: run `npm run serve:week02:starter` or
  `npm run serve:week02:solution`.

## Week 3

The [bilingual layout workshop](week-03-layout/README.md) compares viewport
and container queries and isolates two causes of Grid overflow. Run
`npm run serve:layout-context` on port 8083.

- [Starter HTML](starters/week-03/index.html) and [starter CSS](starters/week-03/styles.css)
- [Reference HTML](solutions/week-03/index.html) and [reference CSS](solutions/week-03/styles.css)
- Focus: cascade layers, resilient sizing, Flexbox, Grid, responsive reflow,
  focus visibility, and reduced motion.
- Local preview: run `npm run serve:week03:starter` or
  `npm run serve:week03:solution`.

## Week 4

The [bilingual seat-request workshop](week-04-seat-check/README.md) compares
conversion, validation, and availability through the same module in Node.js
and the browser. Run `npm run serve:seat-check` on port 8084.

The [bilingual state workshop](week-04-state/index.html) compares nested
copies, early generator exit, and shared byte views. From the repository
root, run `npm run test:state-workshop` and `npm run serve:state-workshop`.
Open the printed address, or add `?lang=tr` for the Turkish view.
The same server also serves the [schedule workshop](week-04-state/schedule.html).
Open `/schedule.html` to compare Turkish search keys and two date displays.
Open `/import.html` to validate a JSON event list and see what happens when
a later record fails. Open `/rooms.html` to validate a room code, scan a
note, and trace a global regular expression. Open `/module-workshop.html` to
compare a live import and a captured number after reserving a seat.
Open `/tree-workshop.html` to count seats in a nested programme using
recursive calls and an explicit stack.
Open `/price-workshop.html` to convert decimal text to kuruş, calculate an
exact ticket total, and compare English and Turkish display formats.
Open `/ledger-workshop.html` to make reservations through a class method
and compare private state with an explicit data record.
Open `/ranking-workshop.html` to compare stable seat ordering with an
explicit tie-breaker when the input order changes.
Open `/roster-workshop.html` to reconcile registrations and completed
training with set operations and a separate display order.
Open `/preview-workshop.html` to trace an event preview's error cause
and verify that cleanup runs after both success and failure.
Open `/deadline-workshop.html` to test a closing-time comparison before,
at, and after the boundary.
Open `/handler-workshop.html` to compare callbacks that keep a shared
index, an index for one iteration, or an event identifier.
Open `/cache-workshop.html` to compare a cached seat count with the
current record after editing it in place, replacing it, or deleting the entry.
Open `/grouping-workshop.html` to compare room name, object identity,
and stable room code as grouping keys and read per-room registration totals.
Open `/lookup-workshop.html` to match event codes to a room directory,
compare scan work with indexed lookups, and inspect unresolved codes.
Open `/transition-workshop.html` to trace a skipped hour, a repeated
hour, and the elapsed time between 09:00 on consecutive dates.
Open `/edit-workshop.html` to compare omitted keys, explicit clear
instructions, and replacement values in a partial JSON update.
Open `/length-workshop.html` to measure a title in bytes, code units,
code points, and grapheme clusters and compare two preview cuts.
Open `/replacement-workshop.html` to compare the first match with all
matches, compare template and callback results, and format room-code captures.
Open `/module-order-workshop.html` to compare an early read in a
module cycle, a later call, and a shared dependency without the cycle.
Add `?lang=tr` for the Turkish view.

- The zero-start examples provide [a first Node.js file](starters/week-04/hello.js),
  [a first browser page](starters/week-04/hello-browser.html), and
  [its external JavaScript](starters/week-04/hello-browser.js).
- The cumulative laboratory provides [starter HTML](starters/week-04/index.html),
  [starter CSS](starters/week-04/styles.css), and
  [starter JavaScript](starters/week-04/events.js).
- The reference version provides [solution HTML](solutions/week-04/index.html),
  [solution CSS](solutions/week-04/styles.css),
  [solution JavaScript](solutions/week-04/events.js), and
  [automated tests](solutions/week-04/events.test.js).
- Focus: installation evidence, first execution in Node.js and a browser, values,
  bindings, explicit conversion, control flow, functions, arrays, objects,
  validation, errors, and small automated tests.
- Local preview: run `npm run serve:week04:starter` or
  `npm run serve:week04:solution`.

## Week 5

The [bilingual submission trace workshop](week-05-submit-trace/README.md)
compares native validation, in-page handling and document navigation.
Run `npm run serve:submit-trace` on port 8085.

The [bilingual keyboard-focus workshop](week-05-focus/README.md) uses real
keyboard input to trace focus during list replacement and filtering.

The [bilingual form-reset workshop](week-05-reset/README.md) compares
the values read before, during, and after a reset with the filters applied to the event list.

- [Student laboratory](week-05/index.html)
- [Maintainer starter](starters/week-05/index.html)
- [Reference solution](solutions/week-05/index.html)
- Focus: Document Object Model (DOM) selection and updates, form data,
  filtering, accessible live status, event listeners, event delegation,
  immutable state updates, and rendering from application state.
- Student preview: run `npm run serve:week05`, then visit
  `http://localhost:8000/`.
- Maintainer preview: run `npm run serve:week05:starter` or
  `npm run serve:week05:solution`.

## Week 6

The [bilingual two-tab storage workshop](week-06-storage-tabs/README.md)
uses real browser storage events to show an overwritten update and a fresh-read comparison.

The [bilingual response workshop](week-06-response/README.md) lets students
inspect headers while the body is pending, then release or cancel the read.
Run `npm run serve:response-workshop` on port 8086.

- [Student laboratory guide](week-06/README.md)
- [Student application](week-06/index.html)
- [Maintainer starter](starters/week-06/index.html)
- [Reference solution](solutions/week-06/index.html)
- [Advanced resilience laboratory](week-06/advanced-lab.md) and
  [Turkish activity](week-06/advanced-lab-tr.md)
- [Advanced reference discussion](solutions/week-06/advanced-lab-answers.md) and
  [Turkish discussion](solutions/week-06/advanced-lab-answers-tr.md)
- Focus: task and promise ordering, `async`/`await`, Fetch, JSON boundary
  validation, HTTP-versus-network failures, cancellation, stale-response
  prevention, explicit loading/empty/error/ready states, and origin-scoped local
  storage, one-use response bodies, accessible busy states, cancellation
  reasons, CORS evidence, quota failure, and deterministic asynchronous tests.
- Student preview: run `npm run serve:week06`, then visit
  `http://localhost:8000/`.
- Maintainer preview: run `npm run serve:week06:starter` or
  `npm run serve:week06:solution`.
- Automated reference checks: run `npm run test:week06`.

## Week 7

- [Student laboratory guide](week-07/README.md)
- [Student application](week-07/index.html)
- [Student concept-evidence page](week-07/concepts.html)
- [English extension laboratory](week-07/EXTENSION-LAB.md)
- [Turkish extension laboratory](week-07/EXTENSION-LAB-tr.md)
- [Maintainer starter](starters/week-07/index.html)
- [Reference solution](solutions/week-07/index.html)
- [Instructor extension answer guide](solutions/week-07/EXTENSION-LAB-ANSWER.md)
- Focus: native ECMAScript module graphs, package metadata and lockfiles,
  dependency trust, Vite development and production paths, formatting, linting,
  strict TypeScript, narrowing, discriminated unions, generics, typed DOM
  boundaries, runtime validation of unknown JSON, tests, and build evidence.
- Student preview: run `npm run serve:week07`, then visit
  `http://127.0.0.1:8000/`.
- Maintainer preview: run `npm run serve:week07:starter` or
  `npm run serve:week07:solution`.
- Complete reference gate: run `npm run test:week07`.

## Foundations clinic

Use the [bilingual Campus Hub investigation](foundations-clinic/README.md)
alongside Chapters 0-7. From the repository root, run `npm run serve:clinic`
and open `http://127.0.0.1:8078/`. Run `npm run test:clinic` for the independent
file delivery, data-boundary, and model checks.
