# Curriculum Research Review, 2026

**Review date:** 18 November 2026  
**Purpose:** document the evidence behind the course-book architecture  
**Scope:** official university materials, standards, primary documentation, and
selected books that offer a useful pedagogical or professional model

## 1. Method and limits

This review asks a practical question: what should a computer-engineering student
be able to explain and build after one university course in web programming?
Ranking alone is not a sound curriculum method. Public materials differ in age,
prerequisites, semester length, and institutional purpose. The review therefore
uses highly regarded university courses as comparative cases and checks their
technical claims against standards and official documentation.

Four tests were applied to every proposed topic:

1. **Durability:** will the underlying knowledge remain useful when a library
   changes?
2. **Explanatory power:** does it help a student predict behavior and diagnose a
   failure?
3. **Professional necessity:** is it required to build a secure, accessible,
   maintainable application rather than only a demonstration?
4. **Teachability:** can a novice encounter it in a coherent dependency order and
   demonstrate mastery through an authentic task?

The result is not a collage of other syllabi. It is an original course design
whose breadth is externally checked and whose implementation choices are stated
explicitly.

## 2. Comparative university evidence

**Table 1. Comparative evidence from university courses and curricula.**

| Course or curriculum | Characteristic emphasis | What this book adopts | What this book changes |
|---|---|---|---|
| Stanford CS142, *Web Applications* | Browser facilities, JavaScript frameworks, server-side JavaScript, sessions, data, security, scalability, and deployment | A genuine full-stack arc and production concerns | More introductory networking, accessibility, and guided practice for readers starting with no web knowledge |
| Harvard CS50 Web | Project sequence across HTML/CSS, Git, Python/Django, SQL, JavaScript, testing, continuous integration and continuous delivery, scalability, and security | Milestone projects and assessment of design and style as well as correctness | JavaScript/TypeScript and Node keep one language across the stack; the underlying concepts, not Django, are transferred |
| Carnegie Mellon 17-437/637 | Server programming, Django, increasingly sophisticated individual applications, and a substantial team project | Server-side depth, software-engineering habits, authentication, transactions, deployment, and team delivery | A slower browser-first opening and a standards-based accessibility thread |
| Cornell INFO 2300 | Server-rendered sites, HTTP, relational Structured Query Language, forms, cookies, sessions, Git, containers, and professional documentation | Server-rendered comparison, relational reasoning, secure sessions, accessible forms, and professional evidence | A later single-page application path so students can compare architectures rather than inherit one by default |
| University of Washington CSE154 | Explicit modules for HTML/CSS, Document Object Model JavaScript, consuming APIs, writing services, and databases | A clear client/server separation followed by integration | PostgreSQL replaces a lightweight teaching database in the main path; testing and operations receive more depth |
| University of Helsinki Full Stack Open | Exercise-rich React, Node, testing, TypeScript, continuous integration, containers, relational databases, GraphQL, and current frameworks | Incremental exercises, automated feedback, and a growing reference application | Foundations precede React because this book does not assume prior web, database, and Git knowledge |
| MIT web.lab | Intensive build-and-iterate work with HTML, CSS, JavaScript, React, Node, databases, design, and team projects | Rapid prototype/review cycles and attention to user-interface design | A full semester supplies more conceptual explanation, explicit security, and systematic assessment |
| MDN Curriculum | A vendor-neutral baseline for semantic HTML, CSS, JavaScript, accessibility, responsive design, tools, testing, and frameworks | The front-end competency baseline and platform-first order | Server, database, authentication, operations, and computer-engineering depth are added |

The comparison reveals a stable common core: HTML, CSS, JavaScript, HTTP,
client-side interaction, server-side programming, persistent data, security, and
project work. The differences are mainly language/framework choices and assumed
prerequisites. That is why this book treats the common core as durable and the
chosen stack as a replaceable implementation of it.

## 3. Standards and professional baseline

The standards hierarchy prevents tutorial folklore from becoming textbook fact.

**Table 2. Authority hierarchy used for technical claims.**

| Authority | Role in the book |
|---|---|
| WHATWG HTML and URL standards; IETF HTTP, TLS, DNS, and QUIC specifications | Normative definitions for platform and protocol behavior |
| ECMAScript specification and MDN Web Docs | JavaScript language and browser API behavior, with MDN used for approachable explanations and compatibility context |
| W3C Web Content Accessibility Guidelines (WCAG) 2.2 and WAI-ARIA Authoring Practices | Accessibility outcomes, patterns, testing, and terminology |
| OWASP Top 10:2025, Application Security Verification Standard 5.0, and Web Security Testing Guide | Threat awareness, verifiable security requirements, and testing practice |
| Official Node.js, Express, TypeScript, React, Vite, and PostgreSQL documentation | Version-sensitive implementation guidance |
| ACM/IEEE-CS/AAAI CS2023 | Competency-based outcomes, ethics, security, and professional practice |

Accessibility and security are not chapters that repair an otherwise finished
application. Keyboard use begins with the first link and form. Trust boundaries
begin with the first browser/server diagram. Injection begins with the first
untrusted value. Dependency risk begins with the first package installation.
Authorization begins with the first protected record.

## 4. Evaluation of books and long-form teaching resources

No single commercial book is current and complete enough to serve as the source
of truth for this course. Each of the following has a narrower role.

**Table 3. Roles and limitations of selected long-form resources.**

| Resource | Best use | Editorial caution |
|---|---|---|
| Marijn Haverbeke, *Eloquent JavaScript*, 4th ed. (2024) | Free companion for language, asynchronous programming, browser programming, Node, and substantial exercises | It is a programming book, not a complete accessibility, database, security, or production course |
| Axel Rauschmayer, *Exploring JavaScript (ES2025)* | Precise modern-language reference and optional advanced reading | Too language-focused to define the whole course sequence |
| David Flanagan, *JavaScript: The Definitive Guide*, 7th ed. (2020) | Detailed language, browser, and Node reference for instructors and advanced students | Its edition date requires checking changing APIs against primary documentation |
| Andrew Hoffman, *Web Application Security*, 2nd ed. (2024) | Threat modeling, offense/defense relationships, and advanced security extensions | Security labs must remain ethical, isolated, and mapped to current OWASP requirements |
| Martin Kleppmann and Chris Riccomini, *Designing Data-Intensive Applications*, 2nd ed. (2026) | Advanced reliability, scalability, consistency, and distributed-data reading | Appropriate for extension chapters, not novice database instruction |
| University of Helsinki, *Full Stack Open* | Current exercise design and second-half enrichment | Assumes foundations that this book must teach explicitly |
| Kansas State University, CIS 526 open textbook | A useful Node/SQL/Linux full-stack comparison and openly inspectable teaching model | Its local course choices should be evaluated, not copied wholesale |

Older books can still explain enduring ideas, but code that depends on an
unsupported runtime or obsolete browser practice must never be reproduced merely
because it appears in a respected title. Primary documentation wins any technical
disagreement.

## 5. Essential improvements adopted

The audit resulted in the following non-negotiable improvements:

1. Split the complete book into five parts: foundations, browser programming,
   server and data, production engineering, and advanced systems.
2. Teach the client and server separately before tracing complete full-stack
   features across their trust boundary.
3. Introduce web servers in four passes: observe, consume, build, and operate.
4. Teach native browser and Node mechanisms immediately before the abstraction
   that simplifies them. The student should know what React, Express, and an
   object-relational mapper are doing on the student's behalf.
5. Teach JavaScript before TypeScript, the Document Object Model before React,
   SQL before a query builder or object-relational mapper, and sessions before
   token-based identity.
6. Require accessible, secure, tested behavior in every relevant laboratory.
7. Add server-rendered HTML as an explicit architecture comparison rather than
   implying that every modern application must be a single-page application.
8. Include failure as curriculum: timeouts, malformed responses, race conditions,
   unavailable dependencies, unauthorized requests, broken deployments, and
   recovery evidence.
9. Require output evidence for executable examples. Prefer generated browser
   captures or deterministic textual output, never a decorative screenshot that
   can drift from the code.
10. Keep concepts version-light, pin tested tool versions in configuration, and
    place a technical-review date beside update-sensitive material.
11. Add a diagnostic programming foundations bridge. “Web development from zero”
    and “programming from zero” are different promises; the bridge makes both
    routes honest without sacrificing the computer-engineering depth of the core.

## 6. Gap analysis of the current repository

**Table 4. Gap analysis of the current repository.**

| Area | Current evidence | Required next state |
|---|---|---|
| Web/platform foundations | Chapters 1-3, labs, solutions, quizzes, and figures are present | Preserve and periodically validate; add cross-chapter glossary/index later |
| Browser programming | Chapter 4 now covers the complete synchronous language foundation, including closures, prototypes/classes, keyed collections, standard data boundaries, modules, tests, and an extended laboratory | Continue with the Document Object Model, events/forms, asynchronous work, APIs, storage, module architecture, tooling, and TypeScript |
| Server and APIs | Not yet published | Native Node server concept, Express routing/middleware, validation, error contracts, logs, REST, and OpenAPI |
| Relational data | Not yet published | Modeling, constraints, SQL, joins, parameterization, migrations, transactions, indexes, concurrency, and query plans |
| Identity and security | Mentioned in the roadmap only | Password storage, sessions/cookies, Cross-Site Request Forgery, authorization, OAuth/OpenID Connect concepts, threat models, and negative tests |
| React/application architecture | Not yet published | Components, state, forms, routing, server state, accessibility, performance, and comparison with native/browser and server-rendered approaches |
| Quality and delivery | Build checks exist for the foundation volume | Unit/integration/end-to-end testing, continuous integration, containers, deployment, HTTPS, configuration, observability, and operations runbook |
| Advanced reference | Roadmap only | Clearly optional chapters on real time, server-side rendering, GraphQL, distributed systems, internationalization, progressive web apps, privacy, and WebAssembly |

The current foundation volume is therefore a sound beginning, not yet the complete
reference promised by the final title. Publishing thin placeholder chapters would
hide that fact and reduce quality. Each remaining chapter should be released only
when its prose, lab, complete answers, quiz explanations, code tests, output
evidence, figures, tables, references, and instructor material satisfy the same
contract.

## 7. Source links reviewed

- [Stanford CS142 course description](https://bulletin.stanford.edu/courses/2085161)
- [Harvard CS50 Web](https://cs50.harvard.edu/web/)
- [Carnegie Mellon 17-437/637 syllabus](https://www.cmu-webapps.org/static/index/syllabus.pdf)
- [Cornell INFO 2300, Fall 2025](https://classes.cornell.edu/browse/roster/FA25/class/INFO/2300)
- [University of Washington CSE154](https://courses.cs.washington.edu/courses/cse154/)
- [University of Helsinki Full Stack Open](https://fullstackopen.com/en/)
- [University of Helsinki Full Stack Open: JavaScript](https://fullstackopen.com/en/part1/java_script/)
- [MIT web.lab](https://webdevelopment.mit.edu/schedule/)
- [MDN Curriculum](https://developer.mozilla.org/en-US/curriculum/)
- [MDN JavaScript Guide](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide)
- [MDN Indexed collections](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Indexed_collections)
- [MDN Loops and iteration](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Loops_and_iteration)
- [MDN Functions reference](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions)
- [MDN var statement](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/var)
- [MDN Array reference](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array)
- [ECMAScript 2026 Language Specification](https://tc39.es/ecma262/2026/)
- [WHATWG HTML Living Standard](https://html.spec.whatwg.org/)
- [WHATWG URL Living Standard](https://url.spec.whatwg.org/)
- [IETF HTTP Semantics, RFC 9110](https://www.rfc-editor.org/rfc/rfc9110)
- [IETF TLS 1.3, RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html)
- [IETF DNS concepts and facilities, RFC 1034](https://www.rfc-editor.org/rfc/rfc1034)
- [WCAG 2.2](https://www.w3.org/TR/WCAG22/)
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [OWASP ASVS](https://owasp.org/projects/asvs)
- [OWASP Web Security Testing Guide](https://wstg.owasp.org/latest/)
- [Node.js releases](https://nodejs.org/en/about/previous-releases)
- [Node.js downloads and current LTS](https://nodejs.org/en/download)
- [Express 5 migration guide](https://expressjs.com/en/guide/migrating-5.html)
- [React versions](https://react.dev/versions)
- [TypeScript Handbook](https://www.typescriptlang.org/docs/handbook/intro.html)
- [PostgreSQL tutorial](https://www.postgresql.org/docs/current/tutorial.html)
- [PostgreSQL transactions tutorial](https://www.postgresql.org/docs/current/tutorial-transactions.html)
- [Eloquent JavaScript, 4th edition](https://eloquentjavascript.net/)
- [Harvard CS50 2026: HTML, CSS, JavaScript](https://cs50.harvard.edu/college/2026/fall/weeks/html/)
- [Stanford CS142 course information](https://web.stanford.edu/class/cs142/info.html)
- [Stanford CS142 JavaScript project](https://web.stanford.edu/class/cs142/project2.html)
- [Kansas State CIS 526 open textbook](https://textbooks.cs.ksu.edu/cis526/index.print.html)

## 8. November 2026 JavaScript-depth audit

The second audit compared the published JavaScript chapter with the ECMAScript
2026 specification, the October 2025 MDN Curriculum, current University of
Washington CSE 154 materials, Harvard CS50 2026, Stanford CS142, and University
of Helsinki Full Stack Open. The sources agree on a beginner core of variables,
values, control flow, functions, arrays, objects, debugging, browser interaction,
and project practice. Stronger references then diverge according to prerequisites:
courses that assume prior programming move quickly to the DOM or frameworks,
while a zero-start reference must explain the language mechanisms those courses
rely on.

The audit therefore added call-stack reasoning, declaration timing, closures,
higher-order functions, `this`, prototypes and classes, `Map` and `Set`, iterable
concepts, numeric precision, Unicode, dates and internationalization, JSON,
regular expressions, ECMAScript modules, strict mode, reachability, and
mutation-aware sorting. It also expanded laboratory tests, exercises, answers,
quiz coverage, and original diagrams. DOM operations, events, promises,
`fetch`, storage, dependency management, build tools, and TypeScript remain in
Chapters 5-7 because they introduce new host or project responsibilities.

The runtime baseline changed from Node.js 24 to Node.js 26 LTS after verification
against the official Node.js download channel. Version-sensitive syntax remains
constrained by the tested project configuration rather than by proposed
ECMAScript features.

### 8.1 Follow-up audit: entry points and array literacy

The 20 November follow-up compared the chapter's concrete beginner path with the
host-independent model in ECMAScript 2026, MDN's indexed-collection guidance,
the JavaScript-to-browser progression in Harvard CS50 and University of
Washington CSE 154, the array/function emphasis of Stanford CS142, and the
Node-first modern-language work in Full Stack Open. The comparison exposed two
pedagogical gaps rather than missing buzzwords.

First, a novice could see `hello.js`, `hello-browser.html`,
`hello-browser.js`, `index.html`, and `events.js` without a single architectural
map explaining which file is an entry point, which is a dependency, which host
executes it, and where its output appears. Chapter 4 now teaches those files as
three observable paths: a Node.js terminal program, a minimal browser loading
exercise, and the integrated Campus Hub module. The lab requires evidence from
all three paths.

Second, the prior array treatment introduced transformations but did not make
zero-based indexing, `length`, the final valid index, sparse holes, mutation,
copying methods, shallow identity, destructuring, or transformation result shapes
visible enough for a reader with no programming background. The revision adds
two labeled diagrams, an operation-and-mutation table, trace exercises, full
answers, and laboratory checkpoints. Advanced host topics remain in later
chapters; depth was added at the dependency where students actually need it.

### 8.2 Follow-up audit: loops, function contracts, and observable evidence

The 20 November iterative audit returned to the explicit prerequisites hidden by
many university web courses. University of Washington CSE 154 expects prior
familiarity with variables, loops, conditions, arrays, and objects; Stanford
CS142 expects broader programming maturity and moves quickly through functions,
closures, and array work. Those assumptions are appropriate for their courses
but cannot remain implicit in a reference that promises a genuine zero-start
route.

The revision therefore distinguishes every basic loop form by its controlling
information and test timing, requires an explicit termination argument, and
contrasts value iteration with property-key enumeration. The function section
now covers missing, extra, default, rest, and destructured inputs; primitive,
object, array, function, and future promise result shapes; early return and
exceptional completion; and direct, method, constructor, callback, indirect,
bound, recursive, and immediately invoked calls. `var` is taught as required
legacy literacy, including function scope, early `undefined`, redeclaration, and
its contrast with block scope and the temporal dead zone.

The examples are not transcript-only. A tested browser evidence page renders
loop traces, function result shapes, and mutating versus copying array results;
the same pure functions are verified by Node.js tests. This provides authentic
output evidence without moving DOM instruction ahead of Chapter 5.

### 8.3 December audit: asynchronous browser programming and data boundaries

The Chapter 6 audit compared the planned session with the WHATWG HTML and Fetch
Standards, ECMA-262, RFC 8259, current MDN guidance, University of Washington
CSE 154, Stanford CS142, and *Eloquent JavaScript*, fourth edition. The comparison
showed that a robust first asynchronous chapter must teach more than the syntax
of `fetch(...).then(...)`: students need an execution-order model, explicit
promise transformation rules, the distinction between transport and HTTP
failure, validation at the JSON boundary, visible interface states,
cancellation, stale-result protection, CORS ownership, and origin-scoped
storage.

The resulting chapter therefore distinguishes tasks, microtasks, rendering
opportunities, and host work; compares sequential and concurrent `await`;
classifies transport, policy, HTTP, representation, contract, application, and
cancellation outcomes; and introduces timeout, stream, concurrency-limit,
async-iteration, and cache concepts without displacing their later advanced
treatment. The Week 6 laboratory converts those ideas into inspectable browser,
Network-panel, test, and Git evidence. Server implementation remains deferred
until the Node.js and HTTP server chapters so that client and server
responsibilities remain explicit.

### 8.4 December audit: modules, tooling, and strict TypeScript

The Chapter 7 audit compared the planned transition with ECMAScript and WHATWG
module semantics, current npm, Vite, TypeScript, ESLint and Prettier documentation,
and the typed-software emphasis found in MIT Software Construction, Stanford web
courses and Full Stack Open. The resulting chapter teaches the native module
graph before bundling; separates manifest, lockfile and installed tree; treats
dependencies as executable trust decisions; and assigns formatting, linting,
type checking, testing, building and browser inspection different evidential
roles. TypeScript is taught as an erased static system, so Fetch data remains
`unknown` until runtime validation. The Week 7 laboratory verifies types, lint,
formatting, unit behavior, production build and real browser output independently.

### 8.5 December follow-up: module hosts, declarations and inspectable build evidence

The follow-up audit used the current WHATWG HTML module-processing model, MDN's
module guide, Node.js package documentation, npm dependency and SBOM guidance,
Vite's transformation model, and the TypeScript 6.0 handbook and release notes.
It also checked sequencing against MIT Software Construction and University of
Helsinki Full Stack Open. The comparison exposed four gaps: the earlier chapter
did not name the fetch/parse/link/evaluate failure phases, dependency fields and
package entry points were underexplained, build optimization terms were too easy
to collapse into “compile,” and declaration files plus host-specific module
resolution were missing from the beginner-to-professional path.

The revision closes those gaps without moving Node server implementation ahead
of Chapter 8. It adds import maps, module preloading, package dependency roles,
exports and CommonJS boundaries, dependency inventory and Software Bill of
Materials evidence, Vite pre-bundling and separate type checking, build chunks,
cache hashes and source-map policy. The TypeScript material now covers literal
widening, `satisfies`, strict null reasoning, top and bottom types, callback and
overload contracts, derived types, declarations, `@types`, TypeScript 6 global
type configuration and runtime-host resolution. A tested two-entry Vite lab and
authentic browser capture make live bindings, static constraints, generic
relationships, exhaustive state and positive/negative runtime validation visible.

## 9. Editorial conclusion

### December 2026 release audit

### Foundations clinic curriculum crosswalk

The clinic uses the curriculum breadth of the [MDN Curriculum](https://developer.mozilla.org/en-US/curriculum/),
the [Harvard CS50 Web introductory lecture](https://cs50.harvard.edu/web/notes/0/)
and the [Stanford CS 142 course archive](https://web.stanford.edu/class/cs142/)
as sequencing comparisons. Rather than bringing the server framework forward,
the lab keeps the same simple HTTP server and adds a new question at each
stage. The focus moves from workstation and HTTP evidence (0-1), to semantics
and responsive layout (2-3), to model and interface behavior (4-5), and finally
to asynchronous delivery and runtime contracts (6-7).

The [W3C Forms Tutorial](https://www.w3.org/WAI/tutorials/forms/) informs the
independent label, keyboard, and control-validity observations. The
[Fetch Standard](https://fetch.spec.whatwg.org/) distinguishes a response with
an unsuccessful status from failure to fetch. The
[MDN modules guide](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules)
and [University of Helsinki Full Stack Open TypeScript unit](https://fullstackopen.com/en/part9/)
provide the reference points for comparing JavaScript module delivery with
runtime validation at a typed boundary. Sources checked 9 December 2026.

### Orientation follow-up

The published Chapter 0 now separates package-free local delivery from
the locked dependencies needed by the full test suite. Its revision uses
[MDN's Environment Setup](https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Environment_setup)
for beginner sequencing and [Harvard CS50 Web's Git lecture](https://cs50.harvard.edu/web/notes/1/)
for the evidence boundary between editing, committing and pushing.
[Node.js release status](https://nodejs.org/en/about/previous-releases) and
[npm clean-install documentation](https://docs.npmjs.com/cli/v11/commands/npm-ci/)
were checked on 9 December 2026. The supported course range is Node 26,
not Node 24. A localhost listener serving the wrong lab can still return
a 200 response, so the orientation test checks both response metadata
and a lesson-specific content marker.

### December 2026 audit findings

The [MDN Curriculum](https://developer.mozilla.org/en-US/curriculum/) is an
appropriate entry-level comparator for Chapters 0-4. [Harvard CS50 Web](https://cs50.harvard.edu/web/)
and [Stanford CS 142](https://bulletin.stanford.edu/courses/cs-142) assume prior
programming, so their broader server, data, testing and deployment coverage
belongs in the latter parts of this book. [Full Stack Open's TypeScript module](https://fullstackopen.com/en/part9/)
provides a useful comparator for Chapters 5-7 and the transition to trusted
server-side data handling. Its framework setting is not a prerequisite here.

| Published range | Audit focus | Result or follow-up |
|---|---|---|
| 0-1 | From clean clone to a visible local page | The English readiness test now installs the lockfile before the full test suite. Carry this correction into editable Turkish orientation when the legacy pages are migrated. |
| 2-4 | Browser-visible evidence and beginner progression | The HTML, CSS and JavaScript chapter sources are present. A snippet-by-snippet output and translated-figure audit remains open. |
| 5-6 | Browser-side logic and asynchronous data | Editable chapters and tested reference labs are present. An executable-example parity walk remains open. |
| 7 | Development versus production | The build omitted a fetched fixture. A module-relative asset URL, static delivery check and genuine rendered capture now cover that failure. |
| 8 | Node.js and Express | Published with a native listener, an event API, browser traces, integration tests, and an OpenAPI contract. |
| 9-27 | Data, applications and production | Outlined for future manuscript development. |

Technical references for this change, reviewed 9 December 2026, are the
[npm clean-install documentation](https://docs.npmjs.com/cli/v11/commands/npm-ci/)
and [Vite static asset guidance](https://vite.dev/guide/assets.html).

The promise should not be “complete forever,” because web standards, runtimes,
security threats, and teaching practice continue to change. The defensible promise
is stronger: a comprehensive living reference whose durable explanations remain
stable, whose changing examples are tested and dated, and whose maintenance
process makes obsolescence visible and correctable.
