# Session 7 - Modules, Tooling, and TypeScript

The Campus Hub now contains enough JavaScript that one file would hide important
boundaries. Event data has a shape. Network data is uncertain. Rendering depends
on validated domain objects. Tests need pure functions without starting the
browser. A production release needs files that are optimized and reproducible.

This chapter turns that growing program into an explicit engineering system. We
begin with native ECMAScript modules, because a build tool should not be magic.
We then examine package metadata, the npm command-line client and dependency
trust. Only after those foundations do we introduce Vite, static analysis,
formatting, source maps, and TypeScript. The Week 7 laboratory migrates Campus
Hub to strict TypeScript while preserving the runtime checks learned in Chapter
6.

## Session map

**Table 7.1 - Chapter sequence and inspectable evidence**

| Stage | Central question | Evidence |
|---|---|---|
| module graph | Which file depends on which exported name? | imports, exports, Network panel |
| package project | What records commands and third-party code? | `package.json`, lockfile, installed tree |
| toolchain | Which tool transforms, checks, formats, tests, or builds? | separate command results |
| TypeScript | Which invalid combinations can be rejected before execution? | editor and `tsc` diagnostics |
| runtime boundary | How is unknown JSON proved safe enough to use? | type guard and negative test |
| production build | What will actually be deployed? | `dist/` assets and preview |
| laboratory | Can the complete feature be explained and reproduced? | browser output, tests, build, Git diff |

## Prerequisites

You should be able to import a JavaScript module, work with objects, arrays,
functions and promises, render Document Object Model (DOM) elements, use
`fetch`, distinguish HTTP failure from invalid JSON, and run npm scripts from
the repository root. Chapter 4 introduced module syntax; this chapter explains
the complete loading, packaging and tooling model.

## Learning outcomes

After completing this session, you will be able to:

1. design and trace a native ECMAScript module graph;
2. distinguish named, default, namespace, dynamic and type-only imports;
3. explain module scope, strict behavior, single evaluation, live bindings,
   cycles, specifier resolution and top-level `await`;
4. distinguish a project, package, module, dependency and registry;
5. read `package.json` and `package-lock.json`, apply semantic-version ranges,
   and choose between `npm install` and `npm ci`;
6. assess dependency risk instead of treating installation as a harmless copy;
7. distinguish a development server from a production build and explain Hot
   Module Replacement (HMR), environment values and source maps;
8. assign formatting, linting, type checking, tests and builds their separate
   responsibilities;
9. use TypeScript inference, annotations, unions, literal types, interfaces,
   generics, narrowing and strict compiler options;
10. validate `unknown` data at runtime and use exhaustive state handling; and
11. migrate and verify the typed Campus Hub module graph.

---

# 1. A module makes a boundary visible

A module is a source file with its own scope and an explicit public interface.
An `export` makes a binding available to other modules. An `import` declares a
dependency on that exported binding. This is more than file organization: it
lets a reader answer “where does this value come from?” without searching every
global name in the page.

Figure 7.1 shows the Week 7 graph. Arrows point from an importing module to the
module it depends on. `main.ts` is the browser entry module; it coordinates the
DOM and network but delegates data validation and domain calculations.

<!-- figure:module-graph-resolution -->

The graph in Figure 7.1 is loaded as one cooperating program. The files are not
alternative implementations. Each module owns a smaller responsibility, and
the browser or build tool follows the import edges from the entry.

## 1.1 Named exports describe a stable vocabulary

```js
// model.js
export function seatsRemaining(event) {
  return Math.max(0, event.capacity - event.registered);
}

export const fullThreshold = 0;
```

```js
// main.js
import { seatsRemaining, fullThreshold } from "./model.js";
```

The braces mean “import these named exports.” The local spelling must match
unless it is deliberately renamed:

```js
import { seatsRemaining as remaining } from "./model.js";
```

Named exports work well when a module exposes several related operations. Tools
and readers can identify the imported names directly. A default export permits
one import under any local name:

```js
export default function createEventCard(event) { /* ... */ }
import makeCard from "./card.js";
```

Default exports are valid, but the freedom to rename them can make large-scale
search and automatic refactoring less direct. This book prefers named exports
for reusable domain operations and uses a default only when a module genuinely
has one obvious primary value.

## 1.2 Namespace imports and aggregation modules

`import * as model from "./model.js"` creates a module namespace object, so the
caller writes `model.seatsRemaining(event)`. This can clarify the owner when
names would otherwise collide, but it should not become a substitute for a
deliberate interface.

A “barrel” module re-exports names from several files. It can shorten public
imports but can also conceal cycles and make the real dependency graph harder to
see. Use it at a stable package boundary, not automatically in every folder.

## 1.3 Module loading differs from classic scripts

In HTML, the module entry is explicit:

```html
<script type="module" src="./main.js"></script>
```

**Table 7.2 - Classic script and module-script behavior**

| Property | Classic script | Module script |
|---|---|---|
| top-level scope | may create global properties | module-local |
| language mode | non-strict unless requested | strict automatically |
| loading | depends on attributes and position | deferred by default |
| dependencies | hidden in runtime code or globals | declared by imports |
| cross-origin fetch | classic script rules | CORS-enabled module fetch |
| duplicate reference | may execute repeatedly | one module instance per resolved URL in a graph |

Do not open a module page by double-clicking `index.html`. A `file:` URL does not
provide the same origin and HTTP behavior as a development server. Serve the
project, open the displayed `http://127.0.0.1:8000/` address, and inspect the
Network panel to see every module request.

## 1.4 Specifiers are resolved, not guessed

The string after `from` is a module specifier. In a browser, `./model.js` is a
relative URL resolved against the importing module's URL. `/src/model.js` is
root-relative. A full URL is absolute. A bare specifier such as `date-fns` needs
an import map or a tool that understands package resolution; a browser does not
search `node_modules` merely because the folder exists.

Figure 7.2 separates the spellings and the resolver that gives each one meaning.

<!-- figure:module-specifier-resolution -->

Include browser file extensions in native relative imports. A bundler may accept
extensionless imports, but code should not accidentally depend on a tool rule
that native browsers do not share.

## 1.5 Live bindings, single evaluation and side effects

Imports are live read-only views of exported bindings, not copied snapshots.
If an exporting module changes an exported `let`, importers observe its current
value. Importers cannot assign to the imported name.

A resolved module is evaluated once for a particular module graph, even when
several importers depend on it. Top-level work is therefore a side effect shared
by all importers. Keep most modules declarative: export functions and data; let
the entry module start listeners, requests and rendering. This makes tests
predictable.

## 1.6 Cycles and evaluation order

If `a.js` imports `b.js` while `b.js` imports `a.js`, the graph contains a cycle.
Cycles are supported, but a binding can be observed before its initialization,
and top-level execution becomes difficult to reason about. A cycle often signals
that two modules share a missing lower-level abstraction. Move shared types or
pure functions into a third module rather than relying on fragile order.

## 1.7 Dynamic import and top-level await

Static imports are discovered before evaluation and support analysis and
optimization. `import("./details.js")` is an expression that returns a promise;
use it when code is genuinely optional or should be loaded after a user action.
Handle its rejection like any other asynchronous boundary.

Top-level `await` is permitted in modules. It delays evaluation of dependent
modules, so one slow operation can hold an entire branch of the graph. Prefer an
explicit loading state in the entry module when users need progress or recovery.

## 1.8 Loading is a pipeline, not one indivisible action

When the browser encounters a module entry, it does more than download one file.
It resolves the entry URL, fetches the source using module-fetch rules, parses
its syntax, discovers static dependencies, resolves and fetches those modules,
connects imported names to exported bindings, and finally evaluates the graph in
dependency order. Teachers will often abbreviate these steps as **load, link and
evaluate**. The shorter model is useful if its limit is clear: loading includes
resolution, network retrieval and parsing, while linking connects the bindings
before ordinary top-level statements run.

This explains several otherwise puzzling observations.

- A `404 Not Found`, an incorrect JavaScript media type, or a Cross-Origin
  Resource Sharing (CORS) rejection can stop the graph before evaluation.
- A syntax error in a dependency can prevent the entry module from running even
  if the entry file itself is correct.
- A missing named export is a linking error: the requested file may have arrived,
  yet the graph cannot connect the requested binding.
- An exception in top-level code is an evaluation failure. Earlier phases may
  have succeeded, which is why the Network panel alone does not finish the
  diagnosis.

Inspect the first failed request and the first Console diagnostic together. A
green `200` response proves only that bytes arrived; it does not prove that the
bytes parsed, linked or evaluated successfully.

Section 9.1 lets you try these boundaries in a native browser module
graph and observe exactly when the selected module starts to run.

## 1.9 Import maps name browser dependencies deliberately

Native browser imports normally need URL-like specifiers. An **import map** is a
JSON object in HTML that maps a bare or prefixed specifier to a URL.

```html
<script type="importmap">
{
  "imports": {
    "campus-model": "./model.js",
    "campus/": "./modules/"
  }
}
</script>
<script type="module" src="./main.js"></script>
```

Now `import { seatsRemaining } from "campus-model"` resolves to `./model.js`,
while `import "campus/cards.js"` uses the prefix mapping. Put the import map
before module scripts that rely on it. It changes resolution; it does not install
a package, verify integrity, transpile TypeScript or make a server dependency
safe for the browser. A build tool may provide a different package-resolution
system, so always identify the host whose rules are being taught.

## 1.10 Preloading, side-effect imports and non-JavaScript modules

`<link rel="modulepreload" href="./model.js">` can ask the browser to fetch and
prepare a known module before the normal graph discovery reaches it. Preload is
a performance hint, not a replacement for `import`, and indiscriminate hints can
waste bandwidth. Measure a genuine loading problem before adding them.

`import "./telemetry.js"` is a side-effect import: it requests evaluation without
binding an exported name. Use this form for a file whose documented purpose is
registration or initialization. Hidden side effects make testing, tree shaking
and ordering harder, so they should be rare and named clearly.

Modern hosts can also support module types beyond JavaScript. For example, JSON
module imports use an import attribute in supporting environments:

```js
import settings from "./settings.json" with { type: "json" };
```

Support and exact host rules are update-sensitive. This course continues to use
`fetch` plus runtime validation for external JSON because it makes the trust
boundary visible. The essential principle is stable: a specifier has meaning
only through the active host's resolver, and successful resolution still does
not prove that imported data satisfies the application's contract.

---

# 2. Packages, npm and reproducibility

The Node Package Manager command-line client is normally written as **npm**; the
product name is not treated as an abbreviation in current npm documentation. A
package is a directory described by package metadata. A module is one unit of
code. A project may be a private package and may depend on many other packages.
A registry is a service that distributes package versions and metadata.

## 2.1 `package.json` is a project contract

The root `package.json` records identity, privacy, module interpretation,
commands, dependencies and supported runtime range. It is not an executable
installer by itself.

```json
{
  "name": "web-programming-coursework-2026-fall",
  "private": true,
  "type": "module",
  "scripts": {
    "typecheck:week07": "tsc -p labs/solutions/week-07/tsconfig.json",
    "build:week07": "vite build labs/solutions/week-07"
  }
}
```

`private: true` prevents an accidental publication through npm. `type: module`
tells Node.js to interpret `.js` files in this package as ECMAScript modules.
Scripts give a project-local, reviewable command vocabulary. `npm run build:week07`
runs the locally installed tool version, not an unknown global copy.

## 2.2 The manifest, lockfile and installed tree are different

Figure 7.3 shows three related artifacts. The manifest states allowed direct
dependencies. The lockfile records the resolved dependency graph and integrity
metadata. `node_modules` is a generated installed tree and should not be edited
or committed.

<!-- figure:package-lock-install -->

**Table 7.3 - Package artifacts and their responsibilities**

| Artifact | Commit? | Human-edited? | Purpose |
|---|---:|---:|---|
| `package.json` | yes | yes | declared commands, direct requirements and metadata |
| `package-lock.json` | yes | normally npm-managed | exact resolution and integrity evidence |
| `node_modules/` | no | no | local generated installation |
| `dist/` | policy-dependent | no | generated deployable build output |

Deleting the lockfile is not a neutral cleanup: it asks npm to resolve the
dependency ranges again and can select different transitive versions.

## 2.3 Semantic Versioning expresses compatibility claims

Semantic Versioning (SemVer) writes `major.minor.patch`. A patch release should
repair compatible behavior; a minor release may add compatible behavior; a
major release may break the public contract. This is a publisher's claim, not a
mathematical guarantee.

**Table 7.4 - Common npm version specifications**

| Specification | Typical meaning for `1.4.2` | Teaching use |
|---|---|---|
| `1.4.2` | exactly that version | reproducible course toolchain |
| `~1.4.2` | compatible patch releases below `1.5.0` | accept fixes within a minor line |
| `^1.4.2` | releases below `2.0.0` | accept compatible minor and patch releases |
| `>=1.4.2 <2` | explicit interval | make the accepted boundary visible |
| `latest` or `*` | moving target | avoid in assessed reproducible work |

For `0.x` packages, caret behavior is narrower because the major version has not
reached 1. Always inspect the resolved lockfile rather than reasoning from the
range alone.

## 2.4 `npm install` and `npm ci` answer different questions

Use `npm install` while intentionally changing dependencies; it may update the
manifest and lockfile. Use `npm ci` in a clean, automated or grading environment;
it requires a compatible lockfile, removes the existing installed tree, and
recreates it without rewriting the lock. A successful install proves that npm
constructed a tree, not that the application is correct.

Before either command, verify the current directory:

```powershell
Get-Location
Get-ChildItem package.json, package-lock.json
npm ci
```

If npm reports `ENOENT` for `C:\Users\Mahyar\package.json`, it searched the home
directory. Change to the cloned repository root and verify the file before
running the project command.

## 2.5 Every dependency is code you decide to trust

Installation can execute lifecycle scripts, and installed code can run with the
permissions of the development account. Evaluate need, maintenance, ownership,
license, transitive size, release history, known advisories and replacement cost.
Prefer a small standard-library solution when it is clearer than a dependency.

Figure 7.4 treats supply-chain review as a gate, not an afterthought.

<!-- figure:dependency-trust-gate -->

`npm audit` is one evidence source, not a guarantee. A zero-vulnerability report
does not prove trustworthy behavior; a reported issue still requires version,
reachability and impact analysis. Review lockfile changes in the same commit as
the manifest change. Never place passwords, tokens or private keys in package
metadata, front-end source or a `VITE_` environment value.

## 2.6 Dependency fields describe different relationships

Placing every package under one heading hides deployment and compatibility
decisions. Table 7.5 distinguishes the common relationships.

**Table 7.5 - npm dependency fields and the question each one answers**

| Field | Question | Campus Hub example |
|---|---|---|
| `dependencies` | Must the deployed application have this package at runtime? | a server validation library used by production code |
| `devDependencies` | Is it needed only to develop, check, test or build? | TypeScript, ESLint, Prettier and Vite in this static lab |
| `peerDependencies` | Must the consuming project supply a compatible host library? | a reusable plugin designed for a range of Vite versions |
| `optionalDependencies` | May installation continue when this package cannot be installed? | a platform-specific enhancement with a documented fallback |

The field does not determine whether code is trustworthy. It records how the
project expects the dependency to participate. Front-end production code is
often bundled from a package listed as a development dependency; conversely, a
server's runtime dependency must be available where the server starts. Judge the
field from the deployment architecture, not from the package's popularity.

## 2.7 A package exposes an interface, not its entire folder

For a package author, `exports` can define public entry points and prevent
consumers from depending on private files. `imports` can define package-internal
aliases whose keys begin with `#`. Conditional exports may select different
entry points for environments such as ESM and CommonJS. These features are
powerful, but an incorrect condition can make a package work in one tool and fail
in another.

Node.js and a browser bundler are different hosts. The root package's
`"type": "module"` tells Node how to interpret `.js`; it does not change a
browser's HTML loading rules. CommonJS uses `require` and `module.exports` and
still appears in the npm ecosystem. Vite can adapt many CommonJS dependencies
during development, but application source should use one intentional module
model. Chapter 8 revisits the boundary when Node executes the server.

## 2.8 Inspect and maintain the graph with evidence

The following read-only commands answer different maintenance questions.

```powershell
npm ls --depth=0
npm explain typescript
npm outdated
npm audit
npm sbom --sbom-format cyclonedx
```

`npm ls` shows the installed top-level tree. `npm explain` reports why a package
is present. `npm outdated` compares installed, wanted and registry versions.
`npm audit` compares the graph with advisory data. `npm sbom` produces a Software
Bill of Materials (SBOM), an inventory for later security and licensing work.
None of these commands decides whether an upgrade is correct. Read release
notes, run the complete evidence pipeline, and review the manifest and lockfile
diff together.

Lifecycle scripts deserve special attention because installation may execute
them. `npm ci --ignore-scripts` can reduce that execution in a deliberately
designed environment, but packages that legitimately build native components
may then be incomplete. A security flag is not a ritual; document the threat it
addresses and the functionality it changes.

---

# 3. A toolchain is a sequence of separate claims

A development tool should answer a named question. When all tools are called
“the compiler,” students cannot tell which failure to investigate.

**Table 7.6 - Tools, questions and evidence**

| Tool or stage | Question it answers | It does not prove |
|---|---|---|
| formatter | Does source follow the shared layout convention? | correctness |
| linter | Does syntax or a code pattern violate configured rules? | runtime behavior |
| TypeScript checker | Are statically visible value uses compatible? | external data validity |
| unit test | Does a tested behavior hold for these inputs? | all inputs or browser integration |
| Vite dev server | Can the development graph be served and updated? | production build correctness |
| production build | Can deployable assets be generated? | application requirements |
| browser inspection | Does the integrated interface behave here? | every browser and user |

Figure 7.5 shows these as complementary evidence lanes, not substitutes.

<!-- figure:toolchain-evidence-lanes -->

## 3.1 Vite development and build modes

Vite is a development server and build tool. During development it serves an
entry HTML document, transforms requested modules when necessary, and supports
Hot Module Replacement (HMR), which updates accepted modules without always
reloading the entire page. For production, `vite build` follows the asset graph
and emits optimized static assets.

<!-- figure:vite-dev-build -->

The two columns in Figure 7.6 are different paths through the same source. The
development server optimizes feedback; the production build optimizes deployment.
Always inspect both.

```powershell
npm run serve:week07:solution
# Keep this server terminal running. Open http://127.0.0.1:8000/ in a browser.
```

In a second terminal, still at the repository root:

```powershell
npm run build:week07
```

The first terminal owns the long-running server process. The second remains
available for tests and builds. They are ordinary terminals distinguished by
their current jobs.

## 3.2 Environment values in browser code are public

Vite replaces supported `import.meta.env` values during transformation. Values
with the configured public prefix, normally `VITE_`, can be embedded in browser
assets and read by anyone who downloads them. They are configuration, not
secrets. A server-side secret belongs in a server environment and must never be
sent to the browser. Chapter 8 introduces that server boundary.

## 3.3 Source maps connect generated code to authored code

A source map records relationships between generated positions and original
source positions. Developer Tools can use it to display a TypeScript line while
the browser executes JavaScript. It does not cause TypeScript to run in the
browser, and it may reveal source details. Decide deliberately whether production
maps are public, private for error analysis, or omitted.

## 3.4 Linting and formatting should not fight

Prettier decides layout. ESLint analyzes configured code patterns. Keep
formatting rules out of the linter when they duplicate the formatter. Run both
in the repository so every contributor uses the same configuration.

```powershell
npm run format:week07:check
npm run lint:week07
```

Read the first diagnostic completely: file, line, rule, observed construct and
expected repair. Do not silence a rule until you can explain why the exceptional
code is safer or clearer.

## 3.5 Transforming, transpiling, bundling and minifying are different

These verbs are often collapsed into “compile,” but they describe different
changes.

- A **transform** rewrites source into another representation. Removing
  TypeScript syntax is one transform.
- **Transpiling** conventionally means source-to-source translation between
  related language levels, such as newer JavaScript syntax to an older target.
- **Bundling** follows the module and asset graph and emits one or more deployable
  chunks. One bundle is not always desirable; dynamic imports can create useful
  split points.
- **Tree shaking** removes exports that static graph analysis proves unused. It
  is limited by side effects and dynamic behavior.
- **Minification** reduces transmitted size by rewriting names and syntax while
  preserving behavior.

A hashed filename supports cache invalidation: when content changes, the name
changes, so a long-lived cached old asset does not masquerade as the new build.
Compression such as Brotli or gzip is normally a server/CDN transfer concern and
is distinct from minification.

## 3.6 Vite accelerates development without replacing the browser model

Vite rewrites bare package imports to browser-loadable URLs and pre-bundles
dependencies for development efficiency. It can apply HMR to an accepted module
boundary so an edit appears without a full page reload. HMR is development
machinery, not application state persistence. A module with top-level listeners
or mutable singletons can behave differently across updates if cleanup is not
designed.

Vite transforms TypeScript syntax but deliberately does not type-check the whole
program. Transpilation can operate on one requested file; type checking needs the
module graph. This is why `vite build` and `tsc --noEmit` remain separate gates.

## 3.7 Assets, public base paths and source-map policy

An imported image joins the build graph and can be fingerprinted or inlined. A
file in Vite's public directory is copied under its stable name and should be
used only when the application truly needs that stable URL. The deployment
`base` must match the subpath from which the site is served; otherwise a correct
build can request assets from the wrong root.

Development source maps favor diagnosis. Production maps require a policy. A
public map helps users debug but can disclose original source and comments. A
private map can be uploaded to an authorized error service without being served
to every browser. No map makes production stack traces harder to interpret.
Choose deliberately and test the deployed artifact, not only the development
server.

---

# 4. TypeScript checks JavaScript before it runs

TypeScript is JavaScript plus a static type system and associated tooling. The
checker analyzes source. A transformer removes type-only syntax and produces
JavaScript. The browser executes that JavaScript. Figure 7.7 makes the separation
explicit.

<!-- figure:typescript-erasure -->

This distinction prevents two common errors. First, an interface does not create
a runtime object. Second, annotating a Fetch result does not validate the server's
bytes. Types can describe a contract, but runtime evidence must establish that an
external value satisfies it.

## 4.1 Inference first, annotation at boundaries

```ts
const title = "Accessible Web Studio"; // inferred string
const capacity = 36;                   // inferred number
const categories = ["academic", "community", "career"] as const;
type Category = (typeof categories)[number];
```

The `as const` assertion preserves literal values and readonly structure. The
derived `Category` is the union `"academic" | "community" | "career"`. Prefer
inference for obvious local values. Add annotations where they document a public
function, object contract, ambiguous empty collection or external boundary.

## 4.2 Primitive, collection, tuple and object types

TypeScript's everyday types include `string`, `number`, `boolean`, `bigint`,
`symbol`, `null` and `undefined`. Arrays can be written `EventRecord[]` or
`Array<EventRecord>`. A tuple such as `readonly [number, number]` has fixed
positions with distinct meaning; it is not merely a short array.

```ts
interface EventRecord {
  readonly id: string;
  title: string;
  category: Category;
  capacity: number;
  registered: number;
  location?: string;
}
```

`readonly` prevents assignment through this reference during checking; it does
not freeze the runtime object. `location?` means the property may be absent. With
`exactOptionalPropertyTypes`, absence is not automatically equivalent to an
explicit `undefined` value.

## 4.3 Type alias or interface?

Both can describe object shapes. Interfaces support declaration merging and are
often clear for extendable object contracts. Type aliases can name unions,
tuples, primitives and computed types. Choose for meaning and team convention,
not because one is universally “better.” This chapter uses interfaces for event
records and type aliases for unions.

## 4.4 Function inputs, outputs and exceptional completion

```ts
function seatsRemaining(event: EventRecord): number {
  return Math.max(0, event.capacity - event.registered);
}

function announce(message: string): void {
  console.info(message);
}

function fail(message: string): never {
  throw new Error(message);
}
```

`void` says callers should not use a meaningful returned value. `never` describes
a point that cannot complete normally. An `async` function returning an event
array has the type `Promise<readonly EventRecord[]>`, because every `async`
function returns a promise.

Callback types should name both input and result:

```ts
type EventPredicate = (event: EventRecord) => boolean;
```

## 4.5 Unions require narrowing

A union value may be one of several types. Code may use only operations safe for
every member until evidence narrows the possibilities.

```ts
function messageOf(error: unknown): string {
  if (error instanceof Error) return error.message;
  if (typeof error === "string") return error;
  return "Unknown failure";
}
```

`typeof`, equality checks, `in`, `instanceof`, truthiness checks and user-defined
type predicates can narrow. Truthiness is dangerous when `""`, `0` or `false`
is a valid value; test the intended condition directly.

## 4.6 `unknown`, `any` and assertions are not synonyms

`unknown` accepts any value but requires evidence before use. `any` disables
checking and allows mistakes to spread. A type assertion such as `value as
EventRecord` tells the checker to trust the programmer; it performs no runtime
test. Use assertions only when another invariant really supplies the missing
evidence, and keep them narrow.

## 4.7 Discriminated unions model legal states

```ts
type LoadState =
  | { kind: "loading" }
  | { kind: "ready"; events: readonly EventRecord[] }
  | { kind: "empty" }
  | { kind: "error"; message: string };
```

The literal `kind` discriminates the alternatives. A ready state must carry
events; an error state must carry a message; contradictory flags such as
`isLoading: true` and `error: "failed"` cannot be constructed accidentally.
Figure 7.8 shows narrowing along the legal paths.

<!-- figure:discriminated-union -->

An exhaustive `switch` sends the impossible remainder to a function accepting
`never`. If a new state is added later, the checker identifies every switch that
must be updated.

## 4.8 Structural typing and excess-property checks

TypeScript compares compatible structure rather than requiring a declared class
identity. An object with at least the required properties can satisfy an
interface. Fresh object literals receive additional excess-property checks that
often catch misspellings, but structural compatibility does not mean arbitrary
runtime objects have been validated.

## 4.9 Generics preserve relationships

A generic represents a type relationship across inputs and outputs:

```ts
function indexBy<T, K extends PropertyKey>(
  values: readonly T[],
  keyOf: (value: T) => K,
): Map<K, T> {
  return new Map(values.map((value) => [keyOf(value), value]));
}
```

`T` is the item type. `K` is constrained to a legal property key. If the caller
passes events and selects `event.id`, the result becomes `Map<string,
EventRecord>`. A generic is useful when it preserves such a relationship; a
function that always returns `string` does not need a decorative type parameter.

## 4.10 Utility and indexed types

`keyof T` forms a union of known property keys. `T[K]` selects a property's type.
Standard utilities such as `Pick`, `Omit`, `Partial`, `Required`, `Readonly`,
`Record`, `Parameters`, and `ReturnType` derive types from an existing source.
Use them when the derived relationship is clearer than a duplicated interface.
`Partial<EventRecord>` is not automatically a safe update command: business
rules may forbid changing `id` or require related fields together.

## 4.11 DOM and asynchronous types

`document.querySelector` may return `null`; the selector string does not prove an
element exists. A helper can establish the invariant once:

```ts
function requireElement<T extends Element>(selector: string): T {
  const element = document.querySelector<T>(selector);
  if (!element) throw new Error(`Required element not found: ${selector}`);
  return element;
}
```

The generic type is still a programmer-supplied expectation. If `#reload` points
to a link instead of a button, the browser does not inspect the generic argument.
Prefer selectors and runtime checks that make the assumption reviewable.

## 4.12 Widening, literal types, `as const` and `satisfies`

`let category = "academic"` is normally widened to `string` because the value may
be reassigned. A `const` binding can retain a narrower literal in more contexts.
`as const` preserves literal members and readonly structure. The `satisfies`
operator checks compatibility without replacing the useful inferred type:

```ts
const view = {
  category: "academic",
  pageSize: 6,
} as const satisfies { category: Category; pageSize: number };
```

An annotation answers “treat this value as this declared type.” `satisfies`
answers “verify that this inferred value conforms to this constraint.” An
assertion answers “trust me.” These are not interchangeable, and only the first
two ask the checker to prove compatibility.

## 4.13 Optionality, nullability and precise fallback operators

With strict null checks, `string`, `string | undefined`, and `string | null` are
different contracts. Optional chaining, `event.location?.toUpperCase()`, stops
only when the left side is `null` or `undefined`. Nullish coalescing,
`location ?? "To be announced"`, preserves meaningful falsy values such as `""`
or `0`; `||` does not. Decide whether absence, explicit `null`, an empty string
and zero have different domain meanings before choosing an operator.

Intersections combine requirements: `EventRecord & { distanceKm: number }`
requires both structures. An impossible intersection can reduce a property to
`never`; more type syntax does not rescue a contradictory domain model.

## 4.14 `unknown` is the safe top; `never` marks an impossible remainder

Any value can be assigned to `unknown`, but an unknown value cannot be used until
evidence narrows it. `never` sits at the opposite end: it represents no possible
value and is useful for unreachable code and exhaustiveness. `any` is neither a
safe top nor a useful bottom; it opts out and can flow unsafely in both
directions.

Catch variables should be treated as `unknown`. A thrown value is not required
to be an `Error`. Use `instanceof Error`, a primitive check, or a boundary helper
before reading `.message`.

## 4.15 Overloads, callbacks and function compatibility

Use a union parameter when one implementation treats alternatives similarly.
Use overload signatures only when different input shapes imply different return
types that callers need to see. The implementation signature must safely handle
every overload and is not itself the public calling interface.

Callback return values have a special practical rule: a function that returns a
value may be accepted where a `void`-returning callback is expected, because the
caller promises to ignore the result. That does not mean an explicitly declared
`(): void` value can later be used as though it returned data. Keep event-handler
contracts and data-transform contracts separate.

## 4.16 Type derivation scales better than duplicated declarations

Indexed access, `keyof`, mapped types, conditional types and template-literal
types let one contract derive another:

```ts
type EventKey = keyof EventRecord;
type EventId = EventRecord["id"];
type EditableEvent = Pick<EventRecord, "title" | "category" | "description">;
type FieldErrors<T> = { [K in keyof T]?: string };
type ChangeEventName = `event:${"created" | "updated" | "deleted"}`;
```

These tools are valuable when they preserve a real relationship. If a computed
type takes longer to understand than the small contract it replaces, name an
intermediate type or write the contract directly. Type-level cleverness has a
maintenance cost.

## 4.17 Declaration files connect JavaScript libraries to the checker

A `.ts` file can contain types and executable implementation. A `.d.ts`
declaration file describes types and values but emits no JavaScript. TypeScript
ships declaration libraries for JavaScript and browser APIs. A package may bundle
its own declarations; otherwise community declarations may be installed from
the `@types` scope, such as `@types/node`.

Declaration files are promises about runtime code, not runtime checks. An
incorrect declaration can make unsafe code look valid. TypeScript 6 also makes
global type packages explicit through the `types` compiler option; Week 7 lists
`"node"` because its tests and Vite configuration use Node APIs. Browser DOM
types come from `lib`, not from `@types/node`.

## 4.18 TypeScript resolution must model the runtime host

The checker must find a declaration for an import and predict whether the emitted
specifier will work where the JavaScript runs. `moduleResolution: "Bundler"`
matches this Vite application: it understands package `exports` while allowing
specifier forms a bundler resolves. A Node-only application may need `NodeNext`
rules instead. TypeScript does not generally rewrite import specifiers on your
behalf. “The editor found the type” and “the runtime found the module” are
related but separate claims.

Avoid boxed types `String`, `Number`, `Boolean`, `Symbol` and `Object` for normal
values; use lowercase primitives and precise object shapes. Prefer literal unions
over enums when a small set of serializable string values already expresses the
domain. Enums remain part of the language, but they add runtime representation
and interoperation decisions that a union may not need.

---

# 5. Runtime data must earn its type

`response.json()` parses JSON and returns a JavaScript value. The server, cache,
proxy or fixture may return a different shape. Assign the value to `unknown`,
then validate it.

```ts
function isRecord(value: unknown): value is Record<string, unknown> {
  return typeof value === "object" && value !== null;
}

function isEventRecord(value: unknown): value is EventRecord {
  return isRecord(value)
    && typeof value.id === "string"
    && typeof value.title === "string"
    && typeof value.capacity === "number";
}
```

The return type `value is EventRecord` is a type predicate. It connects a runtime
boolean test to control-flow narrowing. It does not make an incomplete predicate
correct; every property and invariant the application relies on must be checked.

Figure 7.9 shows the trust transition. Parse changes representation, validation
establishes an application contract, and only then may domain and rendering code
accept `EventRecord[]`.

<!-- figure:unknown-validation-boundary -->

For complex schemas, a well-maintained validation library can generate detailed
errors and avoid hand-written drift. The architectural rule remains unchanged:
types inside the program do not validate bytes outside it.

## 5.1 Validation should report where and why a value failed

A boolean predicate is sufficient for narrowing but weak for user support. A
production parser should identify a path such as `events[2].capacity`, the
expected contract, and the observed kind without echoing confidential payloads.
Nested objects, arrays, dates, numeric ranges, cross-field invariants and unknown
extra properties all need an explicit policy.

Parsing and coercion are different. Converting `"36"` to `36` may be appropriate
for an HTML form boundary; silently coercing a malformed service response can
hide a broken API contract. Validate structure first, then normalize only where
the domain permits it. A schema library can infer static types, but the schema
must still be reviewed, tested with valid and invalid fixtures, and versioned
with the API contract.

## 5.2 Validation, sanitization and authorization solve different problems

Validation asks whether data matches a contract. Sanitization changes or removes
unsafe content for a particular sink. Authorization asks whether the current
actor may perform an operation. Valid event JSON is not automatically safe HTML,
and a valid identifier does not grant permission. Keeping these responsibilities
separate prevents “we validated it” from becoming a false security conclusion.

---

# 6. Configure one environment deliberately

`tsconfig.json` describes the program the checker should analyze. Copying an
unexplained configuration can combine incompatible assumptions.

**Table 7.7 - Important Week 7 compiler options**

| Option | Decision expressed |
|---|---|
| `target: ES2023` | JavaScript language level assumed after transformation |
| `lib: [ES2023, DOM, DOM.Iterable]` | standard APIs available to browser source |
| `module: ESNext` | preserve modern module syntax for Vite |
| `moduleResolution: Bundler` | resolve imports using bundler-oriented rules |
| `strict: true` | enable the strict family of checks |
| `noUncheckedIndexedAccess` | include `undefined` when indexed access may miss |
| `exactOptionalPropertyTypes` | distinguish absence from explicit `undefined` |
| `verbatimModuleSyntax` | preserve value imports and make type-only intent explicit |
| `types: [node]` | include only the required package-provided global declarations |
| `noEmit: true` | use `tsc` as checker; let Vite produce assets |

Read Table 7.7 as one coherent browser-and-bundler environment. Changing one
option can change the meaning of another, particularly `module`,
`moduleResolution`, `target`, `lib` and `types`.

Browser source and Node test source may eventually need separate configurations
because their available globals differ. Project references can connect larger
configurations. Begin with one clear environment; split only when the program
actually crosses environments.

`import type { EventRecord } from "./types"` states that the import is erased and
must not be expected at runtime. This prevents a type-only dependency from being
mistaken for a runtime value.

`isolatedModules` or the stricter `erasableSyntaxOnly` can protect toolchains that
transform one file at a time. `useUnknownInCatchVariables`,
`noFallthroughCasesInSwitch`, `noImplicitOverride` and
`noPropertyAccessFromIndexSignature` are useful project-level policies when their
diagnostics match the team's risks. Enable a rule because the team understands
the invariant, then repair the resulting evidence; do not paste the strictest
configuration available and suppress everything it reveals.

`skipLibCheck` skips checking declaration-file internals to improve build time;
it does not skip checking application code. It can conceal conflicting library
declarations, so investigate dependency-version conflicts instead of treating it
as a universal cure.

---

# 7. A safe JavaScript-to-TypeScript migration

Do not rename every file and then confront hundreds of unrelated diagnostics.
Migrate one coherent boundary:

1. establish green tests and browser evidence;
2. add a strict configuration;
3. rename a small pure module from `.js` to `.ts`;
4. let inference work before adding annotations;
5. type its public inputs and outputs;
6. repair callers using actual evidence rather than `any`;
7. move external values through `unknown` validation;
8. run checker, lint, tests, build and browser inspection; and
9. commit the small, explainable migration.

`allowJs` and `checkJs` can check JavaScript during a gradual migration. JSDoc
types are useful when file conversion is not yet appropriate. Avoid mass
assertions and blanket `any`: they make the checker quiet by deleting the very
evidence the migration was intended to provide.

Use `// @ts-expect-error` only for a line that is intentionally required to
produce a known diagnostic, such as a negative type test. The directive itself
fails when no error exists, so it can reveal that the assumption changed.
`// @ts-ignore` silently suppresses whether or not an error remains and is rarely
appropriate. In both cases, include a reason and prefer redesigning the boundary.

Migration is complete only when runtime behavior, public contracts, tests and
build output remain correct. A lower diagnostic count is useful evidence, not
the product goal.

Section 9.2 shows an earlier migration step. It checks the existing
JavaScript seat model while the browser continues to run the same
native module.

---

# 8. Guided laboratory: typed Campus Hub modules

The laboratory is in `labs/week-07`; a clean starting copy is in
`labs/starters/week-07`; the reference is in `labs/solutions/week-07`.

## 8.1 Verify the repository and install exactly once

Open a terminal in the repository root—the directory containing `package.json`.

```powershell
Get-Location
Get-ChildItem package.json, package-lock.json
npm ci
```

Expected evidence includes the two files and a completed installation. An engine
warning means the installed Node version is outside the project's declared
range; do not ignore it in assessed work. Install the `.nvmrc`/documented Node
line, reopen the terminal, and verify `node --version`.

## 8.2 Read the graph before writing code

Open `index.html`, `main.ts`, `types.ts`, `boundary.ts`, `model.ts`, and
`model.test.ts`. For each file, write one sentence naming its responsibility.
Trace the arrows in Figure 7.1. Predict which modules a browser requests after
the entry module.

## 8.3 Complete the types and boundary

Derive `Category` from the readonly category list. Explain why this avoids two
independent sources of truth. Complete `isEventRecord` and `parseEvents`; include
one negative test where `capacity` is a string. The goal is not to satisfy the
checker with an assertion, but to create runtime evidence.

## 8.4 Complete pure domain operations

Implement `seatsRemaining`, `filterEvents`, and generic `indexBy`. Run:

```powershell
npm run test:week07:unit
```

The expected summary reports four passing tests. Deliberately break the remaining
seat calculation, observe the failure, then restore the correct invariant.

## 8.5 Render an exhaustive state

Complete the `switch` in `render`. Keep the `assertNever` default. Temporarily add
a `refreshing` state to `LoadState`; observe the compile-time location that must
be updated. Then either implement that state or remove the experiment.

## 8.6 Run each evidence lane

```powershell
npm run typecheck:week07
npm run lint:week07
npm run format:week07:check
npm run test:week07:unit
npm run build:week07
```

Do not report “all checks pass” when only one command passed. Record the purpose
and result of each lane from Table 7.6.

## 8.7 Inspect the browser result

Start the development server:

```powershell
npm run serve:week07
```

Keep this server terminal open. Visit `http://127.0.0.1:8000/`. In Developer
Tools, select **Network**, reload, and filter by `JS` or `TS`. Inspect the entry
and dependent module requests. Change the category, test keyboard operation,
and verify loading, ready and empty behavior.

Figure 7.10 is real browser output from the tested reference solution.

<!-- media:week-07-browser-output -->

Open `http://127.0.0.1:8000/concepts.html` in the same server. This second,
tested evidence page does not replace the application. It isolates six claims
that are otherwise invisible in the final interface: a live binding, a
`satisfies`-checked literal configuration, a generic key/value relationship, an
exhaustive state, accepted unknown data and rejected malformed data. Figure 7.11
shows the output produced by `concepts.ts`; each panel corresponds to a named
source operation rather than to an invented mock-up.

<!-- media:week-07-concepts-output -->

## 8.8 Inspect the production artifact

After `npm run build:week07`, inspect `labs/solutions/week-07/dist`. Do not edit
its hashed files. Compare source filenames with generated filenames and locate
the entry reference in generated `index.html`. Generated code is evidence and a
deployable artifact, not the source of truth.

Now serve only that folder. Open a terminal at the repository root and run
the following commands. The second command stays running. Visit
`http://127.0.0.1:8077/` in the browser, then open Developer Tools, select
**Network**, and reload. The first request delivers the HTML. The entry script
then makes a separate request for the event data.

```text
npm run build:week07
node scripts/serve-static.mjs labs/solutions/week-07/dist 8077
```

Look for `events-` followed by a fingerprint and `.json`. Expect a
`200` response with media type `application/json`. The fingerprint changes
when the file changes. A successful document request is not evidence that
this later request succeeded. In fact, a plain `fetch("./data/events.json")`
worked under the development server but left the data out of the production
directory. The source now names the asset explicitly.

```ts
const assetUrl = new URL("./data/events.json", import.meta.url);
const response = await fetch(assetUrl);
```

`import.meta.url` is the location of the current module, not necessarily
the address in the browser bar. Vite recognizes the literal relative path
and rewrites it for production. The lab keeps this file separate instead of
inlining it so you can observe the request. The built-site test checks that
all three entry pages and their scripts are served and that the JSON response
matches the source fixture. The browser still has to parse the data, validate
it, and draw the cards. Those are separate observations.

If you started with a fresh clone, run `npm ci` before the build or full test
suite. It installs the lockfile's dependency graph without rewriting it.
Also check which copy you are editing. `npm run typecheck:week07` targets
the maintained reference solution. If you change the student folder, check
that copy with `npm exec -- tsc -p labs/week-07/tsconfig.json`. Stop the
static server with Ctrl+C when you finish.

## 8.9 Commit evidence, not generated clutter

```powershell
git status --short
git diff --check
git add labs/week-07 package.json package-lock.json
git commit -m "Complete typed module laboratory"
```

Follow the repository policy for `dist`; this course ignores it. Never add
`node_modules`. The instructor may request screenshots or a short evidence file
separately.

## 8.10 Extension laboratory: inspect the engineering system

Complete these activities after the guided implementation. Record a prediction,
observable evidence and a conclusion for each one.

1. **Module graph:** open Network, disable the cache for this inspection, reload
   `concepts.html`, and identify the entry plus every imported module. Explain
   why `types.ts` may not appear as a runtime request when it contributes only
   erased type information.
2. **Resolution failure:** temporarily change one relative specifier to an
   incorrect filename. Classify the failure as resolution/fetch, parsing,
   linking or evaluation, and cite both the Console and Network evidence. Undo
   the change.
3. **Live binding:** add one more `increment()` call. Predict the visible count,
   verify it, and explain why the import is not a snapshot.
4. **Type relationship:** in your student copy, change the configuration category
   to an invalid literal and run `npm exec -- tsc -p labs/week-07/tsconfig.json`.
   Copy the first diagnostic, repair
   the value, and explain why `satisfies` kept the narrow literal type.
5. **Runtime boundary:** test the existing cross-field rule. Both counts must
   be nonnegative integers, and `registered` cannot exceed `capacity`.
   Cover a full event, a fractional count and an overbooked event.
6. **Production graph:** compare `index.html`, `concepts.html` and
   `concepts-tr.html` inside the reference solution's `dist`. Identify
   shared and page-specific chunks, then do the delivery investigation in
   Section 8.8. Explain why
   hashed outputs belong to the build, not to hand editing.
7. **Dependency inventory:** run `npm ls --depth=0`, `npm explain vite`, and an
   SBOM command supported by the installed npm line. State what each artifact
   proves and what it cannot prove.
8. **Accessibility and resilience:** use the keyboard, zoom to 200 percent, and
   verify that both pages preserve reading order and status meaning. Then force
   a failed fetch and confirm that Campus Hub exposes an understandable error
   state rather than a blank page.

Figure 7.12 presents the whole tool workshop as cooperating stations. The
browser, type checker, validator, test runner, package store and build process
are used together; none is an alternative that proves every property.

<!-- media:chapter-07-module-workshop -->

Figure 7.13 focuses on the two safety gates. TypeScript rejects statically
visible misuse before execution, while runtime validation inspects values that
arrive only while the program is running. Correct applications need both gates.

<!-- media:chapter-07-two-safety-gates -->

Figure 7.14 shows the browser result from the static server in Section 8.8.
Look for the ready message and three event cards. Compare those observations
with the separate JSON response in Network.

<!-- media:week-07-production-output -->

## 8.11 What counts as output evidence?

Not every code fence produces a visible browser page. HTML, CSS and DOM code can
be demonstrated with authentic browser output. A pure function may be better
shown by a unit-test result. An intentionally invalid TypeScript line should be
shown by the exact checker diagnostic. A JSON configuration should be evidenced
by the tool that reads it and the behavior it controls. The rule is not “attach
a decorative screenshot to every fence”; the rule is “pair every executable
claim with the most direct, reproducible evidence.” Figures 7.10 and 7.11 are
browser captures, while the command transcripts in this laboratory are terminal
evidence.

## Laboratory completion criteria

- all twelve TODO explanations and implementations are complete;
- invalid external data is rejected at runtime;
- no blanket `any` or unjustified assertion is used;
- every `LoadState` alternative is rendered accessibly;
- typecheck, lint, formatting, unit tests and build pass independently;
- browser and Network-panel evidence matches the module graph;
- the concept-evidence page reports all six expected results;
- the extension activity records predictions, observations and explanations; and
- the Git diff contains source and lockfile changes, not installed dependencies.

---

# 9. Debugging clinic

**Table 7.8 - Symptom, evidence, repair and prevention**

| Symptom | Inspect first | Likely repair | Prevention |
|---|---|---|---|
| blank page with module error | Console and failed Network row | correct specifier/case/export | test on case-sensitive CI; explicit extensions |
| “does not provide an export named” | exporter and exact import name | align named/default form | prefer explicit named interfaces |
| `Cannot use import statement outside a module` | HTML `type` or Node package `type` | declare the correct module environment | one documented entry path |
| package not found | current directory, manifest, lockfile, install result | run `npm ci` in repository root | verify directory before commands |
| peer-dependency conflict | full resolver report and supported ranges | select mutually supported versions | pin and review compatibility |
| typecheck passes, page fails on JSON | Network response and runtime validator | validate `unknown` before use | negative contract tests |
| browser line differs from source | source-map status and generated asset | enable/inspect correct map | test development and build paths |
| development works, build fails | build's first diagnostic | remove dev-only assumption | make production build a required gate |

Table 7.8 begins with evidence because the same visible symptom can arise at
different boundaries. Choose the repair only after the evidence identifies the
failed boundary.

Debug from the first violated boundary. Reinstalling everything may erase
evidence without explaining the cause.

---

## 9.1 Native module diagnosis workshop - find the failed phase

The Campus Hub seat preview needs one calculation from a model
module. A visitor clicks **Load module** and expects to see how many
seats are free. Before that number can appear, the browser has to
find and fetch both modules, accept their response types, parse the
source, link the imported names, and run the code. Table 7.8 gives a
starting point for a blank page. This workshop keeps its controls
running when the preview fails so you can observe what the browser
managed to do before the failure.

Figure 7.15 follows a successful import through the browser.
Reading the source finds the static import in `preview.js`.
The specifier `../model.js` leads from the `cases` folder to its
parent, and the link step connects `seatsRemaining` to the matching
export. During evaluation, the preview records a mark and then
calls the function. A completed import makes the module's
namespace available to the caller. The workshop reads its
`available` export. The mark tells you that the body reached
that line. A later statement can still fail.
[HTML Standard, module processing](https://html.spec.whatwg.org/multipage/webappapis.html#module-map).
[ECMAScript, Source Text Module Records](https://tc39.es/ecma262/#sec-source-text-module-records).

<!-- figure:native-module-phases -->

Here is the complete preview module in `cases/preview.js`.
`recordEvaluation()` is instrumentation for the lesson. It writes
a filename to an in-memory log. The model receives 12 places and
7 registrations and returns the difference, 5. Figure 7.16 shows
the preview after the second click in the same tab.

```javascript
import { recordEvaluation } from "../evidence.js";
import { seatsRemaining } from "../model.js";

recordEvaluation("preview.js");
export const available = seatsRemaining({ capacity: 12, registered: 7 });
```

The workshop's entry script, `main.js`, is a native module in a
HyperText Markup Language (HTML) page. Each button action selects a
local module path and calls `await import(path)`. The promise
rejects if the chosen graph fails to load, link, or evaluate, and
the entry displays the browser error. In an application, this
pattern is useful when a feature such as a preview is optional.
For a required static import at the top of the application's
entry module, a failed dependency can prevent the entry body
itself from running.
[MDN, dynamic import()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/import).

After the first preview import fulfills, another import of that
same resolved module address in the same document can reuse the
module from the browser's module map. The preview still provides
its exports, but its top-level marker ran once. The workshop shows
five seats and zero **new** marks on the second click. This is a
separate observation from an HTTP cache hit. The Network panel
describes transfers. The evaluation log records code execution
within the current document. Reload the page to observe a new
document and its module graph.

**Laboratory.** Open a terminal in the coursework folder containing
`package.json`. Run the following command and keep the terminal open.

```text
node scripts/serve-static.mjs labs/week-07-modules 8087
```

Open [the native module workshop](http://127.0.0.1:8087/) in Chrome
or Edge. All cases and the test file are in
[the module workshop folder](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall/tree/main/labs/week-07-modules).
Open the browser's Developer Tools and select **Network** before
running the first trial. In the request list, select the file you
want to examine and open **Headers**. Under **General** find
**Request URL** and **Status Code**. Under **Response Headers** look
for `Content-Type`. The **Initiator** column helps identify which
module requested a dependency. Keep the earlier requests in the list
as you compare the trials.
[Chrome DevTools, Network reference](https://developer.chrome.com/docs/devtools/network/reference).

1. Select **Valid preview** and click **Load module** twice. The first
   click requests `cases/preview.js` and its model, and produces five
   available seats and one new mark. The second click still produces
   five seats but adds no marks. Compare with Figure 7.16. The log for
   the tab still lists `preview.js` once.
2. Select **Missing dependency**. Find the successful request for
   `missing-dependency.js`, then the `404` request for
   `missing-model.js`. The importing file arrived, but an import
   within it points to a missing file. Figure 7.17 shows zero new
   evaluation marks. Inspect the path in the importing file. It
   should refer to the existing `../model.js` to load the model.
3. Select **JavaScript served as plain text**. Inspect the response
   headers for `wrong-type.txt`. The server returns `200` and
   `text/plain`. Those bytes contain JavaScript source, but the
   browser applies a media-type check before using them as a module.
   In Figure 7.18 the import rejects and the body leaves no mark.
   A repair must fix the served media type and keep the import's
   address aligned with the served file. `Content-Type` is an HTTP
   response header. A change to a JavaScript annotation alone cannot
   alter it. [HTML Standard, fetching module scripts](https://html.spec.whatwg.org/multipage/webappapis.html#fetch-a-single-module-script).
4. Select **Wrong named export**. The importing file uses
   `remainingSeats` and the model declares `seatsRemaining`. The
   browser error names the requested binding. Figure 7.19 shows
   the import rejecting at linking, before the module's body marks
   evaluation. Compare the two exact names in **Sources** or the
   editor. A browser can label a linking failure `SyntaxError`.
   Use the message about the missing export to identify the phase.
5. Select **Error during evaluation**. The browser reaches the
   log statement, then the model rejects the impossible seat counts
   of 13 registrations for a capacity of 12 by throwing
   `RangeError`. Figure 7.20 shows a new mark and a rejected import.
   The requested files and imported name are correct for this case.
   Trace the invalid arguments to the call site. Open a second
   terminal in the coursework root and run
   `node --test labs/week-07-modules/modules.test.mjs`.
   Expect four passes. The host-level tests check the HTTP fixtures
   and module behavior, and the browser lets you verify its media
   check and the actual Network evidence.

<!-- media:native-module-preview -->

<!-- media:native-module-missing -->

<!-- media:native-module-media -->

<!-- media:native-module-linking -->

<!-- media:native-module-evaluation -->

**Expected evidence.** For each trial, write the first failed phase
or record successful completion. Include one browser observation
that supports that conclusion. The missing file fails on a
dependency fetch. The plain-text source fails the module response
check. The incorrect name fails linking. The invalid counts fail
after evaluation begins. The second valid preview adds zero marks
because the same module already evaluated. Two cases produce a
browser `TypeError` in Chrome. The unsuccessful request in one
case and the media type in the other distinguish them.

## 9.2 Checked JavaScript workshop - prepare a gradual migration

The seat preview from Section 9.1 already imports a native
JavaScript model. A caller can still make a mistake when it writes
`registered: "7"`. A person reading the code recognizes a count,
but the quotes make the value a string. You can make the caller's
mistake visible before opening the browser by describing the
function's input in a JavaScript documentation comment (JSDoc)
and asking the TypeScript compiler, `tsc`, to check the file.

Figure 7.21 shows two paths to the same seat calculation. At
check time, TypeScript examines the model and the caller's source.
At run time, the browser fetches data that can vary from request
to request. The browser must establish what it received before
it can calculate the remaining seats. To see why both paths
matter, compare Figures 7.22–7.25. The examples share the model
from the native module workshop.

<!-- figure:checked-js-paths -->

In `model.js`, `@typedef` names the shape of the input and
`@param` associates it with the function's one argument. That
argument is an object. The braces in the parameter list unpack its
two properties. The `@returns` tag describes the number the function
returns when the calculation succeeds. The comments are available to
TypeScript and editors. The browser runs the function body, including
the rule that the two values must be whole seat counts in the right
order. Two properties of type `number` can still violate the rule.
[TypeScript, JSDoc Reference](https://www.typescriptlang.org/docs/handbook/jsdoc-supported-types.html).

```javascript
/** @typedef {{ capacity: number, registered: number }} SeatCounts */

/**
 * @param {SeatCounts} counts
 * @returns {number}
 */
export function seatsRemaining({ capacity, registered }) {
  if (!Number.isSafeInteger(capacity) || capacity < 0
    || !Number.isSafeInteger(registered) || registered < 0 || registered > capacity) {
    throw new RangeError("Expected whole seat counts with 0 <= registered <= capacity.");
  }
  return capacity - registered;
}
```

In `checked/tsconfig.json`, `allowJs` makes JavaScript available
to the project and `checkJs` reports type errors in those files.
`noEmit` tells `tsc` to check without writing output files. The
config starts with `main.js` and follows its imports. The
`tsconfig.diagnostic.json` project starts with a separate file of
deliberate mistakes, so you can run the ordinary page's checks
and reproduce the diagnostic cases independently. The browser
still receives the original `.js` files over Hypertext Transfer
Protocol (HTTP). [TypeScript, checkJs](https://www.typescriptlang.org/tsconfig/checkJs.html).
[TypeScript, noEmit](https://www.typescriptlang.org/tsconfig/noEmit.html).

To read external JavaScript Object Notation (JSON), the page
records the parsed value as `unknown` with a JSDoc annotation.
The runtime field reader checks that it received an object
containing the two required numbers. Its return annotation
`import("../model.js").SeatCounts` looks up a type for the checker
inside a comment. The JavaScript import statement in `main.js`
supplies the actual calculation at runtime. After the field
reader succeeds, `seatsRemaining` checks the capacity rule. A
string in the JSON body fails the field check. Two numbers with
13 registrations for 12 seats pass the field check and fail the
capacity rule.
[TypeScript Handbook, narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing.html).

**Laboratory.** From the coursework folder containing
`package.json`, run `npm ci` if the project's dependencies are
missing. Reuse the server from Section 9.1 if it is still running.
Otherwise, start it with the following command and leave its
terminal open.

```text
node scripts/serve-static.mjs labs/week-07-modules 8087
```

Open [the checked JavaScript workshop](http://127.0.0.1:8087/checked/)
in Chrome or Edge. The files are in
[the checked JavaScript lab folder](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall/tree/main/labs/week-07-modules/checked).

Use the following commands in the second terminal when you reach
step 4. Start from the coursework root.

```text
cd labs/week-07-modules/checked
node ../../../node_modules/typescript/bin/tsc -p tsconfig.json --pretty false
node ../../../node_modules/typescript/bin/tsc -p tsconfig.diagnostic.json --pretty false
```

1. Select **Values written in code** and click **Calculate seats**.
   Compare the source and result in Figure 7.22. The page calls
   the model with an object literal and shows five free seats.
2. Select **Numeric JSON response**. In Figure 7.23 the page shows
   the same result from a fetched body. In Developer Tools, open
   **Network** before clicking the button again. Find
   `numeric.json` and inspect its response body. The browser uses
   the field reader before passing the values to the model.
3. Select **JSON with a string count**. The server can return
   `200` and valid JSON while the record violates the field
   contract. In Figure 7.24 the quotes around `"7"` explain the
   rejection. Then try **JSON with too many registrations**.
   Compare Figure 7.25. Both fields are numeric and the
   calculation rejects the relationship between them.
4. Open a second terminal in the coursework folder and run the
   directory and TypeScript commands shown above.
   The first TypeScript check exits successfully without output.
   The second deliberately reports two diagnostics.
   Open `diagnostic.js` next to the two configurations. On line
   3, **TS2322** identifies the quoted count passed to the numeric
   field. On line 7, **TS2345** identifies the value marked as
   `unknown` being passed directly to the model. The two
   diagnostics point to different repairs. Supply a number
   for a known argument, and check and narrow an unknown
   argument before the call.
5. In the same terminal, run `node --test checked.test.mjs`.
   Expect four passing tests. The suite checks both compiler
   configurations, a valid response, a bad field, and invalid
   seat counts. For a migration exercise, explain why the
   ordinary JavaScript project can pass the compiler check
   while the page still rejects two JSON inputs.

<!-- media:checked-js-source -->

<!-- media:checked-js-json -->

<!-- media:checked-js-field -->

<!-- media:checked-js-range -->

**Expected evidence.** Record the output for the two accepted
inputs and the first failed check for each rejected input.
Keep the two diagnostic codes and the locations of the calls
that caused them. A gradual migration can preserve this
baseline when you convert a module to `.ts`: keep the runtime
guards, rerun the boundary tests, and confirm the same browser
behavior before changing another module.

## 9.3 Deployment path workshop - verify a build beneath /campus/

Suppose the Campus Hub page opens at `/campus/`. The server sends
its HyperText Markup Language (HTML) document, but the event list
never appears. The document and the entry module are separate
requests. Select the document in Network and check its status.
Then inspect the script address in the generated HTML and find the
request it caused. This distinguishes a missing document from a
document that arrived with unusable asset addresses.

A path that begins with `/` starts at the origin's root. From
`http://127.0.0.1:8088/campus/`, a script at `/assets/main.js` is
requested as `http://127.0.0.1:8088/assets/main.js`. The browser
does not retain the document's `/campus/` directory in that request.
Vite's `base` setting describes the public path of the built
application. It influences the addresses Vite generates. Your
host still has to serve the files at those addresses.
[Vite, public base path](https://vite.dev/guide/build.html#public-base-path).

Figure 7.26 follows both builds. The workshop places each under
the same public prefix on a different local port. The first build
uses `base: "/"` and generates a root-relative script under
`/assets/`. On its host, that script is actually beneath
`/campus/assets/`. The document loads and the module request fails.
The second build uses `base: "/campus/"`. The script address
matches the host, and the event controls become available.

<!-- figure:deployment-base -->

The public file `public/data/event.json` is copied into the build as
`data/event.json`. The browser still needs an address for that data.
Compare the two handlers in `main.js`. Vite supplies
`import.meta.env.BASE_URL` at build time. With `base: "/campus/"`,
the template literal produces `/campus/data/event.json`. The
literal in the first handler still starts at the origin's root.
[Vite, static asset handling](https://vite.dev/guide/assets.html#the-public-directory).

```javascript
rootButton.addEventListener("click", () => loadEvent("/data/event.json"));
baseButton.addEventListener("click", () =>
  loadEvent(`${import.meta.env.BASE_URL}data/event.json`));
```

Use a separate rule for a remote application programming interface
(API). Its address comes from the deployment's API contract. In this
workshop the JSON file belongs to the application build, so the
application base belongs in its address.

**Laboratory.** Open a terminal in the coursework folder containing
`package.json`. Run `npm ci` if dependencies are missing. Start
both builds and their local static servers with the following command.

```text
node labs/week-07-deployment/serve.mjs
```

The terminal prints two addresses. Leave it running and open the
[root-base comparison page](http://127.0.0.1:8088/campus/) and the
[prefix-base comparison page](http://127.0.0.1:8089/campus/).
The [deployment workshop folder](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall/tree/main/labs/week-07-deployment)
contains the source and commands.

1. Open Developer Tools on port 8088, select **Network**, and
   reload. The document returns `200`. The generated module
   returns `404` at an address beginning with `/assets/`.
   Figure 7.27 shows the disabled data buttons. The HTML has loaded
   and the code that enables the buttons has yet to run.
2. Repeat on port 8089. Compare the generated script address,
   which now begins with `/campus/assets/`. The module returns
   `200` and the buttons turn on. Both pages were built from the
   same source. The changed setting is the base path.
3. On port 8089 click **Use a root-relative URL**. The request
   for `/data/event.json` returns `404`, as Figure 7.28 shows.
   Inspect the request's address rather than changing the JSON.
4. Click **Use the build base**. In Figure 7.29 the request
   for `/campus/data/event.json` returns `200` and displays
   **Web Studio**. In Network, open the response and confirm
   that its `title` matches the title on the page.
5. In a second terminal at the coursework root, run
   `node --test labs/week-07-deployment/deployment.test.mjs`.
   The test builds both versions and verifies their document,
   script, and data requests against static servers.

<!-- media:deployment-module-missing -->

<!-- media:deployment-data-missing -->

<!-- media:deployment-data-ready -->

**Expected evidence.** Record the actual requested address and
status for the entry script and both data requests. The two
`404` responses occur at different points. Fix the build base
when a generated script address misses the host's public path.
Fix the call site when an already running application requests
its data from the wrong address. Rebuild from source and verify
the resulting files on a static server at the intended prefix.

## Foundations clinic 7 - A module boundary is not a data guarantee

Trace `index.html` to `app.js` and then `model.js` in the Network panel. A separate request loads `events.json`. This version deliberately uses native JavaScript modules on a static server so each source module is observable. Week 7's Vite build may combine source files into fewer generated files, but the responsibilities remain the same. Locating a module proves it can be fetched; it does not prove that a field in a JSON response has the right type.

Read `parseEvents`, then look at the negative case in `scripts/check-foundations-clinic.mjs`. The test passes an event with capacity written as a string. A numerical-looking string is still a string and `Number.isSafeInteger` rejects it. An interface or a type assertion alone cannot perform this runtime check. The worked solution keeps the rule at the data boundary so downstream calculations receive a validated number instead of relying on implicit conversion.

Run this checkpoint in the
[Foundations clinic](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall/tree/main/labs/foundations-clinic).
Figure C.1 in the clinic appendix shows the browser evidence.

# 10. Exercises

1. Draw the import graph for `main.ts`, `boundary.ts`, `model.ts`, and `types.ts`.
2. Explain why an imported binding is not an ordinary copied constant.
3. Rewrite a default export/import pair as named syntax.
4. Why can opening `index.html` with `file:` fail although every path looks correct?
5. Compare static `import` with dynamic `import()`.
6. Identify one risk of top-level `await` in an entry dependency.
7. Explain why a bare browser specifier does not automatically search `node_modules`.
8. Distinguish a module, package, project, dependency and registry.
9. Explain the purpose of `private: true` and `type: module`.
10. For `^2.3.4`, name the first excluded major boundary.
11. Why should `package-lock.json` normally be committed?
12. Choose `npm install` or `npm ci` for a clean grading machine and justify.
13. Name four dependency-trust questions beyond “does installation succeed?”
14. Why is a zero-result from `npm audit` not a security proof?
15. Distinguish a Vite development server from `vite build`.
16. Why must a `VITE_` value never contain a secret?
17. State one benefit and one disclosure risk of source maps.
18. Assign each defect to formatter, linter, checker, test or browser: inconsistent
    indentation; forbidden `any`; wrong tax calculation; missing DOM element.
19. Infer the type of `const states = ["ready", "error"] as const` and of
    `(typeof states)[number]`.
20. Explain `readonly` at compile time versus `Object.freeze` at runtime.
21. Model a possibly absent room without using an empty-string sentinel.
22. Distinguish `void` and `never`.
23. Narrow `string | Error` without an assertion.
24. Give a valid value that makes truthiness narrowing misleading.
25. Explain why `any` can contaminate otherwise typed code.
26. Why does `response.json() as EventRecord[]` not validate the response?
27. Design a discriminated union for idle, saving, saved and failed states.
28. Write an exhaustive switch for the union from Exercise 27.
29. Explain structural typing in one concrete example.
30. Write a generic `first<T>` returning `T | undefined`.
31. Explain why a generic parameter used only once may be unnecessary.
32. Use `Pick` to describe an event list summary containing `id` and `title`.
33. Why can `querySelector<HTMLButtonElement>` still be wrong at runtime?
34. Explain the purpose of `noUncheckedIndexedAccess`.
35. Propose the smallest safe migration step for an untyped Fetch module.
36. Classify a peer-dependency conflict: syntax, type, package-resolution, or HTTP.
37. Explain why editing `dist` is the wrong repair.
38. Design one negative test for the Week 7 validator.
39. Compare a type predicate with a type assertion.
40. Create a five-command evidence checklist for a release candidate.
41. Classify these failures by phase: `404` dependency, syntax error, missing
    named export, and top-level thrown exception.
42. Write an import map entry that maps `campus-model` to `./model.js`; state two
    things the map does not do.
43. Distinguish `dependencies`, `devDependencies`, `peerDependencies`, and
    `optionalDependencies` with one sentence each.
44. Explain what an SBOM records and name two properties it cannot prove.
45. Distinguish transpilation, bundling, tree shaking, minification, and transfer
    compression.
46. Why does a successful Vite build not replace a TypeScript typecheck?
47. Compare annotation, `satisfies`, and assertion for a configuration object.
48. Explain how `.d.ts`, bundled declarations, `@types`, `lib`, and `types` relate.
49. Why must `moduleResolution` model the runtime host rather than the source
    filename alone?
50. Design three negative fixtures for `0 <= registered <= capacity` and explain
    the diagnostic path each should produce.
51. The entry module returns `200`. Its dependency returns `200`
    with `text/plain`. Predict the evaluation log and identify the
    server-side evidence that justifies your repair.
52. Two imports reject. One reports that the requested export is
    missing. The other records a top-level mark and then reports a
    range error. For each, identify the failed phase and the first
    line of source you would inspect.
53. The second preview import returns the same available-seat
    count but adds zero marks. Explain what the count and the mark
    establish. How would you repeat the experiment from a clean
    module graph?
54. In one call site, `registered` is written as `"7"`. Another
    call passes an `unknown` value from a response. Explain what
    the checker can establish and how to repair each call.
55. The checked project passes. The browser receives
    `{"capacity":12,"registered":13}` and rejects it. Which
    check succeeds, which check fails, and why does the checker
    accept the source?
56. A colleague expects `tsc --project tsconfig.json` to create
    browser assets for this workshop. Explain how to verify
    what it does and identify the files the browser runs.
57. A page at `/campus/` returns `200`, but its generated
    entry script at `/assets/main.js` returns `404`. Explain
    how to confirm the mismatch and how to rebuild it.
58. The entry script loads from `/campus/assets/` and a
    public file is at `/campus/data/event.json`. Predict what
    happens if the application calls `fetch("/data/event.json")`.
    Show the address the build-base handler constructs instead.
59. An application moves from `/campus/` to `/courses/web/`.
    Name the build setting, host path, and three requests you
    would verify before release.

---

# 11. Worked answers

## Answer 1

`main.ts` imports `boundary.ts`, `model.ts`, and types from `types.ts`;
`boundary.ts` imports the category value and event type; `model.ts` imports event
types. The arrows point from importer to dependency. This reveals that only the
entry owns browser side effects.

## Answer 2

An import is a live, read-only view of the exporter's binding. It can reflect a
later exporter update, but the importer cannot reassign it. Calling it a copied
constant would predict stale values and is therefore inaccurate.

## Answer 3

Change `export default function render()` to `export function render()` and
`import render from "./view.js"` to `import { render } from "./view.js"`. The
braces identify a named public binding.

## Answer 4

Modules are fetched under origin and Cross-Origin Resource Sharing rules. A
`file:` document is not the course's HTTP environment and browsers may block its
module requests. Serving the directory provides a stable origin and inspectable
HTTP requests.

## Answer 5

Static imports declare the graph before evaluation and enable analysis. Dynamic
`import()` starts loading at runtime and returns a promise. Use dynamic loading
for genuinely optional paths, not to hide an ordinary dependency.

## Answer 6

Top-level `await` delays evaluation of every dependent module in that branch. A
slow or rejected operation can therefore postpone application startup without a
visible loading state.

## Answer 7

A bare name is not a relative or absolute URL. Native browsers need an import map
that maps it to a URL. Package-aware tools may resolve it from installed metadata,
but that is a tool rule rather than automatic browser behavior.

## Answer 8

A module is a code unit; a package is metadata plus a directory of files; a
project is the work being built and may be a private package; a dependency is a
required external package; a registry distributes versions and metadata.

## Answer 9

`private: true` guards against accidental registry publication. `type: module`
tells Node how to interpret `.js` files. Neither setting validates application
behavior.

## Answer 10

The range excludes `3.0.0` and above. It normally accepts compatible minor and
patch releases within major version 2, subject to actual published versions and
the lockfile resolution.

## Answer 11

The lockfile records exact direct and transitive resolutions plus integrity
metadata. Committing it lets classmates, grading and continuous integration
recreate the reviewed graph instead of resolving moving ranges independently.

## Answer 12

Use `npm ci`. A clean grading machine should reproduce the committed lockfile
and fail if the manifest and lock disagree. `npm install` is appropriate while
intentionally changing dependencies.

## Answer 13

Ask whether the dependency is necessary, actively maintained, appropriately
licensed, narrowly scoped, reasonably sized, free of relevant advisories, owned
by expected maintainers, and replaceable. Successful installation answers none
of those questions.

## Answer 14

An audit knows only recorded advisories and the resolved graph. It cannot prove
absence of malicious logic, unknown vulnerabilities, unsafe use or leaked
secrets. It is one signal in a wider review.

## Answer 15

The development server serves and transforms requested source for fast feedback
and HMR. The build follows the graph and emits optimized deployable assets. A
working dev page does not prove the build succeeds.

## Answer 16

Public-prefixed values may be substituted into downloadable JavaScript. Every
browser user can inspect them, so a token placed there is disclosed rather than
protected.

## Answer 17

Source maps connect generated failures to authored lines, improving diagnosis.
Public maps may reveal source structure or comments. The deployment policy must
balance diagnosis and disclosure deliberately.

## Answer 18

The formatter handles indentation. A configured linter rejects forbidden `any`.
A behavioral test detects the wrong tax calculation. Browser integration or an
explicit DOM invariant detects the missing element. The checker may help with
some cases, but it cannot prove those runtime facts.

## Answer 19

`states` is a readonly tuple whose elements retain the literals `"ready"` and
`"error"`. Indexed access produces the union `"ready" | "error"`.

## Answer 20

`readonly` restricts assignments during static checking through that typed
reference. It is erased. `Object.freeze` runs and prevents certain runtime
mutations of the object itself, shallowly unless deeper objects are frozen too.

## Answer 21

Use `room?: string` when absence is meaningful, or `room: string | null` when an
explicit “known to be no room” value is part of the data contract. An empty
string confuses missing data with a real string value.

## Answer 22

`void` describes normal completion without a meaningful result. `never`
describes no normal completion, as in a function that always throws or an
exhaustive branch that should be unreachable.

## Answer 23

Use `if (value instanceof Error) return value.message; return value;`. The
runtime test narrows one branch to `Error` and leaves the other as `string`.

## Answer 24

The number `0` is falsy but may be a valid remaining-seat count. A truthiness
test could misclassify “zero seats” as missing; compare with `undefined` or the
actual domain condition.

## Answer 25

Operations on `any` are unchecked and often produce more `any` results. One
unsafe boundary can therefore remove checking from callers. `unknown` contains
the uncertainty until evidence narrows it.

## Answer 26

The assertion changes only the checker's belief and emits no validator. If the
server returns `{ capacity: "many" }`, runtime code still receives that string.
Parse to `unknown`, validate, then return the typed value.

## Answer 27

`type SaveState = {kind:"idle"} | {kind:"saving"} |
{kind:"saved"; at:Date} | {kind:"failed"; message:string};`. Each alternative
contains only the data legal in that state.

## Answer 28

Switch on `state.kind`, handle all four cases, and pass the default remainder to
`assertNever(state)`. Adding a fifth alternative then creates a diagnostic at
the unupdated switch.

## Answer 29

If a function requires `{ id: string; title: string }`, an object containing
those compatible properties plus `category` can be passed without inheriting a
named class. Compatibility follows visible structure.

## Answer 30

`function first<T>(items: readonly T[]): T | undefined { return items[0]; }`.
The result preserves the element type and acknowledges that the array may be
empty.

## Answer 31

If a type parameter appears in only one input and does not relate multiple
positions or an output, a concrete or union type often expresses the contract
more clearly. Generics should preserve information, not decorate syntax.

## Answer 32

`type EventSummary = Pick<EventRecord, "id" | "title">;`. The derived type stays
connected to the authoritative property definitions.

## Answer 33

The generic is not a runtime HTML check. The selector may match another element
kind or nothing. Validate existence and use a selector/guard whose assumption is
reviewable.

## Answer 34

Indexed access can miss even when the element type itself excludes `undefined`.
The option makes that possibility visible so code checks the result rather than
assuming every key or index exists.

## Answer 35

Keep behavior green, type the pure parsing boundary first, assign parsed JSON to
`unknown`, validate it, then type the returned domain value. This contains
uncertainty without forcing a whole-project rename.

## Answer 36

It is package resolution: two packages declare incompatible supported version
ranges. Forcing installation hides the contract conflict; selecting a mutually
supported version produces defensible evidence.

## Answer 37

`dist` is generated and will be overwritten. Repair source or configuration,
rerun the build, and verify the new artifact. Editing generated output creates
an unreproducible difference.

## Answer 38

Pass an array whose event has `capacity: "36"`. Assert that parsing throws a
`TypeError`. This proves the validator rejects a plausible representation error,
not merely a missing array.

## Answer 39

A predicate runs and, when true, provides narrowing evidence. An assertion emits
no test and asks the checker to trust the author. Use a predicate at an external
boundary and an assertion only where another invariant already proves the fact.

## Answer 40

Run formatting check, ESLint, TypeScript check, unit/integration tests, and the
production build. Then inspect the browser separately. Each command proves a
different limited claim, so one green command cannot replace the others.

## Answer 41

The `404` is a resolution/fetch failure. Invalid syntax is a parse failure. A
requested export that the fetched module does not provide is a linking failure.
A top-level exception occurs during evaluation. The distinction determines
whether to inspect URLs and HTTP, source grammar, public module vocabulary or
executing logic first.

## Answer 42

Use `{ "imports": { "campus-model": "./model.js" } }` inside a
`type="importmap"` script before the module entry. It changes browser specifier
resolution; it neither installs the package nor validates, transpiles or secures
the target code.

## Answer 43

`dependencies` are required by deployed runtime behavior; `devDependencies` are
needed to develop, test, check or build; `peerDependencies` require the consumer
to provide a compatible host package; `optionalDependencies` may fail to install
only when the application has a documented fallback. The deployment design, not
the package name, decides the field.

## Answer 44

An SBOM inventories components and versions for later security, licensing and
incident work. It does not prove that the components are non-malicious or that
the application uses them safely and correctly. Inventory is necessary evidence,
not a quality certificate.

## Answer 45

Transpilation rewrites source between language levels; bundling follows the graph
into deployable chunks; tree shaking removes statically unused exports;
minification rewrites syntax for smaller assets; Brotli/gzip compression reduces
bytes during transfer. They can cooperate but are independently observable
stages with different failure modes.

## Answer 46

Vite transforms TypeScript one requested module at a time and can build runnable
JavaScript without checking the complete type relationships. `tsc --noEmit`
analyzes the program graph. The build proves assets can be emitted; the checker
proves a configured set of static compatibility claims.

## Answer 47

An annotation assigns a declared viewing type, sometimes widening useful literal
information. `satisfies` checks the constraint while preserving the inferred
object type. An assertion asks the checker to trust the author and can conceal an
incompatibility. Prefer actual checking; reserve assertions for independently
proved invariants.

## Answer 48

A `.d.ts` file describes runtime values without implementing them. A library may
bundle such declarations; otherwise a community package may provide them under
`@types`. The compiler's `lib` selects platform declarations such as ECMAScript
and DOM APIs. The `types` option selects package-provided global declarations,
such as Node, that enter the project scope.

## Answer 49

The emitted JavaScript retains module specifiers that the actual host must
resolve. A bundler, native browser and Node ESM host accept different resolution
rules. The checker therefore has to model the output environment while mapping
back to TypeScript declarations; finding `model.ts` beside the source is not
enough to prove `model.js` will load at runtime.

## Answer 50

Use `registered: -1` for the non-negative rule, `capacity: -1` for invalid
capacity, and `registered: 37, capacity: 36` for the cross-field order. A strong
parser reports paths such as `events[0].registered` and explains the violated
range or relation without dumping the full possibly sensitive payload.

---

## Answer 51

The importing module cannot begin evaluation with an unusable
dependency. It adds no evaluation mark. Inspect the dependency
request, its successful status, and its `Content-Type` header.
If those bytes are meant to be a JavaScript module, correct the
server's media-type mapping or serve the file as JavaScript with
an address that matches the importer. Both `200` rows can remain
green while the browser rejects the module response.

## Answer 52

The missing export fails during linking. Start with the
`import { ... }` line and compare its exact name with the
exporter's declaration. The range error follows a top-level mark,
so evaluation has begun. Inspect the statement after the marker
and trace the value passed to the function that throws. Rewriting
the specifier cannot correct the invalid argument in a module
the browser has already loaded and linked.

## Answer 53

Five seats is the value supplied by the export. The unchanged log
shows that the second import did not execute the marker again.
Together they show reuse of the evaluated module and its exported
binding. Reload the workshop to obtain a fresh document, then
repeat the two clicks. On the first click, expect one new mark.
On the second, expect zero. Keep the module address the same
between clicks.

## Answer 54

The first caller supplies a known string where `SeatCounts`
requires a number. If the count is a source literal, use the
number `7`. If it comes from an input field, parse and validate
it under that boundary's rules first. In the second caller,
the checker knows only that the type is `unknown`. Pass it to
the runtime field reader, which verifies both numeric properties
and returns a `SeatCounts` object. Both repairs meet the public
contract while preserving a check where the data comes from.

## Answer 55

The field reader accepts both numeric properties. The model
then rejects the record because registrations exceed capacity.
The source passes TypeScript checking because it validates the
unknown input before use and passes a correctly typed object
to the model. The numeric type says what sort of values the
properties hold. It leaves the relationship between the fields
to the runtime rule.

## Answer 56

Inspect `noEmit: true` in the configuration and run the compiler.
A successful run exits without output, including without new
JavaScript files. Start the local static server and inspect
`main.js`, `data.js`, and `../model.js` in the Network panel.
The browser loads those authored files directly. Its JavaScript
execution and the compiler result provide two separate pieces
of evidence about the workshop.

## Answer 57

Check the document and script separately in Network. The script
address starts at the origin root, while the deployed files are
under `/campus/`. Build with `base: "/campus/"` and place the
generated files at that public prefix. Reload the static copy and
verify that the generated script loads from `/campus/assets/`.
The successful document alone establishes that the server found
the document.

## Answer 58

The leading slash resolves the request to the origin's
`/data/event.json`. That address returns `404` in this deployment.
Combining the build base `"/campus/"` with `"data/event.json"`
produces `/campus/data/event.json`. Both requests use the same
origin. Their paths select different resources.

## Answer 59

Set `base: "/courses/web/"` and configure the host to serve the
new build under `/courses/web/`. In Network, verify the document
at that prefix, its generated module beneath the prefix's
`assets/` directory, and the app-owned JSON request beneath
the prefix's `data/` directory. Then confirm that the page
displays the event, which shows that the client used the data.

# 12. Retrieval quiz

1. Which statement about a named import is correct?
   A. It copies a frozen value. B. It is a live read-only binding. C. It searches
   every package automatically. D. It runs before dependencies. E. It creates a global.
2. Which file records the exact resolved dependency graph?
   A. `index.html` B. `.gitignore` C. `package-lock.json` D. `tsconfig.json` E. `dist/`
3. Which command best recreates a committed lockfile on a clean grading machine?
   A. `npm ci` B. `npm publish` C. `npm audit fix --force` D. `vite` E. `tsc --init`
4. Which value should cross an untrusted JSON boundary first?
   A. `never` B. `any` C. `unknown` D. `void` E. `EventRecord`
5. Which tool decides code layout?
   A. Fetch B. Prettier C. TypeScript interface D. Network panel E. JSON
6. What executes in the browser after TypeScript transformation?
   A. interfaces B. type aliases C. JavaScript D. compiler diagnostics E. lockfile
7. Which model prevents loading and error flags from contradicting each other?
   A. global variables B. type assertion C. discriminated union D. default export E. source map
8. Why is `querySelector` nullable?
   A. selectors are always asynchronous B. the matching element may not exist
   C. TypeScript cannot represent elements D. modules forbid DOM use E. Vite removes it
9. Which statement about `VITE_API_KEY` in client code is correct?
   A. encrypted automatically B. private after build C. visible to clients
   D. available only to TypeScript E. stored only in the lockfile
10. What should be edited when generated output is wrong?
    A. hashed `dist` file B. `node_modules` C. source/configuration D. lock integrity
    E. browser cache only
11. A dependency returns `200`, parses, but lacks the requested named export. Which phase failed?
    A. DNS B. linking C. minification D. formatting E. authorization
12. Which field asks a consuming project to provide a compatible host package?
    A. `scripts` B. `files` C. `peerDependencies` D. `optionalDependencies` E. `engines`
13. Which statement about Vite and TypeScript is correct?
    A. Vite proves all types B. interfaces run in the browser C. build replaces tests
    D. Vite transpiles `.ts`; a separate checker analyzes types E. `tsc` installs packages
14. What does `satisfies` primarily do?
    A. validate JSON at runtime B. check a constraint while preserving inference
    C. force a cast D. emit an interface E. install declarations
15. Which file contains only type declarations and emits no JavaScript?
    A. `.d.ts` B. `.map` C. `.json` D. `.css` E. `.lock`
16. Which observation establishes that evaluation reached the
    body of the selected module?
    A. Status 200 B. A JavaScript media type C. The source appears
    in Sources D. The module's own top-level mark E. The browser requested a dependency
17. Which comparison best separates a missing module from a
    module response served as plain text?
    A. HTTP status and Content-Type B. Seat counts C. Number of exports
    D. Number of TypeScript declarations E. Module file size
18. Which configuration makes TypeScript report errors in
    JavaScript files without writing compiled files?
    A. `types` alone B. `checkJs` and `noEmit` with JavaScript included
    C. `target` alone D. `skipLibCheck` E. `lib: ["DOM"]`
19. Which check rejects 13 registrations for 12 seats when both
    counts are numbers?
    A. Import resolution B. `@typedef` C. JSON syntax
    D. Media type E. The model's runtime capacity rule
20. From a document at `/campus/`, where does a script URL
    beginning with `/assets/` resolve?
    A. The document's directory B. A new origin C. The origin root
    D. The project source folder E. The operating system root
21. The entry module runs, but an app-owned JSON request
    goes to `/data/event.json` instead of `/campus/data/event.json`.
    Which change addresses the failed request?
    A. Edit the data values B. Enable type checking C. Install a source map
    D. Use the application base when constructing the data URL E. Rename the HTML

## Quiz answers and explanations

For each answer you missed, name the evidence that would have
changed your choice. Revisit the browser trace from Section 9.1
for the questions about module failures.

1. **B.** Module imports observe live exported bindings. They are not global,
   frozen copies or package-search instructions.
2. **C.** The lockfile records exact resolution and integrity data. The manifest
   records declared ranges.
3. **A.** `npm ci` reproduces a compatible committed lock and fails on drift.
4. **C.** `unknown` preserves uncertainty and requires narrowing; `any` removes
   the check.
5. **B.** Prettier formats. The checker, browser and network tools answer other
   questions.
6. **C.** Type-only constructs are erased; the runtime executes JavaScript.
7. **C.** Each discriminated alternative represents one legal state with its
   required data.
8. **B.** A selector can match no node. A generic argument does not create it.
9. **C.** Publicly exposed Vite environment values can be embedded in downloaded
   assets and therefore cannot hold secrets.
10. **C.** Generated files should be reproduced from corrected source or
    configuration.
11. **B.** Fetch and parse succeeded, but the requested binding could not be linked.
12. **C.** A peer dependency declares compatibility expected from the consuming host project.
13. **D.** Vite transformation and TypeScript's graph-wide checking are separate evidence lanes.
14. **B.** `satisfies` checks compatibility without discarding useful inferred literal structure.
15. **A.** A declaration file supports checking but provides no runtime implementation.
16. **D.** The mark records a statement that actually ran.
    Fetching the module and its dependency and seeing source or a
    media type are observations from before evaluation.
17. **A.** The missing file gives a failed response in this lab.
    The plain-text case returns `200` with an unsupported media type,
    so the header evidence identifies the browser's rejection.
18. **B.** `allowJs` includes the JavaScript, `checkJs` checks it,
    and `noEmit` keeps the checker from writing output.
19. **E.** Both numbers pass the field type check and parse
    successfully. The relationship `registered <= capacity`
    is a runtime domain rule.
20. **C.** A leading slash starts at the origin root. The
    document's path does not become part of that address.
21. **D.** The data call determines its own address. In this
    application the public JSON belongs under the app's base.

---

# 13. Summary and glossary

A module graph makes dependencies explicit. Package metadata and a reviewed
lockfile make the toolchain reproducible. Vite provides distinct development and
production paths. Formatting, linting, type checking, tests, builds and browser
inspection contribute different evidence. TypeScript rejects many inconsistent
uses before execution, but its types are erased. External data must still be
validated at runtime. Strict types are most valuable when they express real
domain states and preserve information across boundaries. Import maps and
package entry points are host-specific resolution contracts; declaration files
describe runtime libraries without implementing them; an SBOM inventories the
dependency graph without certifying it.

**Table 7.9 - Chapter glossary**

| Term | Meaning in this chapter |
|---|---|
| module | scoped source unit with explicit imports and exports |
| module graph | modules connected by dependency edges from an entry |
| package | directory and metadata that can be installed or published |
| dependency | external package required by a project or another package |
| lockfile | generated record of exact package resolution and integrity |
| static analysis | source reasoning performed without executing every runtime path |
| narrowing | using evidence to reduce a union to compatible alternatives |
| generic | type parameter that preserves a relationship between positions |
| discriminated union | alternatives distinguished by a shared literal property |
| type guard | runtime boolean check connected to static narrowing |
| type erasure | removal of type-only syntax before JavaScript executes |
| source map | mapping between generated and authored source positions |
| HMR | Hot Module Replacement; development-time module update mechanism |
| import map | browser mapping from module specifiers to URLs |
| linking | phase that connects imports to exported bindings before evaluation |
| SBOM | Software Bill of Materials; component and version inventory |
| declaration file | `.d.ts` type description with no JavaScript implementation |
| `satisfies` | compatibility check that preserves the expression's inferred type |

Table 7.9 is a retrieval aid, not a substitute for the mechanisms and evidence
developed throughout the chapter.

## Instructor guide

Suggested timing is three 110-minute meetings plus laboratory. In meeting one,
trace native module requests and physically arrange printed module cards into a
graph, then classify resolution, fetch, parse, linking and evaluation failures.
In meeting two, inspect package metadata, dependency roles, the lockfile, an SBOM
and one peer-dependency conflict without forcing it; connect these artifacts to
Vite development and production paths. In meeting three, contrast static claims
with runtime evidence, live-code a discriminated union, `satisfies`, a generic
relationship and validator, and finish with the evidence lanes. Pause before
every command and ask what a successful result would prove.

Common misconceptions are that TypeScript runs in the browser, an assertion
validates data, a development server is the deployed server, `npm audit` proves
security, and a green typecheck proves behavior. Assess explanations and evidence,
not only a final screenshot. For accommodations, supply the module graph and
command transcript in advance, allow keyboard-only demonstration, and provide a
reduced fixture while retaining the same type and validation boundaries.

In the native module workshop, ask students to predict which of the
failing imports will add a mark before they run the cases. Have them
use the Network record and the browser's message to explain why two
requests with status 200 can still fail at different stages.

For the checked JavaScript workshop, have students predict which
failure TypeScript can report before the browser runs. Then show
the two rejected JSON responses after a successful project check
and ask which guard rejected each record.

## Standards and further study

- [ECMAScript modules](https://tc39.es/ecma262/#sec-modules) defines the language
  model behind imports, exports, linking and evaluation.
- [WHATWG HTML module scripts](https://html.spec.whatwg.org/multipage/webappapis.html#integration-with-the-javascript-module-system)
  defines browser fetching and integration of module scripts.
- [MDN JavaScript modules](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules)
  provides approachable browser examples and troubleshooting.
- [npm package.json](https://docs.npmjs.com/cli/v11/configuring-npm/package-json/)
  and [package-lock.json](https://docs.npmjs.com/cli/v11/configuring-npm/package-lock-json/)
  document package metadata and reproducible resolution.
- [Node.js packages](https://nodejs.org/api/packages.html) documents ESM/CommonJS
  detection, package entry points, `exports`, `imports` and conditional exports.
- [npm SBOM](https://docs.npmjs.com/cli/v11/commands/npm-sbom/) documents the
  component-inventory command and its supported output formats.
- [Vite guide](https://vite.dev/guide/) documents the development server,
  production build, environment values and current tool behavior.
- [TypeScript Handbook](https://www.typescriptlang.org/docs/handbook/intro.html),
  especially modules, narrowing, object types and generics, is the primary
  language-tool reference.
- [Type declarations](https://www.typescriptlang.org/docs/handbook/2/type-declarations.html)
  explains `.d.ts`, built-in libraries, bundled types and DefinitelyTyped;
  [TypeScript 6.0 notes](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-6-0.html)
  document the update-sensitive `types` default and current compiler changes.
- [ESLint configuration](https://eslint.org/docs/latest/use/configure/configuration-files)
  and [Prettier configuration](https://prettier.io/docs/configuration) explain the
  repository-local static-analysis and formatting contracts.
- MIT Software Construction and Stanford's modern web-programming materials are
  useful pedagogical comparisons for typed interfaces, modules and engineering
  evidence; official tool documentation remains authoritative for current syntax.
- [University of Helsinki Full Stack Open: TypeScript](https://fullstackopen.com/en/part9)
  provides a current exercise-oriented comparison for typed web application work.

**Technical review:** 9 December 2026. The tested project pins Node.js 26,
TypeScript 6.0.2, Vite 8.4.2, ESLint 10.16.0, typescript-eslint 8.75.0, Prettier
3.10.2 and tsx 4.23.15. Review runtime support, peer ranges, security advisories,
browser module behavior and build output before each semester. The newest tool
in isolation is not automatically the newest mutually compatible toolchain.
