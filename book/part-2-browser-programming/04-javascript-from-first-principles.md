# Session 4 - JavaScript from First Principles

JavaScript turns the static Campus Hub page into a program. This chapter begins
before the first line of code. It assumes that you may never have installed a
programming runtime, opened a project folder, used a terminal, or interpreted an
error message. We will prepare the computer, run one deliberately small program
in Node.js, run another in a browser, and learn how to tell source code from its
output. Only then will we introduce values, names, decisions, repetition,
functions, arrays, objects, errors, and tests. The second half then develops the
language model that short introductions often omit: execution contexts,
closures, first-class functions, method calls, prototypes, classes, keyed
collections, iteration, JavaScript Object Notation (JSON), Unicode-aware text,
dates, internationalization, regular expressions, and modules.

Document Object Model (DOM) manipulation begins in Chapter 5. Keeping that
boundary clear is useful: first we learn the JavaScript language, and then we use
browser facilities to change a page. A reader who already programs should still
complete the environment checks because later laboratories depend on the same
folders, commands, and evidence.

## Session map

Table 4.1 maps each learning phase to the evidence students and instructors can
inspect before moving forward.

**Table 4.1 - Session 4 learning sequence and evidence**

| Phase | Main question | Evidence |
|---|---|---|
| Orient | Where does JavaScript run? | Browser and Node.js produce distinguishable results |
| Represent | What kinds of values can a program hold? | Predicted types and evaluated expressions |
| Decide and repeat | How does execution choose a path or revisit work? | Traced branches and loop iterations |
| Abstract | How does a function turn inputs into a result? | Calls, returns, and scope traces |
| Model | How do arrays and objects represent Campus Hub data? | Filtered and summarized event records |
| Verify | How do we know the program is correct? | Passing tests plus inspected browser output |

## Prerequisites

You need ordinary familiarity with opening files and visiting a web address.
Chapter 0 remains the complete orientation reference, but this chapter repeats
the exact preparation needed for JavaScript so that no reader is blocked by an
unexplained tool. No previous programming course is assumed. Readers with prior
programming experience should still complete the JavaScript-specific checkpoints
on equality, coercion, scope, and mutation.

## Learning outcomes

After this chapter, you should be able to:

1. install or verify the editor, browser, Git, Node.js, and npm required by the course;
2. identify the project folder, current terminal directory, source file, command, and output;
3. create and run a first JavaScript file with Node.js and in a browser;
4. distinguish the ECMAScript language from browser and Node.js host facilities;
5. create and inspect primitive values, arrays, objects, and functions;
6. choose `const` or `let` deliberately and explain `var` scope, initialization, redeclaration, and hoisting in legacy code;
7. trace expressions, statements, branches, and every basic loop form, including its state, condition, progress, and exit;
8. explain strict equality, truthiness, conversion, `null`, and `undefined`;
9. design functions with required, default, rest, and destructured inputs; consistent return shapes; and useful errors;
10. distinguish direct, method, constructor, callback, indirect, bound, recursive, and immediately invoked calls;
11. transform and manipulate arrays while stating whether each operation mutates, copies, searches, or accumulates;
12. explain the difference between rebinding a name and mutating an object;
13. diagnose syntax, reference, type, and assertion failures from evidence; and
14. write and run small automated tests with Node.js;
15. trace the call stack and explain how a closure retains lexical bindings;
16. distinguish a method call's `this` value from an ordinary function call;
17. explain prototype delegation and use a class when it clarifies a data model;
18. choose among arrays, objects, `Map`, and `Set` from the required operations;
19. convert data deliberately at JSON, date, text, and regular-expression boundaries;
20. read an ECMAScript module graph built from `export` and `import`; and
21. identify which language concerns are complete here and which browser,
    asynchronous, and tooling concerns continue in Chapters 5-7.

---

# 0. Prepare the computer and run your first JavaScript

A programming language is learned by making predictions and checking them
against a running program. Reading alone cannot provide that feedback. Before we
study JavaScript vocabulary, we therefore need a small, dependable path from a
file you edit to output you can observe.

Figure 4.1 shows the complete beginner workflow. The boxes are sequential steps,
not alternative technologies. Visual Studio Code edits the source file. Node.js
executes it. The terminal shows the output. Git records the useful change after
the program behaves as intended.

<!-- figure:javascript-first-run-workflow -->

Keep a three-column record during the first run. Write down the file you saved,
the program that ran it, and what you observed. A stale tab after an edit and a
terminal pointed at another directory can otherwise look like faults in the
JavaScript. This record gives you a way to locate the mismatch before changing
the source.

## 0.1 Understand the five tools before installing them

The tools have different responsibilities.

- **Visual Studio Code (VS Code)** is the text editor used to open the project
  folder and write source files. It does not become JavaScript merely because a
  file is open in it.
- **Node.js** is a JavaScript runtime: a program that can read and execute a
  JavaScript file outside a browser.
- **npm** is the package manager installed with Node.js. It reads project
  instructions from `package.json` and runs named scripts such as `npm test`.
  Its official name is written lowercase and is not expanded as a current
  acronym. npm is not the JavaScript language and it is not the web server itself.
- A **web browser** runs client-side JavaScript and supplies browser Application
  Programming Interfaces (APIs) such as the DOM, events, and network requests. We use an up-to-date Chromium-
  based browser and also test important work in Firefox.
- **Git** records versions of the project. GitHub stores a remote copy and helps
  people collaborate, but Git and GitHub do not execute JavaScript.

Table 4.2 gives the command or visible evidence that proves each required tool is
available. A successful installation is not established by remembering that an
installer was clicked; it is established by current evidence.

**Table 4.2 - JavaScript workstation tools and verification evidence**

| Tool | Purpose in this chapter | Verification evidence |
|---|---|---|
| VS Code | Edit the complete project folder and its files | The Explorer shows `package.json` and the `labs` folder |
| Node.js 26 Long-Term Support (LTS) | Execute JavaScript and course tools | `node --version` prints a value beginning with `v26.` |
| npm | Run commands defined by the project | `npm --version` prints a version number |
| Browser | Run client-side code and expose Developer Tools | The Console accepts `2 + 3` and displays `5` |
| Git | Record and inspect changes | `git --version` prints a version number |

The course is tested with the latest available patch release in the Node.js 26
Long-Term Support (LTS) line. “LTS” means that the release line receives a longer
period of maintenance than a short-lived current release. Use the newest 26.x
patch offered by the official Node.js download page; do not search for an old
patch number copied from a screenshot. The repository records the expected major
version in both `.nvmrc` and the `engines.node` field of `package.json`.

Check which prompt you are looking at before entering a command. A shell prompt
runs programs. The Node interactive prompt and the browser Console evaluate
JavaScript. Try `typeof document` in the browser Console and in an ordinary
Node session. The operator has the same language rules in both places. The
browser supplies a document for the page, so the available names differ.

## 0.2 Install Node.js on Windows, step by step

If `node --version` already reports `v26.x.x`, continue to Section 0.4. Otherwise,
use the following sequence.

1. Open a browser and visit the official download page at
   `https://nodejs.org/en/download`.
2. Select the latest **LTS** release in the 26.x line and the Windows Installer
   for your computer. Most current Windows computers use the x64 installer; an
   ARM-based Windows computer needs the ARM64 installer. Open **Settings > System
   > About > System type** if you do not know the architecture.
3. Open the downloaded `.msi` file. Windows may ask whether the installer is
   allowed to make changes. Confirm only when the publisher and download source
   are the official Node.js project.
4. Accept the license and keep the default installation features, including npm
   and the option that adds Node.js to `PATH`. `PATH` is the operating system's
   list of folders searched when you type a command such as `node`.
5. Finish the installer. Close every old Command Prompt, PowerShell, and VS Code
   terminal window. An already-open terminal may not know about the updated
   `PATH`.
6. Open a new terminal and run `node --version`, followed by `npm --version`.

On macOS, use the official `.pkg` installer for the current LTS release, finish
the installer, open a new Terminal window, and run the same verification
commands. On Linux, prefer the installation method approved for the course or
institution; distribution repositories can provide a different major version.
Whatever installation method is used, the evidence required by this book is the
same: a new terminal must report Node.js 26 and a working npm command.

Do not use an online playground as a substitute for this setup. Playgrounds are
useful for experiments, but they do not teach the local folders, module files,
tests, server process, and Git workflow used throughout the course.

If the version differs from `.nvmrc`, run `Get-Command node` in PowerShell
or `where node` in Command Prompt. These commands identify the installation
the current shell can find. Open a fresh terminal after changing a version or
installation path and verify the version there before running chapter tests.

## 0.3 Install or verify Visual Studio Code

Visit the official download page at `https://code.visualstudio.com/Download`.
On Windows, the **User Installer** is appropriate for most students because it
installs for the current account without requiring a system-wide installation.
Run the installer and keep the option that adds the `code` command to `PATH` when
it is offered. Then close and reopen terminals.

Open VS Code. Choose **File > Open Folder**, select your personal coursework
repository, and choose **Select Folder**. A folder opened this way is the
workspace. In the Explorer at the left, confirm that `package.json`, `labs`, and
`scripts` are visible at the top level. Opening only `events.js` is not
equivalent: npm commands depend on the project root that contains
`package.json`.

If VS Code displays **Workspace Trust**, trust the folder only if it is your own
coursework clone or the authorized course repository. Restricted Mode is the
appropriate place to inspect unfamiliar code before allowing it to run.

Use the Explorer and terminal as two independent checks. The editor tab tells
you which file is open and whether the buffer has been saved. The terminal
shows the directory and files on disk. If a beginner sees `hello.js` in the
Explorer and Node reports it missing, check both views and look for names such
as `hello.js.txt` before editing the program.

## 0.4 Open the correct terminal and prove its current directory

In VS Code, choose **Terminal > New Terminal**. The terminal panel normally
opens below the editor. The text before the cursor is the **prompt**. For
example, PowerShell may display the following prompt.

```text
PS C:\Users\Student\Documents\GitHub\web-programming-coursework-2026_Fall>
```

Do not type the `PS`, the path, or the final `>` when copying a command. They are
evidence showing which shell is running and which directory it currently uses.
Type the following commands one line at a time, pressing Enter after each line.

```text
dir package.json
node --version
npm --version
git --version
```

On macOS or Linux, `ls package.json` replaces `dir package.json`; the other
commands are the same. Stop if the first command says that `package.json` cannot
be found. The terminal is not at the repository root. Use **File > Open Folder**
again, or change directory with `cd` followed by the exact repository path. A
path containing spaces must be enclosed in quotation marks.

```text
cd "C:\Users\Student\Documents\GitHub\web-programming-coursework-2026_Fall"
```

Figure 4.2 distinguishes three things beginners often merge together: the file
saved on disk, the command typed into a shell, and the output produced by the
runtime. Editing the file does nothing until the updated file is saved and run.

<!-- figure:javascript-source-command-output -->

A path is relative to the process that resolves it. `node hello.js` resolves
the entry filename from the shell's working directory. An import such as
`./events.js` in a JavaScript module resolves from the importing module.
These two bases can differ. Keep both in mind when you later run a chapter
example from the repository root.

## 0.5 Create and run the first Node.js program

In the VS Code Explorer, expand `labs`, expand `week-04`, and open `hello.js`.
If your instructor has asked you to create the file, right-click `week-04`,
choose **New File**, type `hello.js`, and press Enter. The `.js` extension tells
tools that the file contains JavaScript source code.

Enter the following program exactly, then save it with **File > Save** or
Ctrl+S on Windows and Linux, or Command+S on macOS.

```js
const courseName = "Web Programming";
const sum = 2 + 3;

console.log(`Hello from ${courseName}!`);
console.log(`Two plus three is ${sum}.`);
```

Before running it, read the punctuation. Table 4.3 names each important symbol
and explains the job it performs in this first program.

**Table 4.3 - Symbols in the first JavaScript program**

| Source text | Meaning in this program |
|---|---|
| `const` | Declare a name that will not be assigned a different value later |
| `courseName` and `sum` | Names chosen by the programmer; JavaScript is case-sensitive |
| `=` | Assign the value on the right to the name on the left; it does not mean equality here |
| `"Web Programming"` | A string value: a sequence of text characters |
| `2 + 3` | An expression that adds two number values and produces `5` |
| `` `...${...}...` `` | A template literal that inserts an evaluated expression into text |
| `console.log(...)` | Call the `log` function of the host's `console` object |
| `(` and `)` | Enclose the argument supplied to the function call |
| `.` | Select the named `log` property from `console` |
| `;` | Mark the intended end of a statement in this course's style |

From the repository root, run the file with Node.js.

```text
node labs/starters/week-04/hello.js
```

Expected terminal output follows. Do not type these two output lines as commands.

```text
Hello from Web Programming!
Two plus three is 5.
```

Change `2 + 3` to `2 * 3`, save, predict the new result, and run the same command
again. If the output still says `5`, the file was probably not saved or a
different file was executed. This small experiment establishes an essential
cycle: edit, save, predict, run, observe, and explain.

Change a character in the message, save, and run the same command again. The
changed output proves you ran the edited file. Then run the original command
after returning to the repository root and compare the result with the full
relative path. This gives you separate evidence for the file contents and the
shell's starting location.

## 0.6 Run JavaScript in a browser

Node.js and a browser both implement JavaScript, but they are different host
environments. Open `hello-browser.html`. Near the end of its `<body>`, the
following element asks the browser to obtain and execute another file.

```html
<script src="hello-browser.js"></script>
```

The `src` attribute is a relative Uniform Resource Locator (URL). From
`hello-browser.html`, it identifies the neighboring `hello-browser.js` file. The
closing `</script>` tag is required even when the code lives in a separate file.

Separate request success from program success. In the Network panel, reload
and inspect the document and script rows. A successful script response shows
that the browser received its bytes. If the target text stays unchanged, look
in Console for an exception and in Elements for the node the script attempted
to update. Follow the first missing piece of evidence.

### Four files that answer four different questions

The Week 4 folder contains two deliberately small orientation programs and one
integrated Campus Hub program. The files are not duplicate versions of the same
page. Each file has one responsibility, one execution host, and one place where
its result becomes visible.

`hello.js` is the smallest **Node.js entry file**. Node.js reads it directly when
you type `node labs/week-04/hello.js`; no browser and no HTML document is
involved. Its messages appear in the terminal. We use this file first because it
isolates the language from browser loading, page structure, and the DOM.

`hello-browser.html` is the smallest **browser entry document**. It is the URL
the browser requests and the document the browser displays. Near the end of its
body, its `script` element requests `hello-browser.js`.

`hello-browser.js` is the corresponding **browser JavaScript source file**. It
calculates the same kind of simple values as `hello.js`, but it executes inside
the browser host and writes its evidence to Developer Tools > Console. Visiting
the `.js` URL by itself only displays or downloads source text; it does not create
the HTML page that gives the script a document context.

`index.html` is the **full Week 4 Campus Hub laboratory page**. It is not needed
for the two-message orientation exercise. It loads `events.js` as an ECMAScript
module, provides the visible `#program-output` element, and becomes the browser
interface for the event calculations developed throughout the laboratory.
`events.js` exports reusable domain functions so the browser page and automated
tests can use the same calculations.

Table 4.4 makes the two learning tracks explicit. A command is typed in the
terminal; a URL is entered in the browser address bar. Do not type a URL into
PowerShell, and do not type a Node.js command into the browser.

**Table 4.4 - Responsibilities of the Week 4 entry and source files**

| File | Role and host | How it starts | Where to observe the result | Direct dependency |
|---|---|---|---|---|
| `hello.js` | Minimal Node.js entry file | `node labs/week-04/hello.js` | Terminal | None |
| `hello-browser.html` | Minimal browser entry document | Visit `/hello-browser.html` through the local server | Visible heading plus Network evidence | Requests `hello-browser.js` |
| `hello-browser.js` | Minimal browser program | Loaded by the preceding `script` element | Developer Tools > Console | Uses the browser's `console` |
| `index.html` | Complete Week 4 Campus Hub laboratory page | Visit `/` through the local server | Page, Console, and Network | Imports `events.js` |
| `events.js` | Reusable event data and JavaScript module | Loaded by `index.html` and imported by tests | `#program-output`, Console, and test report | Exports event functions |

The browser pair still illustrates an important separation. `hello-browser.html` is the document
the browser displays. It gives the page its structure and meaning: headings,
paragraphs, links, and the place where the browser may load a program. It can be
opened and read as a document even when JavaScript is disabled.

`hello-browser.js` is a JavaScript source file. It contains instructions for the
JavaScript engine, such as calculating `2 + 3` and writing messages with
`console.log()`. It is not a second page and it is not HTML. The browser does not
execute it merely because both files are in the same folder; the `script` element
creates the explicit relationship.

Keeping the files separate gives each one a clear responsibility. HTML describes
the document, CSS describes presentation, and JavaScript describes computation
and interaction. The same JavaScript file can serve several pages, the HTML can
remain meaningful when the script fails, and each file can be tested and edited
without hiding one language inside another. In a larger application this
separation also makes the Network panel, source control history, and error
messages easier to interpret.

The browser follows the path in Figure 4.3. It first receives the HTML document,
discovers the script reference while parsing it, requests the JavaScript file,
and only then executes the source. If the HTML request succeeds but the script
request returns `404`, the page can still appear while the Console remains empty.
That is why the two files must be debugged separately: inspect the HTML request
and the script request in Network, then inspect execution messages in Console.

Start the local server from the repository root.

```text
npm run serve:week04
```

Leave that terminal open. When it prints a line containing
`http://localhost:8000/`, the server is waiting for browser requests; the absence
of a new prompt is normal. Open a second terminal for later commands.

In the browser, visit
`http://localhost:8000/hello-browser.html`. Open Developer Tools with F12 or
Ctrl+Shift+I on Windows and Linux, or Command+Option+I on macOS. Select
**Console**. The two messages from the JavaScript file should appear there.

Figure 4.3 shows the path. The browser first requests the HyperText Markup
Language (HTML) document. After
parsing the `script` element, it makes a second request for the JavaScript file.
Only then can the JavaScript engine execute the source and write to the Console.
These requests happen in sequence; the HTML file does not physically contain the
external JavaScript file.

<!-- figure:browser-javascript-load-path -->

Figure 4.4 shows the broader Week 4 relationship as two labeled execution paths.
The upper path teaches the smallest browser loading cycle. The lower path is the
continuing application. Neither path replaces the Node.js-only `hello.js`
experiment.

<!-- figure:javascript-four-file-map -->

The Console is a developer evidence panel, not part of the visible web page.
Changing page content uses the DOM and begins in Chapter 5. For now, logging is a
controlled way to observe values without adding another new concept.

Open the starter's index page and greeting page in separate tabs. Observe the
address bar and script requests after each reload. You can then identify the
entry point from both the document requested and the script it loads. This
routine becomes especially useful when the repository later contains several
programs that look similar on screen.

## 0.7 Read the first failures instead of starting over

An error message is a report about an attempted operation. Read it before
changing anything. Table 4.5 maps common observations to the first useful check.

**Table 4.5 - First-run symptoms, meanings, and next checks**

| Observation | Likely meaning | First check or repair |
|---|---|---|
| `'node' is not recognized` or `command not found` | The shell cannot find Node.js | Install Node.js, close all terminals, then open a new one and run `node --version` |
| `Cannot find module ...hello.js` | Node.js cannot find the named file at that path | Run `dir labs\week-04` on Windows or `ls labs/week-04`; compare spelling and current directory |
| npm reports `ENOENT` for `package.json` | npm searched the wrong directory | Run `dir package.json`; return to the repository root before the npm command |
| The server command prints no prompt afterward | The server is still running normally | Leave it open; use a second terminal for tests and Git |
| The browser says it cannot reach the site | No server is listening at that address and port | Read the server terminal; start the server and copy the printed URL exactly |
| The HTML appears but no Console message appears | The script was not loaded or did not execute | Save both files, reload, inspect Console, then inspect the Network request for `hello-browser.js` |
| Network shows `404` for the script | The requested URL does not match an available file | Compare `src`, capitalization, filename, and folder location |
| `SyntaxError` names a line | JavaScript could not parse the source | Inspect that line and the preceding line for a missing quote, bracket, parenthesis, or backtick |
| `EADDRINUSE` mentions port 8000 | Another process already owns the port | Return to the earlier server terminal or stop that process with Ctrl+C before restarting |

Do not respond to every failure by reinstalling software. Installation repairs a
missing tool; it does not repair a misspelled filename, unsaved source, wrong
directory, or syntax error. Diagnose the boundary named by the evidence.

Keep the first failure in your notes even after fixing it. Record the command
or address, the evidence panel, the first reported error, and the single
change you tried. If the next run reaches a different error, your correction
may have moved the program past the earlier boundary.

---

# 1. A program is an ordered explanation for a machine

The Campus Hub page already contains information and presentation, but HTML and
Cascading Style Sheets (CSS) do not calculate how many seats remain. A program supplies an ordered set of
instructions and decisions. Given capacity `80` and registrations `62`, it can
evaluate `80 - 62`, name the result, classify the event as open, and produce a
summary.

```js
const capacity = 80;
const registered = 62;
const remaining = capacity - registered;

console.log(remaining);
```

The expected console output is the number `18`. The code is source text; `18` is
runtime evidence. A semicolon ends each declaration here. JavaScript can insert
some omitted semicolons, but this course writes them consistently so statement
boundaries remain visible to beginners.

Figure 4.5 separates the language from two environments that can execute it.
Both environments understand subtraction, bindings, arrays, and functions. A
browser additionally supplies `document`, while Node.js supplies objects such as
`process`. Neither host object is part of the core language.

<!-- figure:javascript-host-boundary -->

Trace a calculation on paper before running it. Record the inputs, each changed
binding, and what was printed. Then vary a single input and predict the new
result. The trace makes it possible to tell whether a value was computed
incorrectly or the correct value reached the wrong output.

## 1.1 ECMAScript and JavaScript

ECMAScript is the standardized language specification. JavaScript is the name
used for implementations of that language together with the surrounding
platform in which code runs. The standard defines values, operators, statements,
functions, objects, and built-in facilities. HTML, the DOM, browser storage, and
Node.js file access come from hosts and are studied at the appropriate boundary.

When researching a feature, ask two questions. Which standard specifies the
behavior, and which environment supplies the capability? The ECMAScript
specification describes array methods and modules. Browser documentation
describes the DOM and how a document requests its scripts. This distinction
helps you find the right explanation for each symptom.

## 1.2 Your first file, from an exact directory

The first program proved that one file can execute. We now move to the continuing
Campus Hub example. In your personal coursework repository, open
`labs/week-04/events.js` in Visual Studio Code. From a terminal whose current
directory contains `package.json`, run:

```text
npm run serve:week04
```

Keep that terminal open; it is the server terminal. Visit
`http://localhost:8000/`, open Developer Tools, and select **Console**. The
starter prints a table of three event objects. If the page does not load, first
inspect the server terminal. If the page loads but the table is absent, inspect
the Console and Network panels for a failed `events.js` request or a JavaScript
error.

Write both invocations in your notes, including the starting directory. Type
the command without copying the terminal prompt or the printed output. If the
two invocations produce different messages, inspect the resolved entry file
and the working directory before comparing the language behavior.

## 1.3 Execution order, comments, and case sensitivity

For the synchronous programs in this chapter, JavaScript normally evaluates
statements from top to bottom. A later statement can use a binding created by an
earlier declaration. Moving `console.log(sum)` above `const sum = 2 + 3` causes
an error because the program tries to read the binding before initialization.
Asynchronous work changes the timing model and is introduced in Chapter 6.

JavaScript is case-sensitive. `eventTitle`, `eventtitle`, and `EventTitle` are
three different names. Choose one spelling and capitalization, then use it
consistently. Course code uses lower camel case for variables and functions: the
first word begins in lowercase and each later word begins with a capital, as in
`seatsRemaining`.

Comments explain intent that the code itself cannot express clearly.

```js
// One-line comment: registration cannot create a negative seat count.
const remaining = Math.max(0, capacity - registered);

/* A block comment can span
   more than one source line. */
```

The engine ignores comments, but a comment is not a place to preserve obsolete
code. Git already records history. Prefer a meaningful name and a clear function
over a comment that merely translates syntax into English.

A line break can change program meaning. Write the value immediately after
`return` because the language may end a return statement at the line break.
If a multiline expression is clearer, open parentheses on the `return` line.
Compare that case with a comment that explains why exactly two seats should be
accepted. The comment records the policy and the condition implements it.

---

# 2. Values have types; bindings have names

A **value** is data the program can work with. A **type** describes the operations
and behavior associated with a value. JavaScript has seven primitive types:
string, number, bigint, boolean, undefined, symbol, and null. Everything else is
an object; arrays and functions are specialized objects.

JavaScript is dynamically typed. The value has a type at runtime; a variable
declaration does not permanently acquire one type from its name. A `let` binding
can therefore refer to a number and later to a string. That flexibility does not
make the two values interchangeable. Reliable programs keep a stable meaning for
each binding and validate data when it crosses a boundary.

A value written directly in source, such as `18`, `true`, or `"open"`, is a
**literal**. A program can also obtain values by evaluating expressions, reading
input, calling functions, or receiving network data. The same displayed text can
hide different types: the number `18` can be added numerically, while the string
`"18"` is text until deliberately converted.

To read an expression, first identify the value of each piece, then apply the
operator. In `"18" + 2`, the left operand is text, so `+` joins text and produces
`"182"`. In `18 + 2`, both operands are numbers and the result is `20`. The
characters look similar when printed, but the values have different types and
therefore different behavior. This is why input from a text field should be
converted and checked before arithmetic.

Table 4.6 collects the value categories used in this chapter. The examples are
values, while the final column explains the boundary that matters in programs.

**Table 4.6 - JavaScript values introduced in this chapter**

| Type | Example | Purpose and important boundary |
|---|---|---|
| String | `"Robotics night"` | Text; strings are immutable sequences |
| Number | `18`, `2.5`, `NaN`, `Infinity` | Floating-point numeric values; integers share this type |
| BigInt | `9007199254740993n` | Integers beyond safe Number precision; cannot be mixed directly with Number arithmetic |
| Boolean | `true`, `false` | Logical outcomes used by conditions |
| Undefined | `undefined` | Commonly means no value has been supplied or produced |
| Null | `null` | An intentional absence chosen by the program or data contract |
| Symbol | `Symbol("id")` | A unique primitive key; important later, uncommon in beginner application data |
| Object | `{ title: "Robotics night" }` | A mutable collection of keyed properties |

Use `typeof` as an observation tool, not as a complete theory of values.

```js
typeof "Robotics night"; // "string"
typeof 18;               // "number"
typeof true;             // "boolean"
typeof undefined;        // "undefined"
typeof null;             // "object" - a long-standing historical result
typeof [];               // "object"
typeof function () {};   // "function"
```

Use `Array.isArray(value)` to distinguish arrays from other objects. Test for
`null` directly with `value === null`; do not infer that `null` is an ordinary
object from the historical `typeof` result.

A value can pass a type check and still be unusable for the domain. Both
`-1` and `NaN` have type `number`, and a capacity should be a nonnegative
safe integer. Say the rule in words before writing checks. For a record-shaped
value, establish that it exists and has the right fields before using those
fields. This separates language type from the application contract.

## 2.1 Expressions produce values

An expression can be evaluated to produce a value. `capacity - registered`,
`event.title`, and `seatsRemaining(event)` are expressions. A statement performs
an action in the program's execution, such as declaring a binding or choosing an
`if` branch. Figure 4.6 traces tokens through evaluation and assignment.

<!-- figure:javascript-evaluation -->

Evaluation works from smaller expressions toward a result. In
`capacity - registered`, JavaScript first reads the two operand values and then
applies subtraction. Parentheses make grouping explicit. Prefer
`(registered / capacity) * 100` to relying on a reader to remember every
precedence rule. Parentheses do not turn a value into a function call unless they
follow a callable expression.

For a nested expression, read the inner result before the outer operation.
In `formatSeats(capacity - registered)`, the subtraction produces the argument
and the call can produce a string. If the final string is wrong, log the
intermediate number during diagnosis and remove the diagnostic when the test
captures the behavior.

## 2.2 `const`, `let`, and the meaning of reassignment

A declaration creates a **binding**, which connects a name to a value.

```js
const eventTitle = "Robotics night";
let registered = 62;
registered = registered + 1;
```

A declaration contains a keyword, an identifier, an assignment operator, an
initializer expression, and normally a semicolon. An **identifier** is a legal
source name. It may contain letters, digits after the first character,
underscores, and dollar signs, but it cannot contain spaces or be a reserved word
such as `if`. Prefer names that express domain meaning; `remainingSeats` carries
more information than `x`.

Use `const` by default. It prevents the name from being assigned a different
value. Use `let` when reassignment is part of the algorithm, as with a counter.
This is a design signal rather than a claim that a `const` value is eternally
unchangeable. The question is whether the **binding** will point to a different
value. A counter needs `let`; a reference that remains connected to the same
array normally uses `const`, even if an array method later changes that array.

`const` does not freeze an object:

```js
const event = { registered: 62 };
event.registered = 63; // mutation is allowed
// event = {};         // rebinding would fail
```

The binding remains connected to the same object; a property inside that object
changed. Figure 4.12 later makes this distinction visible.

When reading a change, identify its target. `event = nextEvent` writes to a
binding. `event.registered += 1` writes to a property on the referenced
object. For a read-only snapshot, decide which nested values must also be
protected. A shallow freeze only affects the immediate object.

## 2.3 Why `var` exists, how it behaves, and why modern code is cautious

Older JavaScript used `var` before `let` and `const` were added in ECMAScript
2015. You will encounter it in established applications, older books, interview
questions, and code copied from pre-2015 examples. A professional reader must
therefore understand `var`; avoiding it without understanding it leaves a real
language gap.

`var` is **function-scoped**, not block-scoped. An `if`, `for`, or ordinary
braced block does not contain the binding:

```js
function demonstrateVarScope() {
  if (true) {
    var message = "visible throughout this function";
  }
  console.log(message);
}

demonstrateVarScope();
// visible throughout this function
```

Replace `var` with `let` in that example and the final read throws a
`ReferenceError`, because the `let` binding belongs to the `if` block. That
smaller scope usually matches the programmer's intention and prevents unrelated
code later in the function from reusing the name accidentally.

A `var` binding is created and initialized to `undefined` when its containing
function or script environment is prepared. Its initializer still runs at the
original source position. This behavior is commonly described as **hoisting**:

```js
console.log(status); // undefined
var status = "open";
console.log(status); // "open"
```

The engine does not physically rewrite the file. A useful mental model is
`var status;` during environment setup, followed later by
`status = "open";`. By contrast, a `let` or `const` binding is inaccessible in
its temporal dead zone until its declaration is evaluated. Reading it early
throws instead of silently supplying `undefined`.

`var` also permits repeated declarations in the same scope. That compatibility
behavior can hide a mistaken duplicate name. Table 4.7 compares the three
declaration forms. The rule for new course code remains concise: use `const` by
default, `let` for deliberate reassignment, and read `var` accurately when
maintaining legacy code.

**Table 4.7 - Binding declarations and the differences that affect reasoning**

| Form | Scope | Read before declaration is evaluated | Redeclaration in same scope | Ordinary course use |
|---|---|---|---|---|
| `const` | Block | `ReferenceError` in temporal dead zone | Rejected | Default when the binding is not reassigned |
| `let` | Block | `ReferenceError` in temporal dead zone | Rejected | Counters and other deliberate reassignment |
| `var` | Function or script | `undefined` before initializer | Permitted in many cases | Understand legacy code; avoid in new modules |

When modernizing legacy code, check whether a `var` declared inside a branch
is read after the branch. Moving directly to a block-scoped declaration can
remove that name from the later block. Choose a scope that contains all the
needed reads, initialize it on every intended path, and run the existing tests
before migrating the next declaration.

## 2.4 Strings and template literals

Single and double quotes create strings. Backticks create a template literal,
which can interpolate an expression inside `${...}`.

```js
const message = `${eventTitle}: ${remaining} seats remaining`;
```

Interpolation converts the embedded result to text. It is clearer than a long
chain of `+` operations, where the same operator can mean numeric addition or
string concatenation.

Strings are immutable: operations produce new strings rather than changing the
characters inside an existing string. `message.length` reports the number of
UTF-16 code units, and `message[0]` reads the first one because indexes begin at
zero. Escape sequences represent characters that would otherwise end or disrupt
a literal: `"Line one\nLine two"` contains a newline, and `"She said \"hello\""`
contains quotation marks. Template literals can span lines, but preserve those
line breaks in the resulting string.

Common string operations return new strings. `trim()` removes whitespace at
the two ends, `toLowerCase()` changes letter case according to the method's
rules, `includes()` tests whether a substring occurs, and `slice(start, end)`
copies a range whose ending position is excluded. None modifies the original
string.

```js
const rawCategory = "  TECHNOLOGY  ";
const category = rawCategory.trim().toLowerCase();
console.log(category, category.includes("tech"));
```

Output:

```text
technology true
```

The original `rawCategory` still contains its spaces and uppercase letters.
This matters when normalizing user input: keep the received value if it is
needed for display or auditing, and use the normalized value for comparison.

Keep display text and a comparison key as separate values when the policy
calls for normalization. A search key may trim spaces and apply an explicit
case rule, while a displayed title keeps its spelling. Section 14.2 extends
this idea to Unicode and locale-aware text.

---

# 3. Operators create relationships

Arithmetic operators include `+`, `-`, `*`, `/`, `%`, and `**`. Comparison
operators such as `<`, `<=`, `>`, and `>=` produce booleans. Use strict equality
`===` and strict inequality `!==` for ordinary application comparisons.

An operator receives one, two, or sometimes three operands. The unary `-` in
`-capacity` has one operand; `capacity - registered` has two. Assignment `=`
stores a value in a binding or property. Equality `===` asks a question and
produces a boolean. Confusing these roles can change program state instead of
testing it.

```js
18 === 18;    // true
18 === "18";  // false
18 == "18";   // true because loose equality converts a value
```

Loose equality is governed by defined coercion rules, not randomness, but those
rules add reasoning that most application comparisons do not need. This course
uses strict equality unless a specific algorithm deliberately requires another
sameness relation.

Read a comparison as a rule you can test. `remaining >= minimum` admits the
exact threshold. `remaining > minimum` excludes it. Give each rule the same
three inputs just below, at, and above the threshold. For arrays or objects,
state whether equality means the same object or matching content before you
choose the comparison.

## 3.1 Conversion must be visible

Data from form controls and URL parameters commonly arrives as strings.

```js
const enteredCapacity = "80";
const capacity = Number(enteredCapacity);

if (!Number.isFinite(capacity)) {
  throw new TypeError("Capacity must be a finite number.");
}
```

`Number()` makes the conversion explicit. `Number.isFinite()` rejects `NaN` and
infinities. Remember that `NaN === NaN` is false; use `Number.isNaN()` when that
specific test is required.

Conversion can succeed syntactically while producing an unusable number.
`Number("")` produces `0`, while `Number("eighty")` produces `NaN`, whose name
means “Not a Number.” Validate the original input when an empty value must be
rejected, then validate the converted result. `parseInt()` and `parseFloat()`
accept numeric prefixes such as the `12` in `"12 seats"`; use them only when that
prefix behavior is part of the input contract, not as a general repair for bad
data.

Separate a text check, a conversion, and a domain decision. Suppose a seat
request must be written with digits and must ask for one to eight seats.
`Number("1e0")` can compute `1` because JavaScript accepts exponent
notation. That does not make `"1e0"` a valid way to fill in this particular
field. Conversely, `"4"` can be a valid request even when the event has only
three seats left. How the number was written and whether the group fits are
different questions. The seat-request workshop, pictured in Figure 4.18, puts
the raw text, conversion result, and final decision alongside each other.

Conversion answers what value a language operation produced. Parsing policy
answers which input spellings the application accepts. A range check answers
whether the resulting value fits the feature. Make all three decisions
explicit. If an optional field can be blank, handle that case before
converting, so a blank value does not silently become zero.

## 3.2 Truthiness and short-circuiting

Conditions convert their expression to a boolean. `false`, `0`, `-0`, `0n`, an
empty string, `null`, `undefined`, and `NaN` are falsy. Objects and arrays are
truthy, including an empty array.

`&&` stops at the first falsy operand; `||` stops at the first truthy operand;
`??` uses the right operand only when the left is `null` or `undefined`.

```js
const label = suppliedLabel ?? "Untitled event";
```

Use `??` when `0`, `false`, or an empty string may be valid data. Using `||` in
that situation can replace a meaningful value accidentally.

Short-circuiting controls whether code on the right runs at all. If
`isReady && buildSummary()` stops at the left operand, the builder never
runs. Use `??` to preserve a valid zero or empty string when absence means
only `null` or `undefined`. If the right side has a side effect, write
an explicit conditional while teaching or debugging the rule.

## 3.3 Precedence, grouping, assignment, and the conditional operator

Operator precedence determines which operations bind first; associativity
resolves repeated operators at the same precedence. These are language rules,
not an invitation to write puzzles. Use parentheses whenever grouping is central
to the reader's reasoning.

```js
const percent = (registered / capacity) * 100;
const label = remaining === 0 ? "full" : "spaces available";
```

The conditional `condition ? whenTrue : whenFalse` operator is an expression and
therefore produces a value. Use it for one compact two-way choice. Prefer an
`if...else` statement when branches contain several statements, require distinct
side effects, or become difficult to scan.

Compound assignment such as `registered += 1` reads, calculates, and writes the
same binding. Prefix and postfix increment both add one, but they produce
different expression values; use a standalone `index += 1` when the produced
value is irrelevant. Bitwise operators convert numbers to fixed-width integer
representations and are valuable for masks and low-level protocols, but they are
not substitutes for ordinary boolean operators in Campus Hub application logic.

When a condition combines `&&` and `||`, group the parts to express
the business rule. For example, separate the validity of the request from the
availability decision. Parentheses document the intended grouping, and a
descriptive intermediate binding gives you a value to inspect in the debugger.

---

# 4. Control flow chooses and repeats work

An `if` statement selects a branch. Only one branch in the following chain runs.

```js
if (remaining === 0) {
  status = "full";
} else if (remaining <= 10) {
  status = "almost full";
} else {
  status = "open";
}
```

Figure 4.7 is a decision flow, not three independent tests. Once one condition
succeeds, execution skips the remaining branches and continues after the chain.

The expression inside `if (...)` is the condition. The braces delimit a block.
Indentation does not control execution, but it exposes the block structure to
human readers and should match the braces. Trace a branch by writing the current
input, the boolean result of each condition actually reached, the selected
branch, and the value after the chain. This prevents guessing from the final line
alone.

<!-- figure:javascript-control-flow -->

Check the ordering of guards before tracing a successful request. If an
earlier condition matches too broadly, a later branch can become unreachable.
Write one input for each intended path, including the boundary where a request
exactly uses the remaining seats.

## 4.1 `switch` and the conditional operator serve narrower choices

A `switch` compares one expression against `case` values using strict comparison.
It is useful when several branches classify the same value. Execution continues
into following cases unless `break`, `return`, or `throw` ends the case, so
accidental fall-through is a common defect.

```js
switch (event.category) {
  case "technology":
    track = "engineering";
    break;
  case "arts":
    track = "culture";
    break;
  default:
    track = "community";
}
```

Deliberate fall-through should be rare and documented. An object or `Map` lookup
may communicate a stable value-to-value mapping more directly. Use the ternary
operator from Section 3.3 for one small two-way value choice, not for a deeply
nested decision tree.

Give `switch` one input that matches a known case and one that reaches
`default`. If two cases intentionally share code, test both. If each case
has a block-scoped declaration with the same name, wrap the separate case
bodies in braces to give each declaration its own scope.

## 4.2 A loop needs state, a condition, progress, and an exit

A loop repeats a statement or block, but repetition alone is not a sufficient
design. Before writing one, name four things:

1. the state that determines what remains to be done;
2. the condition that permits another iteration;
3. the progress step that changes the relevant state; and
4. the reason execution must eventually leave the loop.

If the condition never becomes false and no reachable `break` executes, the
program has an **infinite loop**. In a browser, an infinite synchronous loop can
prevent painting and interaction because the current JavaScript task never
returns control to the host. During development, stop the responsible process or
browser tab, then repair the progress argument rather than merely increasing a
limit.

Table 4.8 selects among the loop forms by the information the algorithm needs.
Figure 4.7's lower path shows the same decision: value, index, pre-test condition,
post-test condition, or object property key.

A loop should be chosen after the work has been stated in plain language. If the
task is “perform one action for each value,” iterate values. If the task is “look
at position 0, then 1, then 2,” an indexed loop makes position explicit. If the
task is “repeat while a changing condition remains true,” use a pre-test loop.
If one attempt must happen before asking whether to repeat, use the post-test
form. These choices are about the algorithm's question, not personal taste.

The following example computes the total capacity. Read the trace before running
the code; each row is one completed iteration.

```js
const capacities = [80, 120, 40];
let index = 0;
let total = 0;

while (index < capacities.length) {
  total += capacities[index];
  index += 1;
}
console.log(total);
```

| Check | `index` | `total` before body | Added value | `index` after update |
|---|---:|---:|---:|---:|
| 1 | 0 | 0 | 80 | 1 |
| 2 | 1 | 80 | 120 | 2 |
| 3 | 2 | 200 | 40 | 3 |
| Stop | 3 | 240 | body skipped because `3 < 3` is false | 3 |

Expected console output: `240`. If the update is removed, `index` stays at zero
and the condition never changes. If the condition is changed to `index <=
capacities.length`, the body eventually reads `capacities[3]`, which is
`undefined`; adding it makes `total` become `NaN`. A trace table helps locate
both errors before a long program is involved.

**Table 4.8 - JavaScript loop forms and the questions they answer**

| Form | Best question | Condition timing | Value produced directly? | Important caution |
|---|---|---|---|---|
| `for...of` | “What should happen for every value in this iterable?” | Iterator decides whether another value exists | No | Does not supply the numeric index automatically |
| `for` | “What should happen at each controlled index or counter value?” | Before every iteration | No | Keep initialization, condition, and update consistent |
| `while` | “Should work continue while this changing condition is true?” | Before every iteration | No | Body may execute zero times |
| `do...while` | “Must the body run once before continuation is tested?” | After every iteration | No | Body always executes at least once |
| `for...in` | “What enumerable property keys does this object expose?” | Property enumeration | No | Do not use it as an array-value loop |
| Array method | “Am I transforming, selecting, finding, testing, or accumulating values?” | Method controls visitation | Often | Callback result and source mutation contract must be understood |

State an invariant at the top of the loop. In a counted scan, every element
before `i` has already been processed, and `i` is the next candidate.
After the last update, `i` equals the length. Trace an empty input as well
as three elements. Figure 4.19 follows the test and shows why reaching an
index value never used for a read is a normal exit.

## 4.3 `for...of` visits values from an iterable

Use `for...of` when you need each value from an array, string, `Map`, `Set`, or
another iterable and the position is not the main concern.

```js
for (const event of events) {
  console.log(event.title);
}
```

On each iteration, `event` is a new block-scoped binding connected to the next
array value. With three events, the body runs three times. The loop does not
create a result array; it performs the statements in its body. If the goal is to
construct one new value per element, `map()` in Section 6.4 usually states that
result more directly.

When both value and position are needed, use `entries()` and destructuring:

```js
for (const [index, event] of events.entries()) {
  console.log(`${index}: ${event.title}`);
}
```

Expected output:

```text
0: Robotics night
1: Campus orchestra
2: Sustainable gardens
```

Each `entries()` item is a two-element array containing the index followed by
the value. The iteration protocol asks the array iterator for the next pair;
`for...of` does not inspect arbitrary properties. This is why it is safe for
ordinary value traversal and why `for...in` has a different purpose.

Use `entries()` when position is part of the evidence, such as reporting
which record failed validation. For a search that ends on the first eligible
event, use `break` or `find()`. In both cases decide what the caller
receives when no event qualifies.

## 4.4 A counted `for` loop exposes index control

A counted loop places initialization, continuation condition, and update in one
header.

```js
for (let index = 0; index < events.length; index += 1) {
  console.log(index, events[index].title);
}
```

`let index = 0` runs once. Before each iteration, `index < events.length` is
tested. After each completed body, `index += 1` runs. Replacing `<` with `<=`
would permit `index === events.length`, one position beyond the final valid
index. This is the classic **off-by-one error**.

The three header positions have distinct jobs. Initialization runs once before
the first test. The condition is checked before each pass. The update runs after
a normally completed body and also after a `continue`; `break` exits before the
update, and `return` exits the containing function. Knowing this order makes
control flow predictable.

```js
for (let index = 0; index < events.length; index += 1) {
  if (events[index].registered === events[index].capacity) continue;
  console.log(events[index].title);
}
```

Expected output:

```text
Robotics night
Sustainable gardens
```

The full event is skipped, then the `for` update still advances `index`. A
common beginner mistake is to write the update only in the non-skipped path,
which can leave the loop examining the same full event forever. Keep the progress
step in the header when possible so every path reaches it.

The three header fields are optional, so `for (;;) { ... }` is syntactically an
infinite loop. Omission should be deliberate and accompanied by an evident exit;
ordinary course code writes the controlling state explicitly.

A backwards scan can be reasonable when positions must remain valid while
removing selected items. If the goal is to produce a new collection, a
forward `filter()` avoids the shifting-index problem entirely. Pick the
form by the required result and make the empty-input behavior explicit.

## 4.5 `while` and `do...while` place the first test differently

Use `while` when the body may not need to run at all:

```js
let seconds = 3;
while (seconds > 0) {
  console.log(seconds);
  seconds -= 1;
}
// 3
// 2
// 1
```

Use `do...while` when one attempt must occur before deciding whether another is
needed. A command-line prompt is a familiar model, although browser form events
usually replace such synchronous prompting in web applications.

```js
let attempt = 0;
do {
  attempt += 1;
  console.log(`attempt ${attempt}`);
} while (attempt < 1);
// attempt 1
```

The post-test form is not automatically better for validation. Choose it only
when “run once before testing” is a true requirement.

Check the first test with a deliberately empty input. A `while` loop
can perform zero reads. A `do...while` loop performs its first body before
testing. Validate any prerequisites for that first body before entering it,
and ensure every continuing path changes something that can end the loop.

## 4.6 `break`, `continue`, nesting, and labels change the ordinary path

`break` exits the nearest loop. `continue` abandons the remainder of the current
iteration and proceeds to the next one. They are useful when they make an exit
or skip condition clearer, but many scattered jumps can obscure the progress
argument.

```js
for (const event of events) {
  if (event.registered >= event.capacity) continue;
  console.log(`${event.title} accepts registrations`);
}
```

Nested loops run the inner loop for each outer iteration. A label can make
`break` or `continue` target an enclosing loop, but labeled control flow is rare
in application code; extracting a function or returning an answer is often
clearer. State the total work before nesting: two loops of lengths `m` and `n`
may execute the inner body `m × n` times.

Trace a skip as carefully as a successful iteration. If a skip bypasses a
counter update in a `while` loop, the next test can see the same value
forever. If an early exit occurs in a nested search, write down which loop
or function has actually ended before predicting what the caller receives.

## 4.7 `for...in` visits property keys, not array values

`for...in` enumerates string property keys. It is appropriate only when that is
the intended object operation, normally combined with an own-property check.

```js
const event = { title: "Robotics night", capacity: 80 };
for (const key in event) {
  if (Object.hasOwn(event, key)) console.log(key, event[key]);
}
```

Do not use `for...in` as an array-value loop. It yields keys such as `"0"`, can
include additional enumerable properties, and does not express the intended
value iteration. Use `for...of` for values, `entries()` when both index and value
matter, or a named array method when the operation has a result shape.

Use the collection's intended abstraction. An array is usually a sequence
of elements. A record is a collection of named properties. If you are
diagnosing an inherited property, compare `key in record` with
`Object.hasOwn(record, key)` before deciding whether it belongs in an
exported record.

---

# 5. Functions give a calculation a name and boundary

A function receives inputs through parameters and can return an output.

```js
function seatsRemaining(event) {
  return Math.max(0, event.capacity - event.registered);
}

const remaining = seatsRemaining(events[0]);
```

Defining a function does not run its body. The body runs when a call expression
uses parentheses. For the call above, JavaScript evaluates `events[0]`, creates
the local parameter binding `event`, executes the body, evaluates the return
expression, ends the call, and places the returned number into the surrounding
declaration.

`event` is a parameter in the declaration. `events[0]` is the argument supplied
by this call. `return` ends the call and sends one value to the calling
expression. If execution reaches the end without `return`, the result is
`undefined`.

Figure 4.8 shows one call frame and the broader function contract. Arguments flow
in, parameters name them locally, the body performs work, and either a return
value or a thrown exception crosses the boundary back to the caller.

<!-- figure:function-call-boundary -->

Read a function call from both sides of its boundary. The caller supplies
values and decides what to do with the result. The function owns the steps
needed to compute that result. Record the input assumptions as well as the
output. Tests can then show what happens at the edge of the contract.

## 5.1 Parameters describe inputs; arguments supply values

A function may declare zero or more parameters. JavaScript does not reject a
call merely because its argument count differs. Missing arguments become
`undefined`; extra arguments are evaluated but are not connected to named
parameters unless the function reads a rest parameter or the legacy
array-like `arguments` object.

```js
function labelEvent(title, prefix = "Event") {
  return `${prefix}: ${title}`;
}

labelEvent("Robotics night");              // "Event: Robotics night"
labelEvent("Robotics night", "Featured"); // "Featured: Robotics night"
labelEvent();                              // "Event: undefined"
```

A default parameter is used when the argument is omitted or explicitly
`undefined`, not when it is `null`, `false`, `0`, or an empty string. Required
domain inputs still need validation; a default is not a substitute for an input
contract.

A rest parameter collects remaining arguments into a real array. It must be the
last parameter and only one rest parameter may appear.

```js
function sum(...values) {
  return values.reduce((total, value) => total + value, 0);
}

sum(4, 8, 15, 16); // 43
```

Destructured parameters name required object fields at the boundary, but an
entirely missing argument still causes destructuring to fail unless a default
object is supplied. Use this form when it makes the accepted shape clearer, not
to conceal that validation is absent.

```js
function eventLabel({ title, category = "general" }) {
  return `${title} [${category}]`;
}
```

For a beginner, it helps to trace the call in two columns. In
`eventLabel({ title: "Robotics night" })`, the argument is an object; the
parameter pattern selects its `title` property and creates a local name called
`title`; because `category` is absent, its default becomes `"general"`. The
returned string is `"Robotics night [general]"`. Destructuring changes how
parameters are named; it does not validate the object's full shape or make an
absent required argument safe.

Choose a parameter form that matches the caller's knowledge. Two positional
parameters work if the order is obvious. A named options object makes a call
such as `{ minimum: 2, includeFull: false }` easier to check. Test an omitted
option, explicit `undefined`, and explicit `null` if callers can send all
three. Give each a meaning in the contract.

## 5.2 A call returns one JavaScript value

JavaScript functions do not declare a fixed runtime return type in their syntax.
One call may technically return a number and another a string, but a dependable
function contract keeps the result shape consistent so callers do not need to
guess. TypeScript adds static return-type checking later in Chapter 7; runtime
JavaScript remains responsible for actual input validation.

The returned value can be any JavaScript value:

- a primitive such as a number, string, boolean, `null`, or `undefined`;
- an object, array, function, `Map`, or `Set`;
- a promise representing later completion, developed in Chapter 6; or
- one object or array that groups several logical results.

```js
function eventMetrics(event) {
  const remaining = Math.max(0, event.capacity - event.registered);
  const percentFull = Math.round((event.registered / event.capacity) * 100);
  return { remaining, percentFull };
}

const { remaining, percentFull } = eventMetrics(events[0]);
```

A call returns exactly one value here: one object containing two named
properties. Destructuring at the call site extracts the two logical results.
Returning an array is appropriate when positions have stable meaning; an object
is usually clearer when the results have names.

Read `return` as a boundary crossing. Before it, values are local to the active
call. At `return`, the current call ends and its expression becomes the value of
the call at the place where it was written. If there is no expression, the
result is `undefined`; `console.log()` displays a value but does not return the
displayed value.

```js
function printStatus(status) {
  console.log(status);
}

const result = printStatus("open");
console.log(result);
```

Output:

```text
open
undefined
```

The first line is the side effect of logging. The second line shows the
function's return value. This difference is essential when composing functions:
printing a result is not the same as returning data for another calculation.

An early return ends the current call immediately. Guard clauses use this to
reject or finish a special case before the main path becomes deeply nested.

```js
function eventStatus(event) {
  const remaining = seatsRemaining(event);
  if (remaining === 0) return "full";
  if (remaining <= 10) return "almost full";
  return "open";
}
```

`return;` with no expression returns `undefined`. Falling off the end does the
same. A thrown exception is not a second kind of return value: it abruptly exits
the normal call path and searches outward for a matching `catch`.

Assign the call result to a name before printing it. If the helper prints
`2` internally but the assigned result is `undefined`, the caller has
received no result it can calculate with. Move presentation to the caller
and return the computed value. A test can then assert the value directly.

### Give callers a way to tell results apart

Consider three possible replies to “Can this group fit?” The input may be
invalid, the group may fit, or the request may be valid but exceed the
remaining seats. Returning `false` for both failures loses the distinction.
Returning a sentence forces another part of the program to read prose to
recover the decision. Return one object whose `kind` property names the
outcome. The other properties carry what the caller needs for *that* outcome.
The seat-request workshop returns `reason`, `remaining`, or `shortBy` this way.
Read `kind` first. A `remaining` property belongs to the `fits` result,
and its value can legitimately be zero.

Use an ordinary result for a predictable outcome that a caller can present
to the user. An invalid seat request belongs to that category. A negative
number of available seats violates the workshop model's calling contract.
The workshop throws a `RangeError` for that mistake rather than blaming the
person who typed a request. Other applications may choose another error
contract, but every caller needs to know which failures are returned and
which interrupt the call.

Distinguish an expected negative result from a violated programming contract.
A valid request that does not fit can return a documented outcome. Unexpected
internal inconsistency may justify throwing an error. The caller now has a
clear way to choose between ordinary feedback and exceptional handling.

## 5.3 Function calls take several important forms

Parentheses after a callable expression form a call, but the expression before
the parentheses affects `this`, construction, and dependency flow. Table 4.9
distinguishes the forms students will meet across this book.

**Table 4.9 - Common function call forms and their meaning**

| Call form | Example | What it means |
|---|---|---|
| Direct call | `seatsRemaining(event)` | Call a function value; module code normally has `this === undefined` |
| Method call | `registry.add(event)` | Call a property with `registry` as the receiver used for `this` |
| Constructor call | `new EventModel(data)` | Create an object, connect its prototype, and call a constructable function with that object as `this` |
| Callback invocation | `events.map(summarizeEvent)` | Another operation decides when and with which arguments to call the function |
| Indirect call | `report.call(registry, event)` | Call with an explicit `this`; `apply()` accepts the arguments in an array-like value |
| Bound call | `const reportHere = report.bind(registry)` | Create a new function with fixed `this` and optional leading arguments |
| Recursive call | `walk(node.children)` from inside `walk` | A function calls itself on a smaller problem; every unfinished call occupies a stack frame |
| Immediately invoked expression | `(function () { ... })()` | Create and call a function expression immediately; modules now replace many historical uses |

Do not use `new` with arrow functions; they are not constructors. Do not detach a
method that depends on `this` unless you preserve or replace the receiver. Section
11 develops these call-site rules after the call-stack and closure model is in
place.

Read a callback registration separately from the eventual call. The code
that invokes the callback supplies its arguments. For example, `map()`
supplies a value, an index, and the source array. When adapting a helper that
expects a second configuration argument, use an arrow function to pass only
the intended arguments.

## 5.4 Declarations, expressions, and arrow functions

JavaScript provides several function forms.

```js
function double(value) { return value * 2; }
const doubleAgain = function (value) { return value * 2; };
const doubleBriefly = (value) => value * 2;
```

They are not interchangeable in every advanced situation: `this`, construction,
and hoisting differ. For this chapter, use function declarations for named domain
operations and short arrow functions for callbacks such as array transformations.

A function should have a clear contract: accepted inputs, returned result,
possible error, and observable side effects. A **pure function** returns the same
result for the same inputs and does not change external state. Purity is not a
requirement for every operation, but calculation functions such as
`seatsRemaining()` are easier to reason about and test when they remain pure.

An arrow body that starts with a brace is read as a block. Wrap an object
literal in parentheses when you intend an expression result. Use a named
function when the name helps explain a larger calculation or appears in a
stack trace, and use a short arrow for a local transformation with a clear
input and output.

## 5.5 Scope answers where a name is available

JavaScript uses lexical scope: availability follows the nesting of source blocks
and functions. A binding declared with `let` or `const` inside `{ ... }` is not
available outside that block. A function can read bindings in surrounding scopes,
but callers cannot read its local bindings.

```js
const course = "Web Programming";

function describeEvent(event) {
  const remaining = seatsRemaining(event);
  return `${course}: ${event.title} has ${remaining} seats`;
}
```

Keep data local and pass needed inputs explicitly. Excessive global state makes
functions depend on invisible context and makes tests interfere with one another.

Distinguish shadowing from reassignment. An inner `const event` defines a
new binding for its block. An assignment to `event` with no closer
declaration reaches the existing outer binding if it is writable. Sketch the
nested blocks and identify the declaration for each name before predicting
the values.

## 5.6 Side effects, pure calculations, and command-query separation

A function has a **side effect** when it changes observable state beyond its
returned value: logging, changing an object, writing a file, updating the DOM, or
sending a request. Side effects are necessary, but mixing them into every
calculation makes tests and reuse harder.

Prefer a calculation that returns data and a thin boundary function that performs
the effect. `summarizeEvents()` can return summary objects; a browser adapter can
render them. This is sometimes described as separating a **query**, which answers
a question, from a **command**, which changes state. JavaScript does not enforce
that design, but the distinction makes inputs, outputs, and failures easier to
explain.

A helper that sorts a caller's array in place has changed something even
though it accepts a parameter and returns a value. If the operation is a
query, consider returning a sorted copy. If mutation is required by the
design, put it in the function name, contract, and tests so callers know which
state will change.

---

# 6. Arrays model ordered collections

An array stores an ordered sequence of values in one object. Use an array when
position and iteration order are part of the data model: the first event in a
schedule, the next search result, or every category selected by a user. An
array is not merely “several variables.” It supplies one collection identity,
a `length` property, numeric index access, iteration, and methods that can search,
select, transform, copy, or mutate the sequence.

Indexes begin at zero. Figure 4.9 places each index directly above the value it
selects. With three elements, `length` is `3`, but the last valid index is `2`.
The general expression for the last index of a non-empty array is therefore
`array.length - 1`.

```js
const categories = ["technology", "arts", "community"];
categories[0];     // "technology"
categories[1];     // "arts"
categories[categories.length - 1]; // "community"
categories.length; // 3
```

<!-- figure:javascript-array-indexes -->

The brackets in `categories[1]` are an index access expression. JavaScript first
evaluates the expression between the brackets, obtains the property key `1`, and
then reads that property from the array. Reading `categories[3]` produces
`undefined`; it does not wrap to the beginning and it does not throw by itself.
That quiet result is why an off-by-one loop can continue until later code tries
to use a property of `undefined`.

`length` is one greater than the highest ordinary sequential index in a dense
array. The first item is index `0`, the second is `1`, and the last is
`array.length - 1`. Arrays can technically mix value types, but application data
is easier to validate when one array has one clear element shape, such as “event
objects.” Use `Array.isArray(value)` at an untrusted boundary because
`typeof value` reports `"object"` for both arrays and ordinary objects.

Use the index to answer where a value is in this particular view. Use a
stable identifier to answer which event it is. After filtering or sorting,
the event at position 0 can change. This distinction prepares you for keeping
the correct saved action and focus when Chapter 5 renders a new list.

## 6.1 Dense arrays, missing elements, and intentional absence

A **dense array** has a value at every index from `0` through `length - 1`. A
**sparse array** contains a missing index, sometimes called a hole. A hole is not
the same observation as an index that explicitly stores `undefined`: both read
as `undefined`, but iteration methods may skip holes and `index in array`
distinguishes them.

```js
const sparse = ["technology", , "community"];
1 in sparse;       // false: index 1 is absent

const explicit = ["technology", undefined, "community"];
1 in explicit;     // true: index 1 exists and stores undefined
```

Ordinary application code should create dense arrays. Do not use `delete
categories[1]`; it leaves a hole without closing the sequence. Use a deliberate
copying or mutating operation according to the required contract.

The difference can be observed directly:

```js
const hole = ["A", , "C"];
const storedUndefined = ["A", undefined, "C"];
console.log(1 in hole, 1 in storedUndefined);
console.log(hole.map((value) => value ?? "?"));
console.log(storedUndefined.map((value) => value ?? "?"));
```

Output:

```text
false true
["A", <empty>, "C"]
["A", "?", "C"]
```

Several array iteration methods skip a hole because no element exists at that
index. An explicit `undefined` is an element and reaches the callback. Sparse
arrays are therefore a poor representation for “not yet known”; use an explicit
sentinel such as `null` or a separate status field when the application needs to
represent missing information.

Check membership and value separately when diagnosing a sparse array.
`delete events[1]` leaves the length and creates a hole in an ordinary
array. `events.splice(1, 1)` removes the position and shifts later items.
If missing values carry a meaning, document it and choose methods whose
iteration behavior matches the representation.

## 6.2 Mutation and copying are different contracts

Some array methods change the existing array object. Others return a new array.
That distinction matters whenever another function or binding can observe the
original identity. Table 4.10 groups common methods by their effect rather than
asking students to memorize an alphabetical list.

**Table 4.10 - Common array operations, results, and mutation behavior**

| Operation | Main purpose | Return value | Changes the source array? |
|---|---|---|---|
| `push(value)` / `pop()` | Add/remove at the end | New length / removed value | Yes |
| `unshift(value)` / `shift()` | Add/remove at the beginning | New length / removed value | Yes; existing indexes move |
| `splice(start, count, ...items)` | Remove, replace, or insert within the array | Array of removed values | Yes |
| `sort(compare)` / `reverse()` | Reorder existing elements | The same array object | Yes |
| `slice(start, end)` | Copy a selected range; `end` is excluded | New array | No |
| `concat(...)` / `[...array]` | Make a shallow combined copy | New array | No |
| `toSpliced(...)` / `toSorted(compare)` / `toReversed()` | Copy with an edit or ordering change | New array | No |
| `with(index, value)` | Copy with one indexed replacement | New array | No |
| `at(index)` | Read by position; a negative index counts from the end | Element or `undefined` | No |
| `includes(value)` / `indexOf(value)` | Test membership / locate a value | Boolean / index or `-1` | No |
| `map(callback)` | Produce one result for every visited element | New array | No |
| `filter(callback)` | Keep elements whose callback is truthy | New array | No |
| `find(callback)` / `findIndex(callback)` | Locate the first matching value/index | Value or `undefined` / index or `-1` | No |
| `some(callback)` / `every(callback)` | Ask whether any/all elements pass | Boolean | No |
| `forEach(callback)` | Perform an effect for each visited element | `undefined` | No automatic source mutation |
| `flat(depth)` / `flatMap(callback)` | Flatten nested arrays / map once and flatten one level | New array | No |
| `reduce(callback, initial)` | Accumulate one result | Final accumulator | No automatic source mutation |

“Returns a new array” does not mean “deeply clones everything.” In
`const copy = [...events]`, the two arrays have different identities but their
corresponding event entries still refer to the same nested objects. Changing
`copy[0].registered` is therefore visible through `events[0]`. To replace one
event without modifying it, copy both levels that need independent identity:

```js
const revised = events.with(0, {
  ...events[0],
  registered: events[0].registered + 1,
});
```

Test the promised identity behavior as well as the result. After requesting a
sorted copy, compare the original ordering and verify that the returned array
is a different object. Then decide whether corresponding element objects may
be shared. A copying method preserves the source array's structure while
retaining references to its element objects.

## 6.3 Destructuring and spread make positions visible

Array destructuring connects positions to names. The rest element collects all
remaining values into a new array.

```js
const [firstCategory, secondCategory, ...otherCategories] = categories;
// firstCategory: "technology"
// secondCategory: "arts"
// otherCategories: ["community"]
```

Spread performs the opposite-looking operation in a new array literal: it
iterates a value and inserts its elements. `const all = [...core, ...optional]`
creates a new outer array. Both features are positional; object destructuring
in Section 7 is keyed by property name instead.

Use destructuring when position carries a known meaning, as in a
`[index, event]` pair returned by `entries()`. For named event facts,
object destructuring records the names directly. A rest pattern groups the
remaining items, whereas spread expands items into the receiving expression.

## 6.4 Transformations express intent

`filter()` selects elements, `map()` transforms each element, `find()` returns
the first matching element, and `some()` or `every()` answer boolean questions.

```js
const featuredTitles = events
  .filter((event) => event.featured)
  .map((event) => event.title);
```

The first callback returns a boolean; the second returns the new value for each
selected event. Both methods return new arrays. They do not deeply copy the
objects inside those arrays.

Figure 4.10 traces the pipeline. `filter()` may change the number of elements
but preserves the selected values. `map()` preserves the number of visited
elements but replaces each one with the callback result. The final array is a
collection of strings, not event objects.

<!-- figure:javascript-array-pipeline -->

The callback can receive `(element, index, array)`, but accept only the
parameters the calculation actually needs. The following two operations answer
different questions:

```js
const firstFullEvent = events.find((event) => event.registered >= event.capacity);
const fullEvents = events.filter((event) => event.registered >= event.capacity);
```

`find()` stops after the first match and returns one element or `undefined`.
`filter()` examines the collection and returns an array containing every match,
possibly an empty array. An empty array is truthy, so test its length when the
question is whether any results were selected.

Use `reduce()` when the operation is genuinely an accumulation and the accumulator
remains easy to name. A loop is preferable when it communicates the state change
more clearly to the intended reader.

```js
const totalCapacity = events.reduce(
  (total, event) => total + event.capacity,
  0,
);
```

The initial value `0` fixes the accumulator's intended type and defines the
result for an empty array. Omitting it makes the first element the accumulator
and causes an empty array to throw. A named loop is often clearer when the
accumulator contains several changing fields or when the body needs branching,
early exit, or detailed debugging evidence.

Write the shape of each stage before chaining methods. The filter returns
event records, and the following map may return title strings. Once the
records become strings, the next step has only the information in those
strings. Prefer a named intermediate or a loop when the decision needs several
outputs, early termination, or careful diagnostics.

## 6.5 A practical array-manipulation walkthrough

The following sequence begins with one array and deliberately contrasts changes
to that array with operations that produce another array. Predict every line
before running it.

```js
const categories = ["technology", "arts", "community"];

categories.push("sports");
console.log(categories);
// ["technology", "arts", "community", "sports"]

const removed = categories.pop();
console.log(removed);    // "sports"
console.log(categories); // ["technology", "arts", "community"]

categories.splice(1, 1, "culture");
console.log(categories);
// ["technology", "culture", "community"]
```

`push()`, `pop()`, and `splice()` operate on the same array identity. `splice()`
starts at index `1`, removes one element, and inserts `"culture"` at that
position. Do not confuse it with `slice()`, which copies a range and does not
change its source.

When the source order or content must remain observable to another part of the
program, use a copying operation:

```js
const source = ["technology", "arts", "community"];
const replaced = source.with(1, "culture");
const alphabetic = source.toSorted((a, b) => a.localeCompare(b));

console.log(source);     // ["technology", "arts", "community"]
console.log(replaced);   // ["technology", "culture", "community"]
console.log(alphabetic); // ["arts", "community", "technology"]
```

Searching methods also have different result contracts. `includes()` returns a
boolean; `indexOf()` returns an index or `-1`; `find()` returns an element or
`undefined`; and `findIndex()` returns an index or `-1`. Test the documented
sentinel instead of relying on truthiness—index `0` is a valid match but is
falsy.

```js
categories.includes("culture");                 // true
categories.indexOf("culture");                  // 1
events.find((event) => event.registered === event.capacity)?.title;
// "Campus orchestra"
```

Figure 4.11 is an authentic browser capture of the tested evidence page in
`labs/week-04/language-evidence.html`. The three panels are produced from the
same functions verified by Node.js tests. Use it to compare loop traces,
function-result shapes, and array state before and after manipulation. The small
renderer uses the DOM only to display already-computed results; DOM programming
itself begins in Chapter 5.

<!-- media:week-04-language-evidence -->

Predict how a numerical order handles a tie before sorting. A comparator
returns a negative value when the first item should come first, a positive
one when it should come later, and zero for equivalence. A stable sort
preserves input order among equivalent records. If the order must be
independent of input order, add and test a secondary comparison.

## 6.6 Rank events with a comparator you can explain

Four events arrive in the order B, C, A, D. They have 2, 10, 2,
and 0 available seats. The Campus Hub search page wants events
with more seats near the top. C belongs ahead of A and B.
The page still needs a rule for the tie between A and B.
Figure 4.38 in the ranking workshop compares two rules for
that pair.

Start with the difference between comparing text and comparing
numbers. The default array sort converts defined elements to
strings and compares their 16-bit Unicode Transformation Format
(UTF-16) code units. With the seats
alone, `[2, 10, 2, 0].toSorted()` gives `[0, 10, 2, 2]`.
The string `"10"` starts with `"1"`, which comes before `"2"`.
For a numeric array, `(a, b) => a - b` places smaller numbers
first. For an array of event records, choose the property to read,
then use the order the page needs.

```js
function compareBySeats(a, b) {
  return b.remaining - a.remaining;
}
```

Reuse this seat comparison when the application has a second key.
Save the first result and return it immediately whenever the counts
differ. The identifier matters only if the seat comparison returns zero.

```js
function compareBySeatsThenId(a, b) {
  const seatOrder = compareBySeats(a, b);
  if (seatOrder !== 0) return seatOrder;

  if (a.id < b.id) return -1;
  if (a.id > b.id) return 1;
  return 0;
}
```

Treat `a` and `b` as the two records the sort has asked you to
compare. The function returns a signed number. A negative value
orders `a` before `b`. A positive value orders it after `b`.
Zero says the chosen keys tie. For C and B, subtract 10 from 2
to get -8. C belongs before B. For B and A, both counts equal
2, so the first comparison returns zero. The second function
then compares the event identifiers (IDs). Because B comes
after A in the fixture's alphabet, it returns 1. A goes first.

### Choose how a tie should behave

Use `events.toSorted(compareBySeats)` when tied events should
retain their input order. This is **stable sorting**. It produces
C, B, A, D for the original input. After reversing the input to
D, A, C, B, it gives C, A, B, D. The relative order of the two
equivalent records follows the input in each run.

If independent clients need the same ranking for the same
validated records, use the unique identifier as a final key
with `events.toSorted(compareBySeatsThenId)`. Both inputs now
produce C, A, B, D. This comparison uses fixed identifiers in
the fixture. For display names with accents or language-specific
letter order, use a locale-aware comparison as in the schedule
workshop. If that comparison can tie, a final unique identifier
can still make the order deterministic.

`toSorted()` returns a new array and keeps the original array's
order. `sort()` reorders that array itself, so any caller holding
the same array observes the change. The copied array still
contains the original record references. For this lab the
comparison reads the records and leaves their fields intact.

### Check the callback with pairs and triples

The sorting engine can compare elements in an order it chooses.
The callback needs to give a consistent answer every time
it sees the same pair. Comparing a record to itself should give
zero. Swapping the arguments should reverse the sign, or keep
both results at zero for a tie. If A may come before B and B
may come before C, A should be allowed to come before C.
These checks are called reflexivity, antisymmetry of the signs,
and transitivity, respectively.

For example, `(a, b) => a.remaining > b.remaining` produces
a Boolean. In a sort comparator, `true` becomes 1 and `false`
becomes 0. For unequal seat counts one direction then says
“after” while the other says “tied.” The comparator should
distinguish both directions. Avoid swapping seats inside the
callback or counting on its number of calls. A field such as
`undefined` can also turn subtraction into `NaN`, which the sort
treats as zero. Check the record contract before sorting.
The workshop tests inspect pairs and triples from the fixture
and compare the final sequences for both input orders.

---

# 7. Objects model named facts

An object literal groups properties that describe one entity.

```js
const event = {
  title: "Robotics night",
  capacity: 80,
  registered: 62,
};

event.title;
event["capacity"];
```

Use dot notation for a fixed property name and bracket notation when the name is
stored in a variable. The bracket expression is evaluated before lookup:

```js
const field = "capacity";
console.log(event.field);   // undefined: looks for a property literally named "field"
console.log(event[field]);  // 80: looks up the value of the field variable
```

The output is `undefined` on the first line and `80` on the second. This is a
common source of silent mistakes in dynamically generated forms and tables.
Prefer an explicit data shape and validate user-controlled keys before using
them to select or update properties.

Dot notation is concise when the property name is known in source code. Bracket
notation accepts an expression and is necessary for dynamic keys or names that
are not identifier syntax.

Reading a missing property normally produces `undefined`. Assigning a property
that does not yet exist creates it. These rules are convenient, but a misspelled
property such as `event.capcity` can therefore look like absent data rather than
an immediate syntax error. Validate required object shapes at boundaries and use
consistent names.

Destructuring extracts named properties, while object spread creates a shallow
copy with selected replacements.

```js
const { title, capacity } = event;
const updated = { ...event, registered: 63 };
```

Give each field one responsibility and state its units and domain.
A capacity counts seats, while a title is display text. If both fields came
from an external record, validate them before constructing the object the
rest of the chapter uses. Readers can then tell whether a later check is
enforcing a new policy or repeating a known invariant.

## 7.1 Primitive copying and object identity

Primitive values are immutable. Object variables hold references to objects.

```js
const first = { registered: 62 };
const second = first;
second.registered = 63;
console.log(first.registered); // 63
```

Both bindings refer to the same object. Figure 4.12 contrasts that shared identity
with two separately copied number values. Spread creates a new outer object, but
nested objects remain shared unless copied deliberately.

<!-- figure:value-reference-identity -->

Optional chaining, as in `event.organizer?.email`, stops and produces `undefined`
when the value before `?.` is `null` or `undefined`. It does not validate that an
email is correct, and it should not hide a property that the program contract
requires.

Predict both identity and visible data after a nested edit. If you copy only
the event object and then change `copy.room.name`, the earlier event can
see the same room object. Copy along the path you intend to change or define
which values can be shared. Section 15.2 follows those shared references
when reasoning about lifetime.

### Copy the part you intend to edit

Suppose two instructors prepare different room assignments from the same
published event. The expression `{ ...event }` makes a new outer record.
If both drafts contain the original `room` object, an assignment to
`draft.room.name` changes the room that both drafts can read. Compare the
two objects at each level with `===`. A false result for the outer records
can be followed by true for the room objects.

When only the room name changes, copy the path from the outer record to that
room. The expression `{ ...event, room: { ...event.room, name: "Lab B" } }`
reuses the fields you intend to share and replaces the room with a new object.
A separate snapshot of supported data can be made with
`structuredClone(event)`. It creates a new graph and preserves relationships
inside it, including repeated references and cycles. It handles supported
values such as Map and Date. Functions and Document Object Model (DOM) nodes
cannot be cloned this way. Property descriptors and custom prototypes are
also outside the snapshot's contract. The browser and Node.js both supply
this operation. Figure 4.22 traces the three copying choices after the room
shared by the published record and shallow copy is changed.

The choice follows the purpose. A localized edit can copy one path while
sharing the unchanged data. A snapshot for independent later use can clone
the supported data graph when its size and types are suitable. A JavaScript
Object Notation (JSON) round trip follows the JSON data model, as Section 14.4
explains, so choose it when that representation is the intended boundary.

## 7.2 Property existence, ownership, enumeration, and deletion are separate questions

An object may expose a property directly or inherit it through its prototype.
Those are different observations. Use the operation that matches the question:

```js
Object.hasOwn(event, "title"); // true when event itself owns title
"toString" in event;          // true because the prototype chain supplies it
event.subtitle === undefined; // true for an absent property or a stored undefined
```

`Object.hasOwn(object, key)` is the clearest ordinary test for an own property.
The `in` operator asks whether the key is available anywhere on the object or
its prototype chain. Reading and comparing with `undefined` cannot distinguish
absence from a property that deliberately stores `undefined`.

Enumeration also has a contract. `Object.keys(event)` returns the object's own,
enumerable string keys; `Object.values(event)` returns their values; and
`Object.entries(event)` returns `[key, value]` pairs that work naturally with
destructuring and `for...of`:

```js
for (const [key, value] of Object.entries(event)) {
  console.log(`${key}: ${value}`);
}
```

This loop does not promise a database schema or validate a received object. It
only visits the enumerable own properties that currently exist. When a fixed
shape is required, read and validate the named properties explicitly.

`delete event.subtitle` removes an own configurable property. It is not the same
as assigning `undefined`, which leaves the property present, and it should not be
used on array indexes because that creates a sparse array. `Object.freeze()`
prevents ordinary additions, removals, and assignments on one object, but the
freeze is shallow: nested objects remain mutable unless they are frozen too.
These operations are useful when their contracts are intentional; they are not
substitutes for designing a clear data model.

Choose one question before reaching for an inspection method. Check
`Object.hasOwn(record, "room")` when the record must explicitly supply
the field. If present, decide what values are allowed. This preserves the
difference between a missing field, a stored `undefined`, and a valid
empty value.

---

### Inspect what a property permits

A property has rules in addition to a key and a value.
`Object.getOwnPropertyDescriptor(record, "id")` lets you inspect those
rules on the object itself. A data descriptor can report whether assignment
is permitted through `writable`. An accessor descriptor instead describes
the getter or setter invoked by a read or a write. Both forms can report
`enumerable` and `configurable`. The first affects operations such as
`Object.keys()` for string keys. The second affects deletion and which
rules you can change later.

Try the following in a scratch browser Console. Here the object literal
creates an ordinary editable property. The subsequent definition quietly
adds a second property with stricter defaults.

```js
const record = { id: "garden" };
Object.defineProperty(record, "revision", { value: 2 });
const revision = Object.getOwnPropertyDescriptor(record, "revision");
console.log(Object.hasOwn(record, "revision"), record.revision);
console.log(Object.keys(record).join(","));
console.log(revision.writable, revision.enumerable, revision.configurable);
```

The three lines read `true 2`, `id`, and `false false false`.
Reading, enumeration, and editing answer different questions. On an ordinary
record, `Object.freeze()` prevents adding and reconfiguring properties and
makes own data properties non-writable. Nested records can still change.
If immutable nested data is a part of the design, define how it is produced
and shared at each level.

# 8. Errors are evidence, not verdicts

A syntax error means the source cannot be parsed as written. A reference error
often means a name is unavailable. A type error means an operation is unsuitable
for the received value. An assertion error means observed behavior disagreed with
a test expectation.

A logical error is different: the program runs but produces the wrong behavior,
such as reporting `18` occupied seats when the requirement asks for remaining
seats. Logical errors may produce no exception, so predictions, examples, and
tests matter. A stack trace is a sequence of active function calls reported with
an error; the first line in external library code is not necessarily the source
of the application defect.

Read an error from the first relevant frame of its stack, not only from the last
line. Record the error name, message, file, line, operation being attempted,
actual input, and expected contract. Figure 4.13 turns those observations into a
repeatable diagnosis path.

<!-- figure:javascript-debugging -->

Use a repeatable debugging record. Write the expected result before running the
program, record the actual result, locate the first operation where the two
diverge, and then test one explanation at a time. For example, if `"62" + 1`
prints `"621"`, inspect the input type before changing the arithmetic. Convert
the string at the boundary, validate the number, and rerun the same case. This
keeps a repair connected to evidence instead of relying on a guess.

Throw an `Error` object when a function cannot honor its contract.

```js
if (!Number.isFinite(event.capacity)) {
  throw new TypeError("Event capacity must be a finite number.");
}
```

Do not catch every error merely to suppress it. Catch an exception only where the
program can add context, recover, translate it into an appropriate boundary
response, or perform necessary cleanup. Otherwise allow it to remain visible
during development.

Use a small `try` block around the operation you can meaningfully recover
from. Keep the original failure available to diagnostics while returning
an actionable result for expected invalid input. After the repair,
reproduce the original failure and add a test that would have detected it.

## 8.1 Preserve the cause and finish the operation cleanly

Suppose an event preview usually shows the number of seats
left for Robotics Night. It receives an event with capacity 4
and one registration, so it displays 3 available seats.
When the event has capacity 0, the preview has two audiences.
The student needs a message about getting the event corrected.
The person diagnosing the problem needs to know that the
registration ledger rejected the capacity.

Read `new RegistrationLedger(capacity, registered)` as a request
to build a seat counter from those two numbers. Its constructor,
explained in Section 12.2, raises `RangeError` when either number
falls outside the permitted range.
The preview gives that failure context without discarding it.
It defines a small `PreviewError` class that extends `Error`
and sets its `name` to `"PreviewError"`. The class inherits the
constructor, so the first argument supplies the message and the
second can carry a cause.

```js
function preparePreview(event) {
  const { title, capacity, registered } = event;
  let ledger;
  try {
    ledger = new RegistrationLedger(capacity, registered);
  } catch (cause) {
    if (!(cause instanceof RangeError)) throw cause;
    throw new PreviewError("Could not build the event seat preview.", { cause });
  }
  return { title, remaining: ledger.remaining };
}
```

If the constructor completes, execution continues at the return
after `catch`. If it throws, control jumps to the catch block
with the thrown value bound to `cause`. The first line checks
whether the error belongs to the range failure this layer can
explain. Any other value is thrown again. For a range failure,
the new error says which operation failed and stores the original
error in its `cause` property. A debugger can inspect both
`error.name` and `error.cause.message`. The new error and its
cause have different jobs and may have different stack traces.

The `try` block surrounds construction. If the caller passes
`null`, destructuring fails before that block, where there is no
capacity to interpret. That is a `TypeError` about the shape of
the argument. Figure 4.42 in the preview error workshop traces
the known capacity failure through both layers.

### Handle the known outcome at the boundary

The caller starts the preview and marks the button busy.
It calls `preparePreview()`, then turns either the successful
result or the recognized error into a record the interface can use.
The `finally` block releases the busy state in both cases.

```js
function attemptPreview(event, setBusy) {
  setBusy(true);
  try {
    return { ok: true, preview: preparePreview(event) };
  } catch (error) {
    if (!(error instanceof PreviewError)) throw error;
    return { ok: false, error };
  } finally {
    setBusy(false);
  }
}
```

In the successful path, the `return` prepares the success record.
The `finally` block runs before that record reaches the caller.
With an invalid capacity, the catch prepares the failure record
and the same cleanup runs. An unexpected error is thrown again
in the catch, and the cleanup still runs as control leaves the
statement. If cleanup throws or returns, it can replace the
pending error or return value. Keep cleanup focused so it can
finish normally and preserve that result.

The workshop's busy callback changes the actual button's
`disabled` property and records the values `true` and `false`.
Both updates happen during one synchronous call. The browser
may paint only after both have happened, so the displayed trace
is the evidence that the callback ran twice. Chapter 6 adds
operations that wait for a network response, where loading
states can stay visible across multiple browser updates.

Use a predictable error type for decisions like the
`instanceof PreviewError` check in this example. Human-readable
messages can change or be translated. The interface displays a
separate, actionable message to the student. The lab diagnostics
identify the failed operation and the original cause using
synthetic data. When debugging a different event, inspect the
first failing argument as well as the outer error.

---

# 9. Small tests make behavior repeatable

A test supplies an input, observes a result, and compares it with an expectation.
Pure functions are especially testable because their return value depends on
explicit arguments rather than hidden page or network state.

```js
import test from "node:test";
import assert from "node:assert/strict";
import { seatsRemaining } from "./events.js";

test("calculates available seats", () => {
  const event = { capacity: 80, registered: 62 };
  assert.equal(seatsRemaining(event), 18);
});
```

`test(...)` registers a named case. The callback performs the case.
`assert.equal(actual, expected)` compares an observed value with the required
value using strict equality. When it fails, read the test name, actual value,
expected value, operator, and first relevant application frame. Do not change the
expected value merely to make the failure disappear; first decide whether the
implementation or the stated requirement is wrong.

Run the supplied Week 4 tests from the coursework repository root.

```text
npm test
```

A passing test is evidence for the tested examples, not proof that every possible
input is correct. Include normal cases, boundary cases, and invalid inputs. A test
name should state behavior, and a failure should make the disagreement easy to
locate.

For `seatsRemaining`, useful cases include an ordinary event, a sold-out event,
an event whose registration count exceeds capacity, and invalid nonnumeric
fields. The expected results might be `18`, `0`, `0`, and a clear exception.
Together they exercise the normal path, boundary, defensive rule, and contract
failure. Tests are executable examples of the requirement; they do not replace
the requirement itself.

For each test, write the failure it should catch. A test for the exact
capacity should fail if you temporarily change `>=` to `>` in a local
scratch copy. A test that still passes may be exercising a different path.
Restore the intended code and run the test runner again. This exercise
connects a test name to the defect it can detect.

## 9.1 Make a closing-time test repeatable

Campus Hub announces that registration closes at
`2026-12-18T15:00:00.000Z`. The suffix `Z` marks Coordinated
Universal Time (UTC). At the exact instant printed in the
announcement, the form should already be closed. This
deadline is an **exclusive upper bound**. An instant before
the bound can be accepted. The instant equal to it is the
first to be refused. Figure 4.44 marks the three places we
will test.

JavaScript can represent these instants as whole millisecond
counts from the start of 1 January 1970 in UTC. The lab uses
`Date.parse()` on the published timestamp to obtain the
deadline. When a real event is checked, the application can
read the current time with `Date.now()` and pass the number
to its decision function. The decision itself receives the
time as an argument, so a test can choose any instant without
waiting or changing the computer's clock.

```js
function canRegisterAt(now, deadline) {
  if (!Number.isSafeInteger(now) || !Number.isSafeInteger(deadline)) {
    throw new RangeError("Both instants must be safe integer millisecond values.");
  }
  return now < deadline;
}
```

Read `now` as the instant being tested, which could be an
actual current time or a fixed fixture. Read `deadline` as
the event's stated closing time. Both arguments use the same
unit. The guard rejects invalid numeric values and timestamp
strings before JavaScript can coerce them during comparison.
The function compares values that the caller has already
interpreted as instants. It does not parse dates or choose a
time zone. The deployed service would apply the event's
deadline using its own clock. The browser demonstration lets
students inspect the rule as a local calculation.

### Derive the cases from the requirement

Write three cases against a fixed deadline. One millisecond
before it, expect `true`. At the exact deadline, expect
`false`. One millisecond afterward, still expect `false`.
These neighboring values test both sides of the transition
and the decision at the edge. A separate invalid-input test
checks an argument such as `NaN`. It expects the guard to
throw. This distinguishes a closed registration from an
unusable time value.

The actual test file stores the three expected decisions
in a data fixture and registers one named test per row.
`assert.equal(canRegisterAt(deadline + offset, deadline), expected)`
calls the rule with a fixed input and compares its Boolean
result with a value taken from the written requirement.
If the expected values were calculated with the same
comparison used by the implementation, a change to that
comparison could move both sides together. Set the expected
values before exercising the code.

### Check that the test detects a likely defect

The workshop offers a deliberately faulty `<=` rule. It
agrees with the intended rule one millisecond before and
one millisecond after the deadline. It gives the wrong answer
only on equality. With the faulty rule selected, the middle
row therefore reads `Closed` as expected and `Open` as observed.
Figure 4.45 shows that one disagreement. The other two passing
rows explain why ordinary early and late examples alone
would miss the defect.

Use the same approach with future boundary tests. Identify
the requirement, choose a nearby mistake to check, then verify
that the intended case detects it. Keep the test independent
of the wall clock and give each case a name that identifies
the instant it represents. Passing tests document the cases
you chose. Investigate any separate requirement about where
the clock reading comes from or when a server accepts the
final request.

---

# 10. Execution has preparation, calls, and returns

JavaScript does more than read a file one line at a time. Before evaluating a
script or module, the engine parses its source and checks whether the grammar is
valid. It then prepares bindings for the relevant scopes. During execution, each
function call receives an **execution context** containing its parameters, local
bindings, and connection to the surrounding lexical environment.

The **call stack** records which calls are active. The running script begins at
the bottom. Calling `summarizeEvents()` adds a frame; calling
`seatsRemaining()` from inside it adds another. A `return` removes the current
frame and sends its result to the previous one. Figure 4.14 shows this sequence.
Only the top frame executes at one instant in this synchronous example.

<!-- figure:javascript-call-stack-closure -->

This model explains a stack trace. The frames do not describe several errors;
they describe the route by which execution reached one reported failure. Start
with the first frame that belongs to your application, inspect its arguments and
locals, and then move outward only when the defect originates in a caller.

Trace a nested call by writing one frame per active call. Include the
arguments and the destination for its return value. Recursion needs a base
case and progress toward it. JavaScript implementations have practical stack
limits, so use an iterative solution for an unbounded traversal when the
depth is outside the application's control.

## 10.1 Declaration timing, hoisting, and the temporal dead zone

People sometimes say that declarations are "moved to the top." No source text is
physically moved. During scope preparation, JavaScript creates bindings before
the statements execute, but different declarations have different access rules.

**Table 4.11 - Declaration timing and the safe working rule**

| Declaration | Before its source declaration executes | Working rule |
|---|---|---|
| `const` | Binding exists but cannot be accessed; access throws `ReferenceError` | Declare before use and initialize once |
| `let` | Binding exists but cannot be accessed; access throws `ReferenceError` | Declare before use; reassign only when the algorithm requires it |
| Function declaration | Callable throughout its scope after successful parsing | Use for named domain operations |
| `var` | Binding exists with value `undefined`; function scoped | Read legacy code, but do not introduce it in course code |

The region from the start of a scope until a `let` or `const` declaration is
evaluated is called the **temporal dead zone (TDZ)**. The name describes an
access restriction, not elapsed clock time.

```js
console.log(status); // ReferenceError: cannot access before initialization
const status = "open";
```

Declaring a new binding with the same name inside a nested scope is
**shadowing**. It is legal when the meanings are truly local, but repeated
shadowing makes traces harder to read. Prefer distinct domain names when two
values have different roles.

The phrase “hoisting” describes observable declaration timing. Trace what
exists at scope entry, which binding a read resolves to, and whether it is
initialized at that point. This is especially useful when an inner declaration
temporarily shadows a usable name from the outer scope.

## 10.2 Closures preserve lexical access

A function value carries access to the lexical environment in which it was
created. That combination is a **closure**. The preserved binding remains
available even after the outer function has returned.

```js
function createRegistrationCounter(initialCount = 0) {
  let count = initialCount;

  return function registerOne() {
    count += 1;
    return count;
  };
}

const register = createRegistrationCounter(62);
register(); // 63
register(); // 64
```

Each call to `createRegistrationCounter()` creates a separate `count` binding.
The returned function can update that binding, while code outside the closure
cannot assign it directly. Closures support private state, callbacks, event
handlers, and modules. They can also retain large objects longer than intended,
so long-lived closures should capture only the state they actually need.

Trace a closure from the factory call that created it. Two functions
returned by different factory calls can carry their own state, and two
methods returned by a single factory can share one private binding. Draw
the links between returned functions and the retained bindings before
predicting the next call.

### Trace the names a callback reads after a loop

Suppose Campus Hub creates a button for each of three events.
Robotics Night is at index 0, Web Clinic at index 1, and
Campus Orchestra at index 2. A **callback** is a function
stored for another part of the program to call. Here the
setup code creates three functions. A click can call one
long after setup has finished.

The first version uses `var` to illustrate a bug in older
JavaScript. Each arrow expression creates a distinct
function. They all read the same function-scoped binding
named `index`. The loop increments that binding until
`index === 3`, when the condition fails. Calling any of
the three functions afterward reads 3. Since the array's
last index is 2, `events[3]` produces `undefined`.

```js
function handlersWithVar(events) {
  const handlers = [];
  for (var index = 0; index < events.length; index += 1) {
    handlers.push(() => ({ key: index, event: events[index] }));
  }
  return handlers;
}
```

`handlers.push()` places the function in the array.
The lookup runs later, when the callback is called.
Figure 4.46 in the callback binding workshop shows the
three functions pointing to a single `var` binding.

In a counted `for` loop, declaring the name with `let`
in the loop header gives the body a separate binding
for each iteration. This means the callbacks can still
read 0, 1, and 2 when they run. A `let index` declared
outside the loop and then assigned in the loop header
would still give the callbacks one shared binding.
The location of the declaration is part of the behavior.

```js
function handlersWithLet(events) {
  const handlers = [];
  for (let index = 0; index < events.length; index += 1) {
    handlers.push(() => ({ key: index, event: events[index] }));
  }
  return handlers;
}
```

### Capture the identifier when the list can move

The `let` version correctly remembers a position. Reverse
the original array in place and read index 0 again.
Campus Orchestra now occupies that position. A callback
that represents the Robotics Night button should follow
Robotics Night when the list is reordered. Store its
identifier (ID) during setup and look it up when the
callback runs.

```js
function handlersWithId(events) {
  return events.map(({ id }) => () => ({
    key: id,
    event: events.find(event => event.id === id),
  }));
}
```

For every record, `map()` calls the outer arrow and
destructures that record's `id` into a new parameter
binding. It returns an inner arrow. That arrow reads
the identifier from the outer invocation when it is
called. The first inner arrow therefore looks for
`"robotics"` even after the array is reordered.
If the event was removed, `find()` returns `undefined`.
The page can handle that result without opening a
different record.

These callbacks use current records in the same array
that was supplied during setup. If the application
replaces that array with a new one elsewhere, a callback
that captured the old parameter still sees the old
array. In a larger application, resolve the identifier
against the current model when the handler runs.
Capturing an object reference also leaves its fields
open to later changes. The workshop captures the
primitive identifier and then reads the record it
finds. Chapter 5 develops the browser-side event handler
that calls such a function.

## 10.3 Walk a tree with recursive calls or an explicit stack

The Campus Hub event list can be grouped by faculty. Engineering lists
Robotics Night and a Web Clinic. Arts lists the Campus Orchestra. A group
can also contain another group. If you want to know how many seats remain
across the whole programme, you can add the seats for each event inside
Engineering, do the same for Arts, and add the two subtotals. The rule
works even if Engineering creates another group for workshops next week.

This structure is a **tree**. Its first record, Campus Hub, is the
**root**. Every record is a **node**. A group points to its **children**
through an array. An event is a **leaf** with an available seat count
and no children. Figure 4.32 in the programme tree workshop shows
the groups, the events, and the totals returned as calls finish.
The example assumes a finite tree. Each event occurs once and every seat
count is a nonnegative safe integer small enough for the total to be exact.

### Trace a call from its input to its return

The function below takes one node. The second parameter is an optional
callback. The lab supplies a function that records each visited identifier.
When the callback is omitted, the default arrow function takes no action.
Passing the same callback to each child lets the page record visits across
all levels of the tree. The function ignores the return value from
`visit(node.id)`. Its own return value is the sum of the available
seats in the events it visited.

```js
function countSeats(node, visit = () => {}) {
  visit(node.id);
  if ("seats" in node) return node.seats;

  let total = 0;
  for (const child of node.children) {
    total += countSeats(child, visit);
  }
  return total;
}
```

A call that receives an event returns its seat count immediately. That
branch is the **base case**. An event with zero seats reaches the same
branch as one with three. The expression `"seats" in node` checks for
the field. A test such as `if (node.seats)` would send zero to the group
branch because zero is falsy. An empty group returns zero too. Its loop
runs zero times, so its local total stays at the initial value.

In the **recursive case**, the function delegates each child to a new
call of itself. Start with Campus Hub. Its call pauses at the Engineering
child, and the Engineering call pauses at Robotics Night. The Robotics
call returns 3 to Engineering, which adds it to its own total. The
Web Clinic call returns 2. Engineering returns 5, and the Campus Hub
call adds it to its own total. Arts returns 0 from the orchestra.
The root returns 5 after both groups have contributed.

During the robotics call, three `countSeats` calls are active.
Each has its own parameter bindings and the group calls have separate
local totals. Returning from Robotics removes that call's frame.
Engineering can then visit the Web Clinic. The traversal is
**depth-first** because it follows a branch before visiting the next
sibling. It is **preorder** because the optional callback records a
node on entry, before its children. The subtotals are computed on
the way back from those calls.

### Store pending work in an array

In a finite tree, each recursive call descends toward a leaf or an
empty group. A path that leads back to an ancestor can keep the calls
going. A valid tree can also be deep enough to exhaust the runtime's
call stack. The maximum call depth varies by runtime and context.
When input depth is outside your control, an explicit stack lets the
function keep the pending nodes in an ordinary array.

```js
function countSeatsWithStack(root, visit = () => {}) {
  const pending = [root];
  let total = 0;
  while (pending.length > 0) {
    const node = pending.pop();
    visit(node.id);
    if ("seats" in node) {
      total += node.seats;
    } else {
      for (let index = node.children.length - 1; index >= 0; index -= 1) {
        pending.push(node.children[index]);
      }
    }
  }
  return total;
}
```

`pop()` removes the last item in the array. At the root, push Arts
first and then Engineering, so Engineering comes off first. Processing
Engineering pushes Web Clinic and then Robotics Night. At that moment
`pending` contains Arts, Web Clinic, and Robotics Night in that order.
The next `pop()` visits Robotics Night. Inserting children from right
to left preserves the left-to-right order of the recursive visit.

With `n` nodes, both algorithms visit each node once and take
`O(n)` time when each visit does constant work. The recursive
function has at most one active frame per node on a root-to-leaf path,
so its stack space is `O(h)` for tree height `h` measured in nodes.
The explicit stack can hold up to `O(n)` pending nodes in a wide tree.
These bounds exclude the input tree and the optional visit log. Saving
every visit adds `O(n)` space to either run.

The workshop passes trees created in its own module. Data received from
outside the application needs validation. A graph with shared nodes or
cycles requires a separate decision about what counts once. For example,
if two groups link to the same event record, should the total count the
event per group or once for the whole campus? A visited set can prevent
repeated visits when each event should count once. Changing from calls
to an array alone leaves the counting rule and cycle behavior unchanged.

---

# 11. Functions are values as well as procedures

JavaScript functions are objects and can be stored, returned, and supplied as
arguments. A **higher-order function** receives a function, returns one, or both.
Array methods such as `map()` are higher-order functions because they receive a
callback.

```js
function byRemainingSeats(left, right) {
  return seatsRemaining(left) - seatsRemaining(right);
}

const ordered = events.toSorted(byRemainingSeats);
```

The callback is passed as `byRemainingSeats`, without parentheses. Writing
`byRemainingSeats()` would call it immediately and pass its result instead.
`toSorted()` returns a new array; `sort()` changes the original array. Both use a
comparison function that must return a negative number, zero, or a positive
number. Returning only `true` or `false` does not define a complete ordering.

Default parameters apply when an argument is missing or explicitly
`undefined`. Rest parameters collect remaining arguments into an array.

```js
function totalRegistrations(...counts) {
  return counts.reduce((total, count) => total + count, 0);
}
```

Spread syntax looks similar but works at the call site: `totalRegistrations(...values)`
expands an iterable into separate arguments. Rest collects; spread expands.

A higher-order function either receives a function, returns one, or
does both. Read the calling contract in each direction. A predicate gets
an event and decides inclusion. A factory can return a predicate that
captures the threshold. This same separation will reappear when Chapter 5
registers an event listener for later invocation.

## 11.1 Method calls and `this`

A function stored in an object property is commonly called a **method**. For an
ordinary method call, the value before the dot supplies `this`.

```js
const event = {
  title: "Robotics night",
  describe() {
    return `Event: ${this.title}`;
  },
};

event.describe(); // "Event: Robotics night"
```

`this` is determined by how an ordinary function is called, not by where its
source text appears. Detaching the method loses that call-site relationship.

```js
const describe = event.describe;
describe(); // TypeError in this module: this is undefined
```

Arrow functions do not create their own `this`; they close over the surrounding
one. That makes arrows useful for callbacks, but usually unsuitable for object
methods that need the receiving object. `call()`, `apply()`, and `bind()` can
select or permanently connect a `this` value, but explicit parameters are often
clearer for ordinary application calculations.

Identify the call site whenever a method loses access to its receiver.
`model.total()` and `const total = model.total; total()` use the
same function value with different receiver information. Preserve
a receiver when handing work to a callback, or redesign the calculation
to receive the needed object explicitly.

---

# 12. Objects delegate through prototypes

Every ordinary object has an internal prototype link to another object or to
`null`. When a requested property is absent from the object itself, JavaScript
continues the lookup through that **prototype chain**. Figure 4.15 shows lookup
as a sequence. The first matching property wins; reaching `null` produces
`undefined`.

<!-- figure:javascript-prototype-chain -->

```js
const eventMethods = {
  describe() {
    return `${this.title}: ${this.capacity} seats`;
  },
};

const event = Object.create(eventMethods);
event.title = "Robotics night";
event.capacity = 80;
event.describe();
```

`event` owns `title` and `capacity`; it inherits access to `describe`. Use
`Object.hasOwn(event, "title")` when the distinction between an own and inherited
property matters. Avoid trusting arbitrary inherited keys from unvalidated
input.

Separate where a method is found from the receiver it uses. A method
found on a prototype can still read values from the instance that
appeared before the dot. If an instance shadows the same name, inspect
its own property before attributing the behavior to the prototype.

## 12.1 Classes provide familiar syntax over prototypes

The `class` syntax defines a constructor and prototype methods while preserving
JavaScript's prototype model.

```js
class CampusEvent {
  constructor({ title, capacity, registered = 0 }) {
    if (!title?.trim()) throw new TypeError("title is required");
    if (!Number.isFinite(capacity) || capacity <= 0) {
      throw new RangeError("capacity must be positive");
    }
    this.title = title.trim();
    this.capacity = capacity;
    this.registered = registered;
  }

  get remaining() {
    return Math.max(0, this.capacity - this.registered);
  }
}
```

Call a class with `new`. The constructor initializes one new instance; methods
are shared through the prototype. A getter such as `remaining` is read like a
property but runs code. Use a class when instances share behavior and must
maintain invariants. A plain object plus pure functions is often clearer for
records received from an API. Inheritance with `extends` can express a genuine
"is a" relationship, but composition is usually easier to change and test.

Private fields such as `#registrations` are enforced by the language and may be
useful for internal state. They are different from naming conventions that begin
with an underscore.

Design a class around invariants and useful operations. If status is
derived from capacity and registrations, compute it from those facts
or keep updates inside a controlled method. Storing two independently
writable representations of the same fact invites disagreement. Use
composition when a class needs a collaborator without a genuine
subtype relationship.

## 12.2 Keep an instance valid as reservations change

An event has four seats and one registration. A request for two
more seats succeeds, bringing the registration count to three.
A second request for two must leave the count at three. This
gives the class an **invariant**, a rule that must hold after
construction and after every operation. The registered count
must be a whole number between zero and capacity, inclusive.
Capacity must be a positive safe integer.

The ledger keeps both numbers in private fields. Read the class
from top to bottom. First the constructor establishes the
invariant. Then the getter tells callers how much space remains.
The reservation method checks the request and changes the count
only after those checks have passed. Finally, `toRecord()`
copies the two facts into a plain object. Consider
`new RegistrationLedger(4, 5)` as you read the constructor.
Five registrations exceed capacity, so construction stops
with an exception.

```js
class RegistrationLedger {
  #capacity;
  #registered;

  constructor(capacity, registered = 0) {
    if (!Number.isSafeInteger(capacity) || capacity < 1) {
      throw new RangeError("Capacity must be a positive safe integer.");
    }
    if (!Number.isSafeInteger(registered) || registered < 0 || registered > capacity) {
      throw new RangeError("Registered must be a safe integer within capacity.");
    }
    this.#capacity = capacity;
    this.#registered = registered;
  }

  get remaining() {
    return this.#capacity - this.#registered;
  }

  reserve(count) {
    if (!Number.isSafeInteger(count) || count < 1) {
      throw new RangeError("Reservation count must be a positive safe integer.");
    }
    if (count > this.remaining) return false;
    this.#registered += count;
    return true;
  }

  toRecord() {
    return { capacity: this.#capacity, registered: this.#registered };
  }
}
```

The expression `new RegistrationLedger(4, 1)` calls the constructor
and initializes a separate pair of fields on the new instance.
Here, four is the capacity and one is the initial registration
count. If the second argument is omitted, the default is zero.
Separate calls to `new` create independent field values.
The public methods and getter are defined on the class's
prototype, which the instances share. Figure 4.36 in the
registration ledger workshop traces a request into the
private state and a read back out.

### Read a getter, call a method

Write `ledger.remaining` to read the getter. The read invokes
the getter body and produces the current difference. Calling
`ledger.remaining()` would first read a number and then try to
call it, which raises `TypeError`. The getter has no setter,
so `ledger.remaining = 10` also raises `TypeError` in the
strict-mode module. There is no separately stored count of
vacancies for the rest of the program to keep synchronized.

To request a change, call `ledger.reserve(2)`. A count of
zero, a fraction, or the string `"2"` is outside the method's
contract and raises `RangeError`. A valid quantity may still
exceed availability. In that case the method returns `false`
and leaves the instance as it was. A valid quantity equal
to the available space is accepted. The new registered count
then equals capacity, and the getter returns zero. If a
form supplies a number as text, validate and convert it before
calling the method.

The call expression `ledger.reserve(2)` supplies `ledger` as
`this`. If you write `const reserve = ledger.reserve` and call
`reserve(2)`, the function loses that receiver. The class method
runs in strict mode, so the read of `this.remaining` fails because
`this` is `undefined`. Use `() => ledger.reserve(2)` when passing
an action to a button handler, or use `ledger.reserve.bind(ledger)`
to keep the receiver.

### Make the data you exchange explicit

The leading `#` is part of the private field syntax. Source code
outside the class that tries to use `ledger.#registered` fails
to parse. A name beginning with an underscore would be an ordinary
property. Private fields also do not appear in `Object.keys()`,
object spread, or ordinary JavaScript Object Notation (JSON)
serialization. In this example `Object.keys(ledger)` yields
`[]`. The instance still contains its two private values.
Likewise, `Object.freeze(ledger)` affects ordinary properties
and does not stop a method from updating its private fields.

If an interface needs the numbers, call `ledger.toRecord()`.
It constructs a new object with two numbers. A record saved
before a reservation keeps its earlier values because the method
copied the numbers out. Serializing that record gives explicit
data. When restoring from an approved record, pass its checked
fields into `new RegistrationLedger(record.capacity, record.registered)`.
The constructor applies the same invariant as it did for the
original instance. Turning plain data into an object with the
class prototype alone does not install private fields.

Use a class when a stateful model benefits from controlling
its updates in one place. A plain record and pure functions also
work well when each operation returns new data for a caller to
store. A controller can hold a ledger and call its public methods
by composition. Here, the browser lab keeps one ledger in memory.
For real registration across multiple clients, the server must
check capacity and commit each reservation as a single operation.

---

# 13. Choose a collection by the question it must answer

Arrays and objects are not the only standard collections. Choose from the
operations the program needs rather than from habit.

**Table 4.12 - Collection choices and their strongest use**

| Structure | Key or order model | Strong use | Important boundary |
|---|---|---|---|
| Array | Integer indexes in sequence | Ordered lists, transformation pipelines | Searching by arbitrary key is linear unless another index exists |
| Plain object | String or symbol property keys | A record with known field names | Inherits object behavior; validate external keys |
| `Map` | Keys of any value type, insertion ordered | Dynamic lookup table with frequent add, get, and delete | Convert deliberately before JSON serialization |
| `Set` | Unique values, insertion ordered | Membership and duplicate removal | Object uniqueness uses identity, not deep content equality |

```js
const eventByTitle = new Map(events.map((event) => [event.title, event]));
const categories = new Set(events.map((event) => event.category));

eventByTitle.get("Robotics night");
categories.has("technology");
```

`Map` and `Set` expose `size`, not `length`. Their keys and values are iterable,
so `for...of` and spread work with them. Objects expose enumerable own entries
through `Object.keys()`, `Object.values()`, and `Object.entries()`.

Model the workload before choosing a container. A single `find()` can
read up to all `n` records and requires no extra index. Repeating that
scan for `q` independent lookups can inspect up to `n × q` records.
Building a `Map` reads the records once and stores the associations. The
language standard requires average access time sublinear in the number
of elements. It leaves implementation details to engines. Figure 4.20
shows why the index also needs a duplicate-key and update policy.

## 13.1 Iterables and iterators

An **iterable** can produce an iterator, normally through the well-known
`Symbol.iterator` method. Arrays, strings, maps, and sets are iterable. An
iterator's `next()` method returns objects shaped like `{ value, done }`.
Most application code should use `for...of`, spread, or collection methods
instead of operating an iterator manually, but the protocol explains why the
same syntax works across different collections.

Generators declared with `function*` can pause at `yield` and implement custom
iterables. They are useful for lazy sequences and advanced control flows, yet
they are not required for the first Campus Hub features.

Notice the difference between a reusable iterable and an iterator
already partway through its sequence. Two calls to an array's iterator
method can create independent traversals. A generator object often
acts as its own iterator, so consuming it changes what the next
consumer will see. Document that lifetime when returning a sequence.

---

### Trace suspension and early exit

Calling a generator function creates an iterator. Its body begins to run when
you request the first item with `next()`. A `yield` hands a value to the
caller and pauses at that point. The next request resumes it. Observe both
fields of the result. A yielded value of `undefined` can still arrive with
`done: false`. When the generator completes, `done: true` marks the end.

Consider the workshop's three records. The first is full, the next has two
seats, and the third has four. A `for...of` loop that stops after receiving
the first open ID checks only the first two records. On `break`, the loop
closes the generator through its `return()` method. Control passes through
the generator's `finally` block, which records `closed`. A full traversal
also runs that cleanup, after reading all three records. This is useful when
work should be performed on demand or a producer owns a resource that should
be released when its consumer finishes. Chapter 6 extends this model to work
that must wait.

## 13.2 Reconcile two lists with set operations

Campus Hub runs a workshop that requires introductory training.
The registration file lists `S-03`, `S-01`, `S-02`, `S-01`,
and `S-05`. The training file lists `S-01`, `S-03`, and
`S-04`. There are five registration rows and four distinct
people. The workshop must decide who has both a registration
and a training record. It also needs one list for registered
people still awaiting training and another for training records
without a matching registration.

Use `new Set(registrationRows)` to collect distinct participant
identifiers. When `S-01` appears for the second time, it already
belongs to the set. The second row for that identifier adds no
new member. The set retains the order of first insertion.
`registered.size` gives the unique count and
`registered.has("S-01")` checks membership. If a duplicate row
is important evidence for an audit, keep the original array
as well. The workshop shows both the rows and the unique set.

Sets compare values by a rule called `SameValueZero`. For
participant identifiers, the same string matches exactly. The
number `1` and the string `"1"` are separate values. Numeric
`NaN` matches another `NaN` in a set, and positive and negative
zero are treated as one value. An object is compared by identity.
Two separately created objects with the same `id` property
are separate members. If the rule is one member per participant,
use the validated identifier string as the set entry.

### Read the overlap and the two differences

```js
function reconcileRoster(registered, completed) {
  const eligible = registered.intersection(completed);
  return {
    eligible,
    pending: registered.difference(completed),
    unregistered: completed.difference(registered),
    eligibleInRegistrationOrder: [...registered].filter(id => eligible.has(id)),
  };
}
```

The **intersection** contains members of both sets. Here it
contains `S-01` and `S-03`. The first **difference**, registered
minus completed, gives `S-02` and `S-05`. These participants
still need training. The second difference goes in the opposite
direction. It gives `S-04`, whose completion has no matching
registration. Figure 4.40 in the training roster workshop places
each identifier in one of these three regions. In a difference,
the receiver to the left of the dot decides which list you start with.

If a report needs everyone on either list, `registered.union(completed)`
returns the **union**. It contains five identifiers in this example.
`registered.symmetricDifference(completed)` returns members found
on exactly one list. It contains the two awaiting training and
the one without a registration. Each operation returns a new set.
The inputs still hold their original members.

Other methods return a Boolean answer. `registered.isSubsetOf(completed)`
asks whether every registration has completed training. It is
`false` here because `S-02` and `S-05` are pending.
`completed.isSupersetOf(registered)` asks the same question with
the receiver and argument reversed. `registered.isDisjointFrom(completed)`
asks whether the overlap is empty. It is `false` here because
two participants belong to both sets. The set operations are
available in the course's pinned runtime and supported browsers.

### Choose the screen order separately

The order of `intersection()` follows the smaller set. If the
sizes are equal, it follows the receiver. The training set
starts with `S-01` and is smaller than the registration set,
so the intersection initially lists `S-01` before `S-03`.
For an attendance screen that should follow registration order,
iterate over the registrations and keep each identifier found
in the overlap. That is why the function spreads `registered`
into an array and filters it with `eligible.has(id)`. This array
has the same eligible members, listed as `S-03` and then `S-01`.
The interface has an explicit ordering rule even if the sizes
of the input sets later change.

Use a map when the interface also needs a full participant
record by identifier. The set answers whether someone belongs.
The map can attach a name or other data to that identifier.
The workshop works with synthetic identifiers and keeps the
two responsibilities separate.

## 13.3 Group records by the key that defines a group

Campus Hub has three events to put on a room schedule. Robotics Night and
Web Clinic meet in room `ENG-101`. Optics Demo meets in `SCI-101`.
Both rooms are called Lab 1 on their doors. If the schedule puts all three
events under a single Lab 1 heading, someone could go to the wrong building.
The first decision is which fact makes two events belong together.

A **grouping** divides a collection into named buckets. In this example,
a bucket contains the events in one room. Filtering asks which records
should remain in a list. Grouping distributes all the records across buckets.
Counting can come afterward. A three-event list can produce two room
buckets whose lengths are 2 and 1. If the schedule needs total capacity
rather than number of events, it must calculate that from the fields of
each bucket's records.

Both `Object.groupBy(items, selectKey)` and `Map.groupBy(items, selectKey)`
call the selector with the current item and its zero-based position.
The selector returns a key. Think of the algorithm as a loop that finds or
creates the bucket for the key and appends the item to the end of that bucket.
Each bucket is a new array in encounter order. The objects in that array
are the original records. The inputs may be any iterables, including an
array or a generator. When we build three views from the same input, we
first spread it into an array so a generator is consumed only once.

```js
export function groupRoomEvents(events) {
  const schedule = [...events];
  return {
    byName: Object.groupBy(schedule, event => event.room.name),
    byReference: Map.groupBy(schedule, event => event.room),
    byCode: Object.groupBy(schedule, event => event.room.code),
  };
}
```

Read the three selectors in Figure 4.50 before looking at the output.

**Room name.** The selector returns `"Lab 1"` for every event. The grouping
has one bucket. The grouping function follows the name rule exactly,
even though the name cannot distinguish the rooms.

**Room object.** The selector returns the room object itself.
`Map.groupBy()` uses the same key rules as `Map`. When two events
point to the same room object, they share a bucket. In the workshop,
copying the Web Clinic room creates a third object. The Map now has
three buckets, even though two room objects have the same code and
the same name. To read the original engineering bucket, use
`byReference.get(engineering)` with the original room reference.

**Room code.** The selector returns `"ENG-101"` or `"SCI-101"`.
The code follows the room across copies and data loads, provided
the application guarantees that each code identifies one room.
Read the first bucket with `byCode["ENG-101"]`. An unknown code
yields `undefined`. Use `byCode[code] ?? []` when the view only
needs a list and an empty list accurately represents absence.

`Object.groupBy()` returns an object with a null prototype. Its own
properties hold the groups. It has no inherited `hasOwnProperty` method.
Use `Object.hasOwn(byCode, code)` to test membership. It converts
non-symbol keys to strings, so the number `1` and string `"1"` go into
the same group. A Map preserves these two keys as distinct values.
A Map visits its keys in first-insertion order. Ordinary object
enumeration places array-index keys in numeric order before other string
keys, and `Object.entries()` omits symbol keys. Use a Map when the key
type or order matters to the caller. [MDN Object.groupBy()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/groupBy)
and [MDN Map.groupBy()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map/groupBy)
document the two result types.

A group describes the records at the time of classification. If an event
is moved to a different room, a previously built group does not move it.
If the event object was edited in place, the old bucket still points to
that object and now shows its new room. Rebuild the view when the grouping
key changes. This is the same question as in the seat cache workshop.
Which input fields must stay unchanged for a derived result to remain valid?

The grouping methods are static. Call them on `Object` and `Map`.
If an older browser lacks either method, feature-detect it before using
it. A `for...of` loop with a Map implements the same bucket-building
idea in earlier runtimes. For each event, read the code, create an empty
array if the code has no bucket, then push the event into it. That method
returns a Map and its callers read buckets with `get()`.
For an extended practice problem about classifying and counting records,
see [Higher-Order Functions in Eloquent JavaScript](https://eloquentjavascript.net/05_higher_order.html).

## 13.4 Index a directory and match each event

The event list now carries a room code such as `"ENG-101"` in each
record. The room directory supplies the display name for that code.
Campus Hub can rename Engineering Lab once in the directory. Every
event that points to its code can then show the same new name.
To prepare the schedule, match each event's `roomCode` against a
directory entry's `code`. This operation is a **join**. It combines
information from two collections using a matching rule.

Start with `find()`. For each event, scan the directory from the start
until a matching code appears. A scan that finds no match returns
`undefined`. The workshop counts each call to the predicate so you
can check the work by hand.

```js
export function scanRooms(events, rooms) {
  let comparisons = 0;
  const rows = events.map(event => {
    const room = rooms.find(candidate => {
      comparisons += 1;
      return candidate.code === event.roomCode;
    });
    return { ...event, room: room ?? null };
  });
  return { rows, comparisons };
}
```

The second approach builds a **lookup index** once. The index is a Map
that associates each room code with its room record. Then visit the
events in order and look up each code. Figure 4.52 traces both algorithms
on the same list of four events and two rooms.

```js
export function indexRooms(rooms) {
  const byCode = new Map();
  for (const room of rooms) {
    if (byCode.has(room.code)) {
      throw new RangeError(`Duplicate room code: ${room.code}`);
    }
    byCode.set(room.code, room);
  }
  return byCode;
}

export function attachRooms(events, byCode) {
  return events.map(event => ({
    ...event,
    room: byCode.get(event.roomCode) ?? null,
  }));
}
```

The directory must contain one record per room code. Two events can share
a room, as Robotics Night and Web Clinic do. Two directory entries with
the same code make the match ambiguous. A plain `set()` would replace the
earlier entry. Checking `has()` lets the program reject the duplicate
before handing a completed index to the caller. If multiple records really
belong under one key, use groups of records as in Section 13.3. Both the
scan and the Map distinguish `"101"` from `101`. Agree on the code format
and validate it at the data boundary before matching.

Design Studio refers to `ART-201`, which is initially absent. The code
keeps the event and sets its room to `null`. The page can show the event's
title and ask for the missing room information. This resembles a **left
join** in a relational database, where the event list provides the left
side. A report that includes only events with confirmed rooms can instead
filter out rows whose `room` is `null`. That produces the matches of an
**inner join** for this unique directory. [UC Berkeley CS 186 on joins](https://cs186berkeley.net/notes/note2/)
develops these two result shapes using Structured Query Language (SQL).

Let `E` be the number of events and `R` the number of directory
records. Repeated scanning can make up to `E × R` code comparisons.
The indexed version makes one pass over `R` rooms and one pass over
`E` events. It uses space for `R` index entries in addition to the output.
With average constant-time Map operations, that amounts to expected
`O(R + E)` time. JavaScript specifies average sublinear access for
Map, so constant time is an implementation assumption in this estimate.
The workshop's comparison and lookup counts describe different
operations. They are useful for tracing the algorithm, while elapsed
time depends on the runtime and workload. For a single search over a
short directory, `find()` may be sufficient. [MDN Array.find()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/find)
and [MDN Map](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map)
describe the operations used here.

Each joined row is a new object that holds a reference to the room record.
If a name changes in place, that reference reaches the new name. If the
directory adds, removes, or replaces a room or changes a code, rebuild the
index and regenerate the joined rows. A stale lookup can otherwise keep
returning a record that no longer belongs in the current schedule.

---

# 14. Standard built-ins define common data boundaries

The standard library supplies reusable objects and functions. Knowing their
boundaries matters more than memorizing every method.

**Table 4.13 - Built-ins and their boundary questions**

| Facility | Typical work | Boundary question |
|---|---|---|
| `Number` and `Math` | Conversion, rounding, finite checks, numeric operations | Is binary floating-point precision acceptable? |
| `String` | Search, slice, replace, normalize, case conversion | Am I counting UTF-16 code units, code points, or user-perceived characters? |
| `Date` and `Intl` | Instants, formatting, locale-aware display | Which time zone and locale are intended? |
| `JSON` | Exchange text containing objects, arrays, numbers, strings, booleans, and null | Has the parsed structure been validated? |
| `RegExp` | Pattern-based searching and validation | Is the pattern anchored, readable, and safe for untrusted long input? |

State the boundary before choosing a built-in. The same input can be
valid text, a successfully converted value, and a rejected domain
value. For dates or numbers, preserve the original value when the
spelling or exact representation is part of the policy.

## 14.1 Numbers are precise within stated limits

JavaScript `Number` uses the binary64 floating-point representation defined by
the Institute of Electrical and Electronics Engineers (IEEE) 754 standard.
Consequently, some decimal fractions cannot be represented exactly:
`0.1 + 0.2 !== 0.3`. Compare measurements with a documented tolerance and store
money in integer minor units when that matches the domain, and check that
intermediate arithmetic stays within the safe range.

`Number.MAX_SAFE_INTEGER` is 9,007,199,254,740,991, or 2 to the power of 53
minus 1. Some larger integers, including 9,007,199,254,740,992, are still
represented exactly. The problem is that nearby integers are no longer
guaranteed to have distinct representations. In Figure 4.18, the raw value
`"9007199254740993"` and the converted number differ by one. Comparing the
result with `Number.isInteger()` would still say that the rounded value is an
integer. `Number.isSafeInteger()` checks the narrower guarantee the model needs.
If an exact larger integer is required, convert directly from checked text to
`BigInt`. Converting a rounded `Number` to `BigInt` does not restore the lost
digits. Do not mix `Number` and `BigInt` in ordinary arithmetic.

`Math.round()`, `Math.floor()`, and `Math.ceil()` answer different questions.
`Math.random()` is suitable for demonstrations and ordinary sampling, not for
passwords, tokens, or security decisions; secure randomness comes from host
cryptographic APIs introduced with the relevant security boundary.

Choose the representation before conversion. An identifier may be text even
if every character is a digit. A large exact count can use `BigInt`.
A measured quantity may need a floating-point representation with a
tolerance derived from its units. Validate the range where each value
enters the model, and test values at the boundary.

### Follow a ticket price from decimal text to an exact total

Suppose a Campus Hub workshop charges 19.95 Turkish lira per ticket.
One lira contains 100 kuruş, so the same price is 1,995 kuruş.
For three tickets, multiply 1,995 by 3 to get 5,985 kuruş. The
receipt displays 59.85 lira. The amount passes through three forms.
The input is text, the calculation uses an integer in the smallest
unit used by the workshop, and the receipt shows a formatted amount.
Figure 4.34 in the ticket price workshop follows these three forms.

Look first at a different calculation. In JavaScript,
`0.1 + 0.2` produces `0.30000000000000004`. In base ten,
one tenth has a short spelling. In base two, its fractional digits
repeat. A `Number` keeps a finite number of significant binary
digits, so it stores a nearby value. Adding two stored values and
rounding the result to the available representation can give a
different stored value from writing the literal `0.3`.

For a measurement, decide how much error matters in its units.
For example, if two readings of a room's width may differ by a
millimetre, a tolerance measured in metres should reflect that
limit. `Number.EPSILON` is the gap from `1` to the next greater
representable `Number`. Gaps vary with magnitude, so that constant
alone cannot choose an appropriate measurement tolerance.
`(0.1 + 0.2).toFixed(2)` produces the string `"0.30"` for display.
It leaves the underlying calculation unchanged.

The ticket model accepts a positive or zero decimal amount with
one to eight whole digits, followed optionally by a dot and one
or two fractional digits. It trims surrounding whitespace. The
price `0.1` means ten kuruş. The price `0.01` means one kuruş.
The pattern and the padding in this function preserve that
difference.

```js
const pricePattern = /^([0-9]{1,8})(?:\.([0-9]{1,2}))?$/;

function parseMinorUnits(priceText) {
  const match = pricePattern.exec(priceText.trim());
  if (!match) return null;

  const [, whole, fraction = ""] = match;
  return BigInt(whole) * 100n + BigInt(fraction.padEnd(2, "0"));
}
```

The first capture reads `"19"` and the second reads `"95"` from
`"19.95"`. The group beginning with `(?:` makes the dot and fractional
part optional. Inside it, `\.` matches a literal dot. The leading
comma in the destructuring skips the full match. If the fraction
is missing, it starts as an empty string. `padEnd(2, "0")` turns
`"1"` into `"10"` and an empty string into `"00"`. Multiplying
the whole lira by `100n` changes its unit to kuruş. Adding the
fraction gives `1995n`. The `n` suffix marks a `BigInt` literal.
The parser returns `null` for invalid text, so `0n` remains a
valid price and must be checked separately from failure.

The model validates the ticket count as a whole number from 1 to 99.
It converts the checked quantity to `BigInt` before multiplying.
The bounded workshop values would also fit in safe integer
`Number` arithmetic. Using `BigInt` here makes integer units
explicit and shows how to keep larger integral values exact.
An expression such as `1995n * 3` throws a `TypeError` because
both operands in this multiplication must have the same numeric type.

The formatter divides `5985n` by `100n`. Integer division
returns `59n`, and the remainder operator gives `85n`.
Put those parts into the text `"59.85"` and use
`Intl.NumberFormat` with currency `"TRY"`, the code for the Turkish
lira. The formatter can read this decimal string directly in the
course runtime. It supplies the decimal separator and currency label
for the chosen locale. The workshop shows both locales side by side.
When transmitting `BigInt` through JavaScript Object Notation (JSON),
agree on a string field such as `"totalMinor":"5985"` together with the
currency. The standard `JSON.stringify()` call on a bare `BigInt`
throws. The receiver validates the text before converting it back.

Prices with more than two fractional digits are outside this input
contract. Other calculations may need rounding rules. For example,
`100n / 3n` returns `33n` and `100n % 3n` returns `1n`.
Splitting 100 kuruş among three tickets leaves one kuruş to allocate.
If the shares must add up to the original amount, choose a rule for
who receives that remainder and test the result. The chapter's
workshop calculates a quote from local inputs. A deployed system
would compute and verify the official amount on the server.

### Read bytes through explicit views

An `ArrayBuffer` holds bytes. A typed array reads them as a sequence of
elements of a particular numeric type. For example, a `Uint8Array` sees
one unsigned 8-bit value per byte. A `DataView` can interpret two adjacent
bytes as a 16-bit unsigned integer and takes a byte offset and an explicit
byte-order argument. When an application reads a published binary format,
the format decides how many bytes a field occupies and in which order.

The workshop writes the value 258 as a two-byte, most-significant-byte-first
integer, often called big endian. In `view.setUint16(0, 258, false)`,
`0` is the byte offset and `false` selects that order. The byte sequence
is `[1, 2]`, because `1 × 256 + 2 = 258`. A view produced by
`bytes.subarray(0, 1)` shares the first byte with the original buffer.
Writing 0 through that view changes the 16-bit result to 2. The copy
made earlier with `bytes.slice()` still contains `[1, 2]`. Predict
the value if you read the original bytes in the opposite order and
verify it with `view.getUint16(0, true)` before changing them.

## 14.2 Text requires a Unicode model

JavaScript strings are sequences of UTF-16 code units. A visible character may
use more than one code unit, and some user-perceived characters combine several
Unicode code points. Therefore `text.length` is not always the number of symbols
a reader perceives. `[...text]` iterates code points and `Intl.Segmenter` can
segment user-perceived graphemes when the interface requires that meaning.

Normalize only for a stated purpose. Case conversion and sorting can depend on
language: use `localeCompare()` or `Intl.Collator` for user-facing order instead
of assuming code-unit order matches an alphabet.

Decide what the user-facing limit counts. A storage protocol may
measure bytes, a JavaScript string exposes code units, and a person
editing a title usually thinks in visible characters. Test combined
accent marks and emoji sequences in addition to plain Latin letters.
Avoid slicing a displayed string at a boundary that can split a
visible character.

The literal `"\u{1F39F}"` represents one ticket symbol. Its `.length`
is 2 UTF-16 code units, and `[..."\u{1F39F}"].length` is 1 code point.
An extended grapheme can have multiple code points, so a character limit
for visible labels can require segmentation as well.

### Keep the displayed title and prepare a search key

Imagine that a student types `iletişim` to find `İLETİŞİM Atölyesi`.
The original title belongs on the card. A temporary search key can follow a
different rule. The workshop trims leading and trailing whitespace,
normalizes the text to Unicode Normalization Form C (NFC), lowercases it
with the Turkish locale `tr-TR`, and normalizes the result again. It
applies that sequence to both the query and the title.

Normalization handles equivalent sequences. For example, `I\u0307`
represents a capital I followed by a combining dot and NFC can compose
it to `İ`. Casing answers a separate question. Turkish lowercasing maps
`İ` to `i` and `I` to `ı`. The default `toLowerCase()` maps `İ`
to `i\u0307`. The extra combining mark in the resulting key can
prevent a literal substring match with `iletişim`. Keep the original
spelling for display and use the same explicit indexing rule each time
you search.

`includes()` applies literal substring matching. In this lab a period
in a query is a period, and an empty trimmed query shows all records.
Accent-insensitive matching, search across words, and sorting are separate
design choices. For sorting a list of titles, an `Intl.Collator` with
the intended locale gives a comparison function. Its whole-string
comparison does not perform substring searches. Figure 4.24 follows the
search path from the input to the original title on screen.

### Count what a title limit actually measures

A Campus Hub card can show the first three characters of a title.
That requirement sounds precise until the title begins with an
accented letter or an emoji made from several characters. Decide
whether the limit belongs to the interface, the JavaScript string,
or the encoded data. Each gives a different answer to “how long?”

The workshop uses the title below. The escapes let you reproduce the
exact input even when your keyboard gives you a precomposed letter.

```js
const title = "A\u0301\u{1F469}\u200D\u{1F4BB}\u{1F39F}!";
```

Read the groups in Figure 4.58. The first visible letter is A with a
combining acute accent. The next group is the woman technologist
emoji, a sequence of a woman, a zero-width joiner (ZWJ), and a
laptop. A ticket symbol and an exclamation mark complete the title.
The line has four **grapheme clusters**, the units that approximate
the characters a reader perceives.

**Code points.** A code point is a number assigned by Unicode.
Spreading the string into an array visits one code point at a time.
The accent and the joiner each count as one, so `[...title].length`
is **7**. This count is useful when the code needs to inspect the
underlying Unicode sequence.

**Code units.** JavaScript string lengths and slice positions use
16-bit Unicode Transformation Format (UTF-16) code units. Several
of the code points in this title use a pair of code units. The
letter and accent use 2 units together, the technologist uses 5,
the ticket uses 2, and the punctuation uses 1. `title.length`
is **10**. The Hypertext Markup Language (HTML) `maxlength`
attribute also measures code units, so `maxlength="3"`
sets a different limit from a three-grapheme preview. [MDN maxlength](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/maxlength)

**Bytes.** To measure the space used by this text in 8-bit Unicode
Transformation Format (UTF-8), encode it with `TextEncoder`.
The result is a `Uint8Array` with one entry per byte. The four
groups in the figure use 3, 11, 4, and 1 bytes, for a total of
**19**. This counts the encoded title alone. An enclosing JSON
record has its own byte count. [MDN TextEncoder.encode()](https://developer.mozilla.org/en-US/docs/Web/API/TextEncoder/encode)

**Grapheme boundaries.** `Intl.Segmenter` with
`granularity: "grapheme"` produces segments. Collect their
`segment` strings, take as many whole segments as the card
can show, and join them without a separator. The lab compares
this preview with a cut at the same numeric code-unit index.
[Unicode Text Segmentation](https://www.unicode.org/reports/tr29/) ·
[MDN Intl.Segmenter](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/Segmenter)

```js
const segmenter = new Intl.Segmenter(undefined, { granularity: "grapheme" });
const encoder = new TextEncoder();

export function measureTitle(text, limit) {
  if (!Number.isSafeInteger(limit) || limit < 0) {
    throw new RangeError("The preview limit must be a nonnegative safe integer.");
  }
  const clusters = Array.from(segmenter.segment(text), part => part.segment);
  return {
    bytes: encoder.encode(text).length,
    codeUnits: text.length,
    codePoints: [...text].length,
    clusters,
    preview: clusters.slice(0, limit).join(""),
    codeUnitCut: text.slice(0, limit),
  };
}
```

At a limit of three, the whole-cluster preview contains the
accented letter, the technologist, and the ticket. A code-unit
cut consumes the letter and accent, then stops halfway through
the woman code point. The remaining lone surrogate is visible in
the diagnostic JSON string as `\ud83d`. A limit of four in the
decomposed `"Cafe\u0301"` example illustrates a different boundary.
The simple slice keeps the base e and leaves the accent behind.
Taking four clusters keeps the accent attached.

This preview preserves the source title. Keep that original value
for editing and generate a shorter display where needed. If a
storage contract sets a byte limit, measure the encoded data
using that contract. If the form promises a grapheme limit, validate
that measurement wherever the record is accepted. Normalization
may change code-point and byte counts, so apply a documented policy
before measuring when a contract calls for normalized input.

## 14.3 Dates represent instants; presentation uses context

A `Date` stores a time value relative to the Unix epoch. Its display depends on
time-zone and locale decisions. Avoid parsing ambiguous strings such as
`"03/04/2027"`; use a documented interchange form and validate it. Use
`Intl.DateTimeFormat` to present a date for a user.

```js
const formatter = new Intl.DateTimeFormat("en-GB", {
  dateStyle: "long",
  timeZone: "Europe/Istanbul",
});
```

The Temporal application programming interface (API) distinguishes concepts
such as a calendar date, an instant, and a date-time in a particular time zone.
It is not required for this laboratory. Check current support in each intended
runtime before choosing it for a project.

Test one stored instant in two time zones and one local appointment
near a time-zone transition. Ask whether the contract stores an
instant, a date without a time, or a scheduled local time. Check
compatibility for newer date facilities before relying on them across
the course's supported environments.

### Read a timestamp at the boundary and format it at the edge

A record arrives with `2026-12-16T22:30:00Z`. Read the components in
order. The date is 16 December, the time is 22:30, and `Z` marks
Coordinated Universal Time (UTC). A JavaScript `Date` stores a numeric
instant in milliseconds. It can represent that same instant as
22:30 on 16 December in UTC and 01:30 on 17 December in Istanbul.
Figure 4.24 shows the two displays branching from the same value.

The workshop accepts one input shape, `YYYY-MM-DDTHH:mm:ssZ`.
The first check enforces its spelling. The second parses it and
round-trips through `toISOString()` to confirm that the calendar components
were preserved. A plausible-looking date such as
`2026-02-30T22:30:00Z` fails this check even if the runtime rolls it
into March. An offset such as `+03:00` can represent a valid instant
but falls outside this lab's input contract. A date-only deadline or a
recurring meeting at 09:00 local time needs its own representation.
For an appointment entered in a local time zone, clocks that move
seasonally can produce an hour that never occurs or occurs twice. The
scheduling feature must decide how it handles those cases.

Choose a locale for language and presentation and a time zone for the
clock. They are independent inputs to `Intl.DateTimeFormat`. The
workshop uses `formatToParts()` so its test can check the day, hour, and
minute separately. This avoids depending on the punctuation and
spacing choices of the runtime. Figure 4.25 shows a real browser run.

### Explain skipped hours, repeated hours, and elapsed time

Two Campus Hub participants arrive for a partner event in New York.
Both report 01:30 on the same date. The registration system recorded
their arrivals an hour apart. To understand how both reports can be
right, distinguish three pieces of information.

**Local date and time.** This is what the calendar and clock show,
such as 01:30 on 1 November 2026. It can describe what a person typed
before the system has enough information to place the event on a timeline.

**Offset.** A value such as `-04:00` says the local clock is four
hours behind Coordinated Universal Time (UTC). To recover UTC from
the local reading, subtract the offset. Thus 01:30 with `-04:00` is
05:30 UTC, and 01:30 with `-05:00` is 06:30 UTC.

**Named time zone.** `America/New_York` identifies a set of rules
from the Internet Assigned Numbers Authority (IANA) Time Zone
Database. The applicable offset depends on the instant. U.S. daylight
saving time in New York began on 8 March and ended on 1 November
in 2026. Keep the zone name when the requirement depends on local
time, such as “09:00 in New York every Monday.” [IANA Time Zone Database](https://www.iana.org/time-zones) ·
[National Institute of Standards and Technology daylight saving time rules](https://www.nist.gov/pml/time-and-frequency-division/popular-links/daylight-saving-time-dst)

Compare the two transitions in Figure 4.54. In March, 01:59 at
`-05:00` is followed one elapsed minute later by 03:00 at
`-04:00`. The local times from 02:00 through 02:59 are skipped.
An appointment for 02:30 that day falls in a **gap**. In November,
the clock returns from the end of the first 01:00 hour to the start
of another 01:00 hour. An appointment for 01:30 falls in an
**overlap** and can refer to either of two instants.

These are properties of the clock rules in the chosen zone. The lab
begins with explicit UTC timestamps, so each instant is already
known. It uses `Intl.DateTimeFormat` to show the local reading with
its offset. The formatter can print labels such as `GMT-4`, where
GMT stands for Greenwich Mean Time. Subtract the stored millisecond
values to measure elapsed time. Dividing by 60,000 converts
milliseconds to minutes.

```js
import { parseUtcSeconds } from "./schedule-model.js";

export function describeInterval(startText, endText, locale, timeZone) {
  const start = parseUtcSeconds(startText);
  const end = parseUtcSeconds(endText);
  const clock = new Intl.DateTimeFormat(locale, {
    timeZone,
    year: "numeric",
    month: "2-digit",
    day: "2-digit",
    hour: "2-digit",
    minute: "2-digit",
    hourCycle: "h23",
    timeZoneName: "shortOffset",
  });
  return {
    startParts: clock.formatToParts(start),
    endParts: clock.formatToParts(end),
    elapsedMinutes: (end.getTime() - start.getTime()) / 60_000,
  };
}
```

Use calendar rules when the requirement is “the same local time
tomorrow.” In New York, 09:00 on 7 March 2026 is 14:00 UTC.
At 09:00 on 8 March, it is 13:00 UTC. The subtraction yields
23 elapsed hours. Adding a fixed 24-hour duration to the first
instant would instead land at 10:00 on the second date. Preserve
the intended calendar operation or the intended elapsed duration
as part of the feature's contract.

Entering a new appointment reverses the problem. Start with a
local date, local time, and named zone. A gap needs a decision
about moving the appointment or requesting a valid time. An
overlap needs a choice of the earlier or later instant. A
`Date` constructed from local components uses the host's time
zone. It moves a skipped time forward by the gap and chooses
the earlier instant in an overlap. For a Campus Hub form, make
the policy and chosen offset visible. Where your supported
runtimes provide Temporal, `Temporal.ZonedDateTime` can apply
an explicit disambiguation policy, including rejecting either
case so the interface can ask the user. The lab's formatter
works in the forward direction, from a known instant to its
display. [MDN Date](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) ·
[MDN Intl.DateTimeFormat options](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DateTimeFormat/DateTimeFormat) ·
[MDN Temporal.ZonedDateTime](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal/ZonedDateTime)

## 14.4 JSON is text at a trust boundary

JavaScript Object Notation (JSON) resembles object-literal syntax, but JSON is a
text data format. It does not contain functions, comments, `undefined`, symbols,
bigints, maps, sets, or cyclic object graphs.

```js
const text = JSON.stringify({ title: "Robotics night", capacity: 80 });
const data = JSON.parse(text);
```

Parsing proves that the text has valid JSON grammar. It does not prove that
`data.capacity` exists, is a number, or belongs to an authorized user. Validate
the resulting structure before domain logic. Treat `JSON.parse()` as a safer
data parser than `eval()`; never execute untrusted text as JavaScript.

JSON permits integer literals longer than JavaScript can represent safely as
`Number`. If an identifier must preserve all its digits, agree to transmit it
as JSON text in quotes, for example `"9007199254740993"`, and keep it as a
string if there is nothing to calculate. Checking a parsed numeric identifier
cannot reconstruct digits already lost during conversion. The rounded number
in Figure 4.18 demonstrates the same representation problem with `Number()`.

Test malformed text and well-formed text with the wrong shape
separately. If identity depends on an integer that might exceed safe
precision, transport it as a string and validate the spelling before
conversion. A parsed object can enter the domain model only after
its fields have passed the applicable checks.

### Validate a batch before adopting it

Campus Hub receives a list of events with a format version. The application
expects an object with `version: 1` and an `events` array. Each event
needs a non-empty string ID and title, a nonnegative safe integer seat
count, and the UTC timestamp format from Section 14.3. Figure 4.26 shows
the stages between receiving the text and replacing the current list.

The first question concerns the text. `JSON.parse()` either returns a
JavaScript value or throws a `SyntaxError` for malformed JSON. Values such
as `null` and `[]` are valid JSON, and the importer rejects them when it
expects the batch object. The next checks apply the event contract.
`"seats": "4"` and `"seats": 4` both parse. The former produces a string,
and only the latter satisfies the numeric rule. A string ID such as
`"0042"` keeps its leading zeros because Campus Hub uses it as a label.

Some rules involve the entire array. The importer keeps a set of IDs and
rejects an event if its ID already occurs in the batch. It builds a
candidate list locally and returns the list only after every record
passes. The caller can then replace the current list in one assignment.
If the second record fails, a diagnostic such as `events[1].seats`
identifies the field, and the current list remains available. Array
indexes begin at zero, so this path points to the second record.

### Decide what to write back out

`JSON.stringify()` uses rules for each kind of JavaScript value. Try
these two expressions in the Console.

```js
console.log(JSON.stringify({ id: "0042", seats: 0, note: undefined }));
console.log(JSON.stringify([undefined, NaN]));
```

Expect `{"id":"0042","seats":0}` and `[null,null]`. An `undefined`
property in an object is omitted. In an array, `undefined` is serialized
as `null` so the positions are preserved. A non-finite number such as
`NaN` also becomes `null`. A date can serialize as a string. When you
parse it again, the string's meaning comes from the event contract.
Decide which fields to export explicitly so the receiving program can
tell the difference between a missing entry and an explicit value.

### Preserve the difference between omission and clearing

Robotics Night has three seats left and a note that says “Bring a laptop.”
An organiser can send a **partial update**, an object that carries only
the fields they want to change. If the organiser sends `{"seats":0}`,
Campus Hub should show zero seats and keep the laptop note. If they
send `{"note":null}`, it should clear the note and keep the seat count.
The two fields have independent instructions.

**Omitted field.** In `{}`, neither field is present. The application keeps
both current values. A JavaScript property assigned `undefined` also
disappears when its enclosing object is serialized with `JSON.stringify()`.
The receiving side sees an omitted field in that case.

**Explicit clear.** In `{"note":null}`, the field is present and has a
JSON value. This lab's contract stores `null` to mean that no note is
provided. The `seats` field has a different contract and accepts only
nonnegative safe integers. `{"seats":null}` therefore fails validation.

**Explicit value.** In `{"note":"","seats":0}`, both fields are present.
An empty string is a string of length zero. The lab keeps it as an
explicit note value. Zero means no seats remain. Other applications can
choose a stricter rule for blank notes. Write that choice into the
contract and test it. Figure 4.56 shows how the note instruction changes
when the key is absent, present with `null`, or present with a string.

Check presence with `Object.hasOwn(edit, "note")`. The method tests
whether a property belongs to the object, even when its value is
`null` or `undefined`. A condition such as `if (edit.seats)` falls
through on zero. `edit.note ?? current.note` keeps the old note when
the explicit instruction is `null`. Those operations answer different
questions about the value. The edit requires a question about the key.
[MDN Object.hasOwn()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/hasOwn) ·
[MDN JSON.stringify()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON/stringify)

```js
const failure = reason => ({ ok: false, reason });

export function applyEventEdit(current, text) {
  if (typeof text !== "string") return failure("syntax");
  let edit;
  try {
    edit = JSON.parse(text);
  } catch (error) {
    if (!(error instanceof SyntaxError)) throw error;
    return failure("syntax");
  }
  if (edit === null || typeof edit !== "object" || Array.isArray(edit)) {
    return failure("shape");
  }
  if (Object.keys(edit).some(key => key !== "note" && key !== "seats")) {
    return failure("field");
  }

  const seats = Object.hasOwn(edit, "seats") ? edit.seats : current.seats;
  const note = Object.hasOwn(edit, "note") ? edit.note : current.note;
  if (!Number.isSafeInteger(seats) || seats < 0) return failure("seats");
  if (note !== null && typeof note !== "string") return failure("note");

  return { ok: true, event: { ...current, seats, note } };
}
```

The current record has already been validated. The function reads
the incoming text, checks for an object of the expected shape, and
allows only the two editable fields. It calculates candidate values
in local variables before returning a new event. For
`{"note":null,"seats":"0"}`, the note instruction is valid, but the
seat instruction is a string. The function reports the seat error
and the caller keeps the entire current record. A misspelled field
also fails so the organiser can correct it.

The successful result retains the current title and identifier.
The caller replaces its current record only after success. That
separates **validation** from **applying the change**. In the browser
workshop, the current event is a draft held by the page. A server-side
edit later in the course will need to identify the record, check
permissions, and handle concurrent edits before saving it.

## 14.5 Regular expressions describe text patterns

A regular expression can search, split, or validate strings.

```js
const courseCodePattern = /^[A-Z]{3}\d{3}$/;
courseCodePattern.test("CEN402"); // true
```

`^` and `$` anchor the whole input, `[A-Z]` selects one uppercase ASCII letter,
`{3}` repeats the preceding pattern three times, and `\d` matches a digit. A
pattern is not automatically a complete business rule. Keep patterns readable,
test rejection cases, and avoid nested ambiguous repetition that can consume
excessive processing time on hostile input.

Write positive and negative examples before choosing a pattern.
For a short field, test the empty string, the shortest valid spelling,
and a valid prefix followed by unwanted text. Keep range rules in
ordinary JavaScript. A pattern for decimal digits cannot establish
that a converted value remains exact or fits the available seats.

### Capture fields from a room code

Campus Hub uses `EN-203` for building `EN`, floor 2, room `03`.
The following pattern names those three parts. Each name appears between
`?<` and `>` at the start of a capturing group.

```js
const room = /^(?<building>[A-Z]{2})-(?<floor>[0-9])(?<room>[0-9]{2})$/;
const match = room.exec("EN-203");
console.log(match.groups.building, match.groups.floor, match.groups.room);
```

The output is `EN 2 03`. The captured values are strings. The lab
converts the floor to a number and preserves `03` as a room label. It
checks whether the building exists and whether the floor and room fall
within campus limits. `EN-299` follows the same pattern, yet its room
number exceeds the permitted range. Figure 4.28 marks the captured
parts and the checks that follow.

Use `test()` when the caller needs a Boolean. Use `exec()` when the
caller needs the text, capture groups, or match position. An unsuccessful
`exec()` returns `null`, so check for a result before reading its
`groups`. Parentheses can also group alternatives without saving a
capture. For example, `(?:EN|SC)` selects either building abbreviation.
The workshop uses a building set so the campus rules can be read and
tested independently of the code's written form.

### Scan a note and inspect the search position

Room validation uses anchors around the input and leaves out the
multiline flag `m`, which would give those anchors line-based behavior.
A note can contain several room codes among ordinary words. In the
workshop, the scanning pattern uses `\b` at both ends and `g` to
find candidates throughout the note. These boundaries work for the
lab's ASCII room codes and ordinary separators. The caller validates
each candidate before displaying an accepted room. The `index`
reported by each match counts UTF-16 code units from the start of the
input, which connects this example to Section 14.2.

`matchAll()` with a global regular expression gives an iterator over
matches and preserves capture data. The workshop starts each scan with
a fresh expression. If you reuse a global expression with `test()` or
`exec()`, inspect its `lastIndex` before the next call. After
`/EN-203/g` matches `"EN-203"`, the position is 6. A second
`test()` on the same object and input starts there, fails, and resets
the position to 0. The third call succeeds. The sticky flag `y`
requires the match to start at `lastIndex`. A global search can
continue looking farther ahead. Figure 4.29 shows the three successive
results in the browser.

### Replace text with a template or a callback

Campus Hub has a sign that reads `A.1 | A.1 | AB1`. The
organiser wants to revise the two labels written as `A.1`.
Decide first how to find the labels, then decide what to
insert at each match. The two decisions use different
rules.

For an exact label, pass a string as the search argument.
The dot in `"A.1"` is a literal dot, so the match skips
`AB1`. `text.replace("A.1", "West")` changes the
first match. `text.replaceAll("A.1", "West")` changes
both. Each method returns a new string. Retain the original
note and store or display the returned text as appropriate.
Matching substrings is sufficient for this sign because
its labels have known separators. For a structured room
list, use the room field itself when identifying which
record to update.

When the replacement is a string, JavaScript can read it as
a **replacement template**. The sequence `$&` inserts the
whole match. Thus `"[$&]"` puts brackets around each label
and `"$$"` inserts one dollar sign. For a regular
expression, `$1` refers to the first capture and
`$<building>` refers to a named capture called
`building`, when those groups exist. These sequences
belong to the replacement argument. Search rules still
come from the first argument. Figure 4.60 traces one
match through the two replacement paths. [MDN String.replace()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/replace)

Use a **replacement callback** when the new label should
appear exactly as it was entered. JavaScript invokes the
callback for a match and inserts the returned string
directly. If the organiser enters `[$&]` as literal
text, the dollar sign and ampersand both survive. When the
search is a string, the callback receives the matched
substring, its position in the source, and the source
string. Position is a zero-based UTF-16 code-unit offset.
An earlier replacement can lengthen the result, while the
offset still refers to the original text.

```js
export function compareReplacements(text, search, replacement) {
  const offsets = [];
  if (search === "") return { first: text, all: text, literal: text, offsets };

  const first = text.replace(search, replacement);
  const all = text.replaceAll(search, replacement);
  const literal = text.replaceAll(search, (_match, offset) => {
    offsets.push(offset);
    return replacement;
  });
  return { first, all, literal, offsets };
}
```

The sign above has matches at offsets 0 and 6. The
workshop shows three outputs so you can see the effect of
each choice. It deliberately treats a blank search as
“no edit.” JavaScript would otherwise insert a replacement
at every code-unit boundary with `replaceAll("", value)`,
including at the beginning and end. If a search field is
optional, decide how to handle that case before calling
the method. [MDN String.replaceAll()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/replaceAll)

When each label follows a pattern, a regular expression
can collect part of the match for the output. The campus
room example below reads `EN-203` as building `EN`,
floor `2`, room `03`. A callback receives the whole
match first and the capture values next. When the only
values your code uses are the captures, stop the parameter
list there. Keep room `03` as text so its leading zero
survives. The `g` flag lets `replace()` transform
every room code found in the note. If you pass a regular
expression to `replaceAll()`, it must have `g`.

```js
export function formatRoomLabels(note) {
  return note.replace(
    /\b([A-Z]{2})-([0-9])([0-9]{2})\b/g,
    (_match, building, floor, room) => `${building} / ${floor} / ${room}`
  );
}
```

The room formatter changes presentation. It leaves the
actual identifier in the original record. To check
whether a room exists, validate or look up the original
code as in the room directory workshop.

---

# 15. Modules make dependencies explicit

The laboratory already uses `export` and `import`; these words define an
ECMAScript module boundary. A module has its own top-level scope and runs in
strict mode. It exposes only explicitly exported bindings.

```js
// events.js
export function seatsRemaining(event) {
  return Math.max(0, event.capacity - event.registered);
}

// events.test.js
import { seatsRemaining } from "./events.js";
```

The relative specifier begins with `./`, meaning the file is resolved relative
to the importing module. The extension is written explicitly in this course.
Imports are live read-only views of exported bindings; an importing module does
not receive permission to reassign an export.

Figure 4.16 shows a module graph. Arrows mean “imports from.” The test and browser
entry modules can both depend on `events.js`, while the domain module remains
independent of either interface.

<!-- figure:javascript-module-graph -->

In a browser, use `<script type="module" src="events.js"></script>`. Module
scripts are deferred by default and follow cross-origin rules. In Node.js, this
repository's `package.json` declares `"type": "module"`, so `.js` files use the
ECMAScript module system. Chapter 7 develops module architecture, packages,
dependency risk, bundling, and TypeScript; this chapter establishes the language
mechanism needed to understand those tools.

Trace a missing module in dependency order. First prove that the entry
loaded. Then check the specifier relative to the importing file and the
export spelling. Finally check whether evaluation reached the exported
binding before anything tried to read it. Chapter 7 carries this
reasoning into package resolution and build tools.

## 15.1 Strict mode rejects several error-prone behaviors

Modules are always strict. Among other effects, an ordinary function call has
`this === undefined`, assigning an undeclared identifier throws, and some silent
legacy failures become exceptions. Do not rely on accidental globals. The error
is evidence that a declaration or dependency is missing.

Migration to modules can expose code that assumed an implicit global
or a particular top-level receiver. Fix the underlying dependency by
declaring the binding or importing it explicitly. That change also
lets another module test or reuse the calculation without the original
page's environment.

## 15.2 Memory is managed, but reachability still matters

JavaScript automatically reclaims objects that are no longer reachable. A
program cannot demand when garbage collection occurs. Global collections,
closures, event listeners, timers, and caches can keep objects reachable and
therefore retain memory. Release references when an owning feature ends and put
limits on caches. Performance work begins with measurement; do not replace clear
code with speculative micro-optimizations.

Reason from reachability, not a variable falling out of scope alone.
An index may retain a record after a view removes it from an array.
Remove obsolete associations when the data lifecycle requires it.
A weak collection can help associate metadata without keeping a key
alive, and it is unsuitable when you need to enumerate all entries
or rely on deterministic cleanup.

### Cache a derived value while its inputs stay the same

The Robotics Night record contains a capacity of eight and five registrations.
The event card shows three seats remaining. That number is **derived data**.
If the two input fields survive a page update, the card can calculate three
again from them. The two fields are the source of truth for this calculation.

Subtraction is cheap enough to do on every render. Imagine instead that the
card needs to check a large seating plan and count groups of adjacent seats.
If several parts of the page request that result for the same unchanged plan,
it may be worth saving the first result. **Memoization** is a cache for a
calculation. A *miss* means the reader must calculate and store a result. A
*hit* means it can return a result it already has. In Figure 4.48, follow the
record to its saved value and then trace what happens when registration changes.

The lab uses subtraction so the answer can be checked by hand. In
`labs/week-04-state/cache-model.js`, the factory creates a fresh cache for
each reader. Its methods close over that cache and the count of computations.

```js
export function createSeatReader() {
  const cache = new WeakMap();
  let computations = 0;

  return {
    read(event) {
      if (cache.has(event)) return cache.get(event);

      const remaining = Math.max(0, event.capacity - event.registered);
      cache.set(event, remaining);
      computations += 1;
      return remaining;
    },
    invalidate(event) {
      return cache.delete(event);
    },
    get computations() {
      return computations;
    },
  };
}
```

The key here is the event object itself. Two variables can point to that
same object and therefore find the same entry. A spread expression creates
another object, so `{ ...event }` has its own identity even when its fields
and event identifier match. The count advances only on a miss. The
`get computations()` getter lets the interface read the count as a property.
`has(event)` checks whether an entry exists, including when the saved result
is zero. A condition such as `if (cache.get(event))` would treat zero as a miss.

A write such as `event.registered += 1` changes a field of the existing object.
The cache still finds that object and returns three while the current record
has only two seats left. This is a **stale result**. A codebase that updates
records in place needs to invalidate the entry after every relevant edit and
before the next read. `invalidate(event)` removes that specific entry.
In a codebase that replaces records, the next read receives a new object
and misses. Spread copies the outer record. If the calculation depends on
a nested seat plan, the update must also preserve the snapshot contract for
that nested data.

The key must distinguish every input that can change the answer. Suppose
some views exclude accessible seats and others show all available seats.
The same event object would then have two possible results. Keep separate
readers for the two rules, or include the rule in the lookup, for example
by storing a small `Map` of rule-to-result entries for each event object.
Cache lookup costs time and each entry uses memory. Measure repeated reads
of a realistic workload before adopting memoization.

A reachable `Map` retains its keys and supports listing entries. That is
useful when you need to inspect entries or limit their number explicitly.
A `WeakMap` can associate data with an object without the association
alone keeping the key alive. It provides no entry list, `size`, or
`clear()`. The workshop resets by making a new reader. Its counter measures
executions of the calculation and gives no information about garbage
collection. The exercise uses object keys. Modern JavaScript also permits
non-registered symbols as weak keys. A string event identifier belongs in a
`Map` or another string-keyed structure. [MDN WeakMap](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/WeakMap)
and the [ECMAScript keyed collections specification](https://tc39.es/ecma262/multipage/keyed-collections.html#sec-weakmap-objects)
describe the collection operations and key lifetimes.

---

## 15.3 Follow a live import from its owner to the screen

The seat counter on a Campus Hub page starts at two. The page needs the current
count for its display, and a summary module needs it to decide whether the event
is full. If both modules kept independent counters, a reservation could change
one display while the other still reported two. The workshop gives one module,
`seat-pool.js`, responsibility for the count and the rule that prevents it from
falling below zero.

```js
// seat-pool.js
export let remaining = 2;

export function reserveSeat() {
  if (remaining === 0) return false;
  remaining -= 1;
  return true;
}
```

The braces in `import { remaining, reserveSeat } from "./seat-pool.js"` select
two named exports. Each time the page reads `remaining`, it gets the current
value of the exporter's binding. The page calls `reserveSeat()` to ask the owner
to change the count. Assigning `remaining = 10` in the page module raises a
`TypeError` when that statement executes. An import is read-only in the
importing module. If the exported value is a mutable object, its properties
can still be changed unless the owner protects them. Here, the exported value
is a number, and the permitted change is an explicit call.

Now read `const openingCount = remaining` in the page module. At that instant
the right-hand side evaluates to `2`. Later reads of `openingCount` still
produce `2`, even after an imported read produces `1`. This assignment stores
a number. The import itself links a name to a binding. The summary module
also imports `remaining` and reads it every time `readSeatSummary()` runs.
Figure 4.30 in the module workshop follows these three reads after one
reservation.

### Read the dependency graph before running the entry

The browser first encounters the script element in `module-workshop.html`.
The element's `src` is resolved using the document's base address. The
`./seat-pool.js` specifier inside the entry module is resolved using the
entry module's address. If the script lived in an `app/` folder, the same
specifier would look for `seat-pool.js` inside that folder. The browser also
follows the summary module's import of the pool. In this page, both specifiers
resolve to the same module address.

For this graph, the host loads and parses the source, links the requested
names to exports, then evaluates the dependencies before the entry's
top-level code runs. The pool is evaluated once for this module graph,
so the page and summary module read the same count. Reloading the page
creates a new instance of the workshop and starts the count at two again.
Two browser tabs have separate counts. A real reservation system needs
a server to enforce the seat limit across users.

### Choose a module interface and diagnose a broken link

A named import can use a local alias such as
`import { remaining as seatsLeft } from "./seat-pool.js"`. The name on the
left of `as` must match an export. The name on the right is used within the
importing file. A module may also declare one default export. A default
import omits the braces and chooses its own local name. An import such as
`import * as pool from "./seat-pool.js"` puts the exports under a namespace.
Read `pool.remaining` to get the live value. Use named exports here so a
reader can see the page's dependencies at the top of the file.

If the browser cannot find a dependency, open Developer Tools, select
**Network**, and reload the page. Compare the failed request address with the
specifier in the file that imported it. If the network request succeeds but
the console reports that the module does not provide an export, inspect the
names in the import statement and in the exporting file. A successful
response confirms delivery. Linking still requires each requested export.
If an error appears after clicking **Reserve one seat**, the page has
already loaded and run far enough to install its event handler. Start with
the handler and the call it makes.

In a cyclic graph, one module can try to read a binding before the module
that declares it has initialized it. The result can be a `ReferenceError`.
To keep the pool reusable, let the page and summary import the pool. Give
the pool no dependency on either consumer. Chapter 7 develops these ideas
for package specifiers and build tools.

## 15.4 Trace a module cycle and choose an owner

Campus Hub's event plan needs to display three seats left.
The plan owns the capacity of eight, and its summary subtracts
five registrations. A developer imports the summary into the
plan and imports the capacity into the summary. Follow the
arrows in Figure 4.62. The plan depends on the summary, and
the summary depends on the plan. A dependency path that returns
to its starting module is a **cycle**.

### Diagnose the early read

Here are the two files in `labs/week-04-state/module-order/`.
The workshop starts by importing `eager-plan.js`.

```js
// eager-plan.js
import { remaining } from "./eager-summary.js";

export const capacity = 8;
export const plannedSeats = remaining;
```

```js
// eager-summary.js
import { capacity } from "./eager-plan.js";

export const remaining = capacity - 5;
```

The runtime can link the two requested export names. It finds
both `capacity` and `remaining` before executing their
initializers. Evaluation of the plan visits the summary. When
the summary follows the import back to the plan, the plan is
already on the evaluation path. The summary then tries to
evaluate `capacity - 5`. The line that initializes
`capacity` in the plan has yet to run. The attempted read
therefore raises a `ReferenceError`. This is the temporal
dead zone from Section 10.1 applied across a module boundary.

The exact error message can differ between runtimes. Use the
error type and the source line. A successful request for both
files in the Network panel confirms delivery. A `ReferenceError`
here points to an evaluation step that reached a binding too
early. Check the dependency arrows and find the first
top-level read on the path. [MDN JavaScript modules and cyclic imports](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules/Module_graph#cyclic_imports) ·
[ECMAScript cyclic module records](https://tc39.es/ecma262/multipage/ecmascript-language-scripts-and-modules.html#sec-cyclic-module-records)

### Move the read to a call that runs later

The second pair keeps the same two-way dependency.
`deferred-summary.js` wraps the calculation in a function.
Defining the function leaves its body for a later call.

```js
// deferred-summary.js
import { capacity } from "./deferred-plan.js";

export function readRemaining() {
  return capacity - 5;
}
```

```js
// deferred-plan.js
import { readRemaining } from "./deferred-summary.js";

export const capacity = 8;

export function buildPlan() {
  return readRemaining();
}
```

The lab calls `buildPlan()` after importing the plan
successfully. By that point `capacity` holds 8 and
`readRemaining()` returns 3. The important condition is
when the call runs. Calling `readRemaining()` at the top
level of the summary would reach the same uninitialized
binding as the first example.

### Put the shared value in its own module

In the last variant, `capacity.js` owns the number and
imports no consumers. `independent-summary.js` reads a
binding from a dependency that finishes evaluating first.
The summary can compute its export at the top level.

```js
// capacity.js
export const capacity = 8;
```

```js
// independent-summary.js
import { capacity } from "./capacity.js";

export const remaining = capacity - 5;
```

When two consumers need the same input, ask which module
should own it. A plan and a summary can both import a small
module that owns capacity. Its dependency direction tells
a reader where to make the next change. A calculation can
also take the capacity as a parameter if the caller already
owns it.

The browser workshop uses `import()` on demand to run
each example in its own module graph. An import of the
first graph rejects with an evaluation error. The other
two imports can still finish and show their results beside
it. You will work with promise settlement in Chapter 6 and
with dynamic loading as an application design choice in
Chapter 7. [MDN dynamic import](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/import)

---

# 16. Language mastery prepares later browser layers

This chapter covers the language model used throughout the book. The remaining
browser chapters add separate responsibilities.

**Chapter 5** supplies the Document Object Model, browser events, form state, and
accessible rendering. These are host APIs operating on the page.

**Chapter 6** supplies promises, `async`/`await`, the event loop, `fetch`, storage,
cancellation, and resilient loading states. These govern work that completes
over time.

**Chapter 7** develops module architecture, npm dependencies, build tools,
source maps, linting, formatting, and TypeScript. These organize and check larger
programs.

This separation is a teaching dependency, not a claim that production programs
use one feature at a time. A real Campus Hub browser application uses language,
DOM, events, asynchronous APIs, and modules together. Learning each boundary
first makes failures easier to locate later.

Use the language foundation as a dependency for later behavior. First
make a decision reproducible with inputs and expected output. Then
change only the delivery mechanism, using a browser event or an
asynchronous request. If the decision changes when the delivery
mechanism changes, test which data reached the model before rewriting
the rule.

---

# Guided laboratory - Model Campus Hub event availability

## Goal and evidence

Complete `labs/week-04/events.js` so event records can be validated, classified,
filtered, and summarized. Required evidence is a passing test run, the correct
browser summary, a clean Console, and a Git commit containing only the intended
Week 4 changes.

## Step 1 - Run each entry point and name its evidence

Before changing the Campus Hub logic, prove that you can distinguish the four
files introduced in Section 0.6.

1. Run `node labs/starters/week-04/hello.js` from the repository root. Record the
   two terminal lines. Make a separate observation for your editable
   `labs/week-04/hello.js`, which can include additional calculations.
2. Start `npm run serve:week04`, leave that server terminal running, and visit
   `http://localhost:8000/hello-browser.html`. Record the visible heading, the
   two Console messages, and successful Network rows for both
   `hello-browser.html` and `hello-browser.js`.
3. Visit `http://localhost:8000/`. Record the Campus Hub heading, the
   `events.js` request, and the current `#program-output` text.
4. In one sentence per file, explain why deleting that file would break only its
   corresponding path. This is a dependency explanation, not a filename quiz.

## Step 2 - Establish the baseline

From the personal coursework repository root, prove `package.json` is present,
run `npm test`, then run `npm run serve:week04`. Open
`http://localhost:8000/`. Keep the server terminal open and use a second terminal
for tests and Git commands.

## Step 3 - Read the event shape and indexes

Open `labs/week-04/events.js`. For each property, state its type and purpose.
Predict `80 - 62` before executing code. Draw the three-element array with
indexes `0`, `1`, and `2`, then label its `length` as `3`. Open Console and verify
the starter table. Confirm that `events[0].title` is `"Robotics night"` and that
`events[events.length - 1].title` is `"Sustainable gardens"`.

## Step 4 - Trace the language evidence page

Visit `http://localhost:8000/language-evidence.html`. For the loop panel, identify
which output came from `for...of`, counted `for`, `while`, and `do...while`. For
the function panel, identify the direct call, method call, callback invocation,
object return, default parameter, and rest parameter. For the array panel, mark
which results came from mutation and which came from copying operations. Then
open `language-examples.js` and connect each visible property to the exact source
statement that produced it. Run the language-evidence tests before continuing.

## Step 5 - Write one function at a time

Implement `seatsRemaining(event)`, then test it. Add `eventStatus(event)` with the
boundaries `full`, `almost full`, and `open`. Do not write all functions before
collecting evidence; one small failing-to-passing cycle localizes mistakes.

## Step 6 - Transform the collection

Implement `filterEvents(allEvents, category)` and
`summarizeEvents(allEvents)`. Preserve the input array. Before coding, state
whether each operation needs `find`, `filter`, `map`, or a loop and what result
shape it must return. Use names that describe domain meaning rather than
temporary mechanics.

## Step 7 - Validate the boundary

Reject missing or non-numeric capacity and registration values with a useful
`TypeError`. Observe one deliberate failure, read its stack, repair the input,
and rerun the tests.

## Step 8 - Build a keyed index

Implement `groupEventsByCategory(allEvents)`. Return a `Map` whose keys are
category names and whose values are new arrays containing the matching event
objects. Validate that the input is an array. Confirm that adding an event to one
group array does not change the original array's length.

## Step 9 - Build a closure with private state

Implement `createEventRegistry(initialEvents)`. Store events in a private `Map`
inside the factory function and return methods named `add(event)`,
`findByTitle(title)`, and `list()`. Validate each event through the existing
boundary function. Make `list()` return a new array so callers cannot replace the
registry's private collection.

## Step 10 - Compare output with code

Reload the browser. The completed reference result appears in Figure 4.17. Check
all three event titles, status words, and remaining-seat counts. A visual match is
not enough; the automated tests must also pass.

<!-- media:week-04-browser-output -->

## Step 11 - Commit evidence

Run `git status`, review `git diff`, then commit the completed Week 4 files with a
message that describes the behavior, such as `Complete event availability logic`.

Use Table 4.14 as the laboratory completion record. Each row requires observable
evidence rather than a statement that the task was attempted.

**Table 4.14 - Week 4 laboratory completion record**

| Check | Expected evidence |
|---|---|
| Repository root | `package.json` is visible before npm commands |
| Entry-point model | Terminal, minimal browser page, and Campus Hub page produce the predicted evidence |
| Array reasoning | Three values are traced at indexes 0-2 and the last index is identified as `length - 1` |
| Language evidence | Loop, function-call, return-shape, and array-manipulation outputs are connected to tested source statements |
| Automated tests | Normal, boundary, and invalid-input cases pass |
| Browser | Three correct event summaries replace the loading message |
| Console | No uncaught exception or failed module request |
| Data integrity | Filtering and summarizing do not mutate the source array |
| Keyed collection | Category groups and registry lookups use `Map` deliberately |
| Closure boundary | Registry state is reachable only through its returned operations |
| Git | One focused commit records the completed behavior |

---

## Foundations clinic 4 - Trace an inclusive boundary by hand

The three records represent 5, 2, and 0 remaining seats. At threshold 2, predict which cards appear before pressing **Filter events**. `selectEvents` in `model.js` compares each computed value with `>= minimum`, so a record with exactly 2 seats is retained. With threshold 0 all three pass, with threshold 5 only the first passes, and with threshold 6 none do. The array remains in fixture order because `filter` preserves the order of retained elements.

Run `npm run test:clinic` from the repository root and compare the resulting pass with the card display. The test calls the model independently of the browser. A correct screenshot cannot establish that invalid inputs were rejected, and a passing pure-function test cannot establish that event listeners were attached. Both kinds of evidence matter.

Run this checkpoint in the
[Foundations clinic](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall/tree/main/labs/foundations-clinic).
Figure C.1 in the clinic appendix shows the browser evidence.

## Seat-request workshop - Convert, validate, then decide

Three seats are free in the Campus Hub design workshop. A notice on the sign-up
page says “Request one to eight seats.” One student types five. Another types
zero. Both requests receive a negative reply, but for different reasons. A
student asking for five met the input rule and can try another session. A student
asking for zero needs to correct the entry. This workshop keeps those responses
separate, and it never reserves a seat.

### Step 1 - Identify the source, command, and output

In Visual Studio Code, open the course repository folder using **File > Open
Folder**. In the file explorer, check that `package.json` and `labs` appear at
the same level. Choose **Terminal > New Terminal**. Run these commands in that
panel, not in the editor or the browser address bar.

```text
dir package.json
node labs/week-04-seat-check/trace.mjs
```

The first command lists `package.json` without starting a program. If that file
is missing, open the course folder again. The second tells Node.js to start
with the file after `node`. If it reports `MODULE_NOT_FOUND` for the entry file,
verify the folder and checkout before changing any source. The trace prints
eight lines. Here are three from a reference run.

```text
"" -> {"kind":"invalid","reason":"blank"}
" 003 " -> {"kind":"fits","requested":3,"remaining":0}
"4" -> {"kind":"not-enough","requested":4,"shortBy":1}
```

The quotes are added for display by `JSON.stringify()`. The input in the
second line has spaces inside those quotes. `trace.mjs` imports the example
inputs from `cases.js` and the shared functions from `seat-check.js`. Each
row is a separate preview using the same three available seats. The row that
fits does not reduce the availability for the next row.

### Step 2 - Read the decisions in the browser

From the same folder, run `npm run serve:seat-check`. It starts a local file
server, prints `Open http://localhost:8084/`, and keeps running. Leave that
terminal open. Type `http://localhost:8084/` in the browser address bar.
The **Türkçe** link opens the same examples with Turkish explanations. If the
port is in use by another service, run
`node scripts/serve-static.mjs labs/week-04-seat-check 8184` and open
`http://localhost:8184/`.

In Figure 4.18 the middle column shows what `Number(raw)` alone produces.
Follow the rows for blank text, `"1e0"`, and the sixteen-digit integer.
The middle column is evidence about conversion, not about eligibility.
The last column shows what the same function you ran in Node.js decides.
The browser module `render.js` presents the result in the HyperText Markup
Language (HTML) table. It uses browser document operations to show the rows.
The decision module does not access the document, and the terminal app
does not need those operations. Chapter 5 teaches the rendering mechanism.

<!-- media:seat-check-workshop -->

If the page keeps its “Waiting for the JavaScript module…” message, open
the browser's developer tools with **F12** or **Ctrl+Shift+I**. In **Network**,
reload and verify that `render.js`, `cases.js`, and `seat-check.js` loaded.
In **Console**, look for the first error and its file and line. A page
opened from `file:` rather than the local server may not load its modules.
The browser's address will tell you which copy you opened.

### Step 3 - Trace the algorithm, one gate at a time

Read `parseSeatRequest(raw)` in `seat-check.js`. This is the sequence to
write in your trace for each input.

1. Check that `raw` is a string before calling its `trim()` method. Trim
   returns a new string with leading and trailing white space removed. An
   empty result is a missing entry, not a request for zero seats.
2. Test `/^[0-9]+$/` on the trimmed string. The anchors mark the beginning
   and end. `[0-9]` permits one decimal digit from the Basic Latin set, and
   `+` repeats it one or more times. This workshop accepts leading zeroes
   but not a decimal point, sign, exponent, or digits from other scripts.
   That is a field policy, not a claim that those other forms cannot
   represent numbers. A multilingual product can deliberately define and
   test a different normalization policy.
3. Convert the accepted spelling with `Number(text)`. Check
   `Number.isSafeInteger(requested)` before treating it as an exact seat
   count. Then check the inclusive range from one to eight. Writing the
   format, precision, and range checks separately gives each failure a
   useful name. If any check fails, the function returns early.
4. In `previewSeats()`, check the calling contract for `available` and
   then inspect the parser's `ok` property. If the request is valid,
   compare it with availability. The equality case fits because the
   condition uses `<=`. Subtract in the direction that produces a
   nonnegative difference. It is either seats left or seats still needed,
   not both.

This computation has no side effects. Running it twice with the same
inputs returns equivalent results. A real reservation would require the
server to check current availability and record the change as one
consistent operation. This preview sees only its fixed snapshot.

### Step 4 - Change one input and test the boundary

Keep the server running. Open a second terminal with **Terminal > New
Terminal**. From the same course folder run `npm run test:seat-check`.
Look for `tests 7`, `pass 7`, and `fail 0` in the test summary. The tests
include malformed text, out-of-range counts, exact fits, too few seats,
and broken model data. They also compare two different large strings
that produce the same `Number`. The check runs the model, not the browser.

In a practice copy, replace `"2 seats"` with `"2.0"` in `cases.js`.
Predict both columns before saving. Rerun the terminal trace and refresh
the browser. The middle column will now show `2`. The full decision
still rejects the spelling. Restore the original file. Next predict what
`previewSeats("1", 0)` will return. Use the test named “a valid request
can exceed availability without being invalid input” to verify your answer.

For the submission, record the three stages for `" 003 "`, `"9"`, and
`"9007199254740993"`, and include the test summary. A screenshot confirms
what the browser displayed. The tests confirm the branches under the
conditions they exercise. Neither proves that a reservation was made.

**Instructor checkpoint.** Ask students what they would tell the user
for each rejected request. Award credit for separating invalid input,
insufficient availability, and a programming error. The complete
[seat-request workshop](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall/tree/main/labs/week-04-seat-check)
includes the shared model, two browser pages, a terminal trace and tests.

## Trace a loop and build a lookup index

Predict the count before running the program. At the start of each iteration the total includes the values strictly before `i`. Figure 4.19 shows the final failed test as part of the trace. Save this as `loop-trace.mjs` and run `node loop-trace.mjs` from the directory containing that file.

```js
const seats = [2, 0, 5];
let total = 0;
for (let i = 0; i < seats.length; i += 1) {
  total += seats[i];
  console.log(`i=${i} total=${total}`);
}
```

The terminal transcript ends after index 2.

```text
i=0 total=2
i=1 total=2
i=2 total=7
```

<!-- figure:javascript-loop-trace -->

Attach the same values to stable event IDs. Figure 4.20 shows the work of building an index once and reusing it. Save this example separately as `catalog.mjs` and run `node catalog.mjs`.

```js
const events = [
  { id: "studio", seats: 2 },
  { id: "concert", seats: 0 },
  { id: "garden", seats: 5 },
];
const byId = new Map();
for (const event of events) {
  if (byId.has(event.id)) {
    throw new Error(`Duplicate ID: ${event.id}`);
  }
  byId.set(event.id, event);
}
console.log(byId.get("garden")?.seats ?? "missing");
console.log(byId.get("concert")?.seats ?? "missing");
console.log(byId.get("missing")?.seats ?? "missing");
```

Read the output in lookup order. The third line, `missing`, means
the key was absent. The zero on the second line means the record was
present and had zero seats available.

```text
5
0
missing
```

<!-- figure:javascript-index-workflow -->

The index stores references to the records. An update to a record's `seats` property is visible through either path. Replacing an entire record in the array requires updating the index as well. Repeat the ID `studio`. The duplicate guard should raise an error before printing any lookup result. Decide whether your application needs to rebuild the index, update both structures together, or store one authoritative collection.

Return to the greeting page from Section 0.6. Figure 4.21 is a browser
capture after `hello-browser.js` changed the heading. The two terminal
examples above report through `console.log()`. The greeting script uses
the document interface to write a visible result, so the proof appears
in the page itself. Compare the loaded page with the title text in the
saved HTML to find the change.

<!-- media:week-04-hello-browser -->

## State workshop - Trace shared data, iteration, and bytes

Open a terminal in the repository folder containing `package.json`. Run
the following commands one at a time. The test command reports the state
and scheduling cases. The server command prints the address for the workshop. Leave that
terminal open and use the printed address in your browser.

```powershell
npm run test:state-workshop
npm run serve:state-workshop
```

Open `labs/week-04-state/state.js` in your editor. Start with the published
record's room name, `Lab A`. Write down what the four rows should print
after the shallow copy changes its room to `Lab C`. Figure 4.22 draws
the relationships that produce the two shared values and the two separate
ones. Change only the room assigned by the path copy and predict which row
changes. Restore the fixture before rerunning the tests.

<!-- figure:javascript-state-identity -->

In the second panel, trace which event IDs are visited before the first
`yield`. Cross out the IDs that the loop can skip once it has its result.
Look for the final `closed` entry in both traces. In the third panel,
explain why the copied bytes still read `[1, 2]`, the original buffer
now reads `[0, 2]`, and the decoded value is 2. Figure 4.23 is the actual
browser output, with the result of each experiment shown beside the others.

<!-- media:week-04-state-workshop -->

For a second experiment, set the first two events' seats to 0 in
`render.js` and reload. Both traces should visit all three records before
yielding `hall`. One consumer stops at that result and the other asks
for the next item until the producer completes. Both traces still include
`closed`. Write your prediction before each change and record the first
unexpected value if your result differs.

## Schedule workshop - Search a title and show an event time

The schedule page uses the same local server as the state workshop. From
the repository root, run `npm run test:state-workshop` and then
`npm run serve:state-workshop`. If that server is already running, use
its printed address. Open the `/schedule.html` path in the browser. The
calculation lives in `labs/week-04-state/schedule-model.js`, while
`schedule.js` supplies the fixtures and draws the output.

Figure 4.24 traces how the two inputs become visible results. For the
search, write down the title before preparing its key. For the timestamp,
write down the instant before choosing the display zone. Then identify
which of those values remains the same when the presentation changes.

<!-- figure:javascript-schedule-flow -->

Compare your predictions with Figure 4.25. The left panel should return
`İLETİŞİM Atölyesi` for `iletişim`. Try changing the query in
`schedule.js` to `ışık`, save it, and reload the page. Turkish casing
lets that query find `Işık Laboratuvarı`. In the right panel, compare only
the day and hour first. Both labels represent the stored instant, even
though the Istanbul date has moved forward to the 17th.

<!-- media:week-04-schedule-workshop -->

Find the February 30 and missing-zone cases in the test file. Add a case
for April 31 and one with a `+03:00` offset. The first fails the
calendar check. The second fails this lab's shape check. Restore the
page query after experimenting and run the tests again.

## Import workshop - Validate a batch of events

From the repository root, run `npm run test:state-workshop` and
`npm run serve:state-workshop`. Use the printed address and open
`/import.html`. Figure 4.26 follows the data through the importer.
Identify the step at which a candidate list becomes the live list.

<!-- figure:javascript-import-flow -->

Read the three panels from left to right in Figure 4.27. The first
batch leaves the list with IDs `0042` and `garden`. The second fails
while parsing. The third contains well-formed JSON and an invalid second
event. Its first record, `library`, passed the checks before the
failure. Find the two identifiers still shown under the failed batch
and explain why they do not include `library`.

<!-- media:week-04-import-workshop -->

Open `labs/week-04-state/import.js` and change the last batch's
`seats: "4"` to `seats: 4`. Save the file and reload. Predict the
new list before you look at the output. Next, give the two events in
that batch the same ID and check which field the diagnostic names.
Restore the demonstration inputs and run the tests again.

## Room code workshop - Capture fields and trace repeated searches

From the repository root, run `npm run test:state-workshop` and
`npm run serve:state-workshop`. Use the printed address and open
`/rooms.html`. Figure 4.28 follows `EN-203` into the model.
Change the code in the first panel to `EN-299`. Then type
`Room EN-203` and explain which check fails in each case.

<!-- figure:javascript-room-pattern -->

Figure 4.29 shows the initial page. Compare the candidates in the
schedule note with the accepted rooms. Find the reason `EN-299`
appears in the candidate list only. In the third panel, write the
position before and after each test. Open
`labs/week-04-state/room-model.js` and predict what would happen
if the `g` flag were removed from `traceSearchPosition()`.

<!-- media:week-04-room-workshop -->

Run the tests again and find the one that checks all three search
positions. Add an example with the valid boundary room `SC-430`
and one with `SC-431`. Both inputs follow the room code pattern.
Explain which part of the contract distinguishes them.

## Module workshop - Follow the live seat count

From the repository root, run `npm run serve:state-workshop`. Leave the
terminal running. Open the printed address in the browser and change the
path to `/module-workshop.html`. The live import and the opening count
both show `2`. Click **Reserve one seat** once. Figure 4.30 traces the two
reads of the updated binding and the number saved when the page opened.

<!-- figure:javascript-live-import -->

In Figure 4.31, the blue
panel reads the updated count through `readSeatSummary()`, while the
middle panel still shows `2` for `openingCount`.

<!-- media:week-04-module-workshop -->

Predict what a second and third click will show. The second consumes the
last seat. The summary then has `remaining: 0` and `full: true`. The
third is declined, so the count stays at zero. Reload to return to two
seats. Find the action in `labs/week-04-state/module-workshop.js`,
the capacity rule in `seat-pool.js`, and the separate read in
`seat-summary.js`. Run `npm run test:state-workshop` from another
terminal in the repository root. The workshop tests verify the three
reservations and the error on assignment to the imported name.

For a link-time failure, change only the entry module's import from
`remaining` to `available`. Reload and find the error in the Console.
The exporter declares `remaining`, so the loader cannot link
`available` and the entry module never attaches its click handler.
Restore the original name, reload, and verify the initial count before
committing your work.

## Programme tree workshop - Count seats on the way down and back

From the repository root, run `npm run serve:state-workshop`.
Open the printed address and change its path to `/tree-workshop.html`.
Before reading the totals, follow the tree in Figure 4.32 and write
the value returned by each event and then by each group. The arrows
point from a group to the children it calls.

<!-- figure:javascript-programme-tree -->

Compare your calculation with the two runs in Figure 4.33. Both show
five seats and visit all six nodes. The orchestra still appears in the
visit log because the algorithm visited that event and read zero.

<!-- media:week-04-tree-workshop -->

Select **Empty programme**. Both runs visit only Campus Hub and
report zero. Open `labs/week-04-state/programme-tree.js` and change
the Web Clinic's `seats` from 2 to 4. Predict the new total, save
and reload, then compare the visit logs. Both totals become 7
because only one leaf contribution changed. The order stays the same
because the child arrays kept their original order. Restore the
value to 2 and run `npm run test:state-workshop` from a second terminal
in the repository root. One test also builds a chain of 12,001 nodes
and walks it with the explicit stack.

## Ticket price workshop - Read, calculate, then format

From the repository root, run `npm run serve:state-workshop`.
Open the printed address and change the path to `/price-workshop.html`.
Figure 4.34 traces one ticket price through the three steps. Follow the
unit conversion before reading the browser total.

<!-- figure:javascript-price-flow -->

Figure 4.35 shows the initial values. Find the binary floating-point
example, the integer result of the ticket calculation, and the two
display formats. Both formats describe the same 5,985 kuruş.

<!-- media:week-04-price-workshop -->

Set the price to `0.1` and the quantity to `3`. Predict `10n`
for the unit price and `30n` for the total. Change the price to
`0.01` and confirm that the total becomes `3n`. Enter `19,95`
or `1.005` and observe that the page clears the old result and
reports an input error. The workshop uses a fixed dot for input
even when its display uses a comma. Restore `19.95`, then change
the quantity to `0` to test the separate quantity rule. Restore
`3` and run `npm run test:state-workshop` from a second terminal
in the repository root. Find the validation and formatting checks
in `labs/week-04-state/price-model.test.js`.

## Registration ledger workshop - Make and inspect a reservation

From the repository root, run `npm run serve:state-workshop`. Leave
the terminal running. Open the address it prints and change the
path to `/ledger-workshop.html`. With one of four places taken,
predict the getter value before pressing a button. Follow the
public method, private fields, and getter in Figure 4.36.

<!-- figure:javascript-ledger-flow -->

Press **Reserve two seats** once. The getter now returns `1`.
Figure 4.37 shows an empty list from `Object.keys(ledger)`, the
current data with three registrations, and the opening record
with one registration. Compare the two records one field at a time.

<!-- media:week-04-ledger-workshop -->

Press **Reserve two seats** again. The requested quantity is
valid, but one free seat cannot satisfy it. The request is declined
and the current count stays at three. Press **Reserve one seat**
to fill the event. The getter becomes `0`. Reloading makes a new
instance with one initial registration.

Open `labs/week-04-state/registration-ledger.js` and identify
the lines that reject an invalid quantity and a valid request
that exceeds availability. From a second terminal in the repository
root, run `npm run test:state-workshop`. Find the test that checks
the registration count after a declined request. Explain what
would go wrong if the method added the quantity before checking
the available count.

## Event ranking workshop - Order by seats and resolve ties

From the repository root, run `npm run serve:state-workshop`.
Open the printed address and change the path to
`/ranking-workshop.html`. The event IDs appear with their
available seat counts. Before looking at the final two lists,
predict where A and B will appear in each. Figure 4.38 shows
only the tied pair, so you can check the effect of the secondary
key separately from the descending seat order.

<!-- figure:javascript-ranking-tie -->

Figure 4.39 shows the three complete lists. C is first in both
rankings because 10 is the largest seat count. D is last
because it has zero seats. Compare the two middle positions.

<!-- media:week-04-ranking-workshop -->

Press **Reverse input order**. The left list becomes D, A, C, B.
The middle list becomes C, A, B, D because A now precedes B in
the source. The right list already used A before B and still
reads C, A, B, D. Press again to restore the first input.
Open `labs/week-04-state/ranking-model.js` and find the early
return that prevents an identifier from overriding an unequal
seat count. Run `npm run test:state-workshop` from a second
terminal in the repository root. Explain what the comparison
tests check before they look at an entire sorted list.

## Training roster workshop - Match records and choose an order

From the repository root, run `npm run serve:state-workshop`.
Open the address printed in the terminal and change the path to
`/roster-workshop.html`. In Figure 4.40, find the two eligible
participants and the two directional differences before reading
the output.

<!-- figure:javascript-roster-overlap -->

Figure 4.41 shows five registration rows but only four members
of the registration set. Compare the order of the intersection
in the middle panel with the attendance list on the right.
They contain the same two identifiers.

<!-- media:week-04-roster-workshop -->

Click **Record training for S-02**. The pending list now
contains only `S-05`, and `S-02` joins the eligible list.
The unmatched completion stays `S-04`. After the click,
the input sets have equal sizes and the intersection follows
the registration set's order. The attendance list still
uses the explicit registration-order rule. Reload to recover
the initial data. Run `npm run test:state-workshop` from a
second terminal in the repository root. Find the test in
`labs/week-04-state/roster-model.test.js` that checks the
transition from pending to eligible and the test for an empty
training list.

## Preview error workshop - Follow the cause and verify cleanup

From the repository root, run `npm run serve:state-workshop`.
Open the printed address and change the path to
`/preview-workshop.html`. The initial scenario succeeds with
three available seats. Select **Invalid capacity (0)** and
press **Build preview**. Figure 4.42 follows the two error
objects and the cleanup path.

<!-- figure:javascript-preview-cause -->

Figure 4.43 shows the result after the failed request.
Find `PreviewError` and its original `RangeError`.
Read the busy trace and verify that the preview button can
be pressed again.

<!-- media:week-04-preview-workshop -->

Select **Valid capacity (4)** and run the preview again.
The result returns to three available seats and the error
fields clear. The busy trace is `true → false` in both runs.
Open `labs/week-04-state/preview-model.js` and trace the two
catch blocks. From a second terminal in the repository root,
run `npm run test:state-workshop`. Find the test that passes
`null`. The shape error propagates to the test, while the
busy trace still records cleanup.

## Deadline testing workshop - Catch the equality mistake

From the repository root, run `npm run serve:state-workshop`.
Open the printed address and change the path to
`/deadline-workshop.html`. Follow the time axis in Figure 4.44
and predict the three decisions under the published closing
rule. The initial browser view reports three passing cases.

<!-- figure:javascript-deadline-boundary -->

Select **Faulty rule (<=)**. Figure 4.45 shows which row now
fails. Read the expected and observed cells aloud. Confirm
that both neighboring rows still pass.

<!-- media:week-04-deadline-workshop -->

Select **Closes at deadline (<)** to restore the intended
comparison. In a second terminal in the repository root run
`node --test labs/week-04-state/deadline-model.test.js`.
The runner reports the three named boundary cases and the
invalid timestamp test. Open the test source and find where
the timestamp for each row is calculated. The same fixed
deadline lets the cases run again tomorrow with the same
answers.

## Callback binding workshop - Read the same callback after reordering

From the repository root, run `npm run serve:state-workshop`.
Open the printed address and change the path to
`/handler-workshop.html`. The callbacks were created
when Robotics Night was the first event. In Figure 4.46,
trace the three callbacks to their retained bindings
after the setup loops finish.

<!-- figure:javascript-loop-closure -->

At first the `var` panel reads 3 and has no event.
The `let` panel and the identifier panel both show
Robotics Night. Press **Reverse the event array**.
Figure 4.47 shows the same callbacks running after the
list moved. The callback that reads index 0 sees Campus
Orchestra. The one that looks up `robotics` still sees
Robotics Night.

<!-- media:week-04-handler-workshop -->

Press **Run the first callback in each panel** again
to confirm that rerunning them does not recreate the
bindings. Reverse the array again to restore its order.
From a second terminal in the repository root, run
`node --test labs/week-04-state/handler-model.test.js`.
Find the test that removes the captured event. Decide
what the page should say when the callback returns
an identifier but no matching record.

## Seat cache workshop - Check what a second read reuses

From the repository root, run `npm run serve:state-workshop`. Leave that
terminal open. In your browser, open the address the terminal prints and
change its path to `/cache-workshop.html`. Use Figure 4.48 to predict how
the seat reader will respond when an object is edited and when it is replaced.

<!-- figure:javascript-seat-cache -->

1. Read the initial panels. Object 1 holds five registrations out of eight.
   Both counts show 3 and the reader has computed the value once. Select
   **Read again**. The calculation count stays at 1.
2. Select **Register in place**. The record now holds six registrations, with
   the same object identity. Figure 4.49 shows the stale 3 beside the fresh 2.
   The reader's computation count is still 1.
3. Select **Register with a new record**. Object 2 holds seven registrations.
   Its first read is a miss. Both counts show 1 and the calculation count
   becomes 2. The string identifier is still `"robotics"`.
4. Select **Register in place** once more. The record is full, and the
   cached count is still 1. Select **Delete entry and reread**. The reader
   calculates 0 and its computation count becomes 3. Select **Read again**
   to confirm that the next read also returns 0 and leaves the count at 3.
5. In a separate terminal at the repository root, run
   `node --test labs/week-04-state/cache-model.test.js`. The three tests
   check reuse of zero, separate entries for distinct objects, and invalidation
   after mutation. Open the test file and identify the assertion that would
   fail if the reader looked up the entry with a truthiness check.

<!-- media:week-04-cache-workshop -->

In the first test, both reads would still return 0 after a truthiness check,
so checking the returned values alone would miss the defect.
`assert.equal(reader.computations, 1)` would fail because the calculation
would have run twice.

## Room grouping workshop - Follow a name, a reference, and a code

Run `npm run serve:state-workshop` from the repository root and leave
the server running in that terminal. In your browser, open the printed
address and change the path to `/grouping-workshop.html`. The diagram
in Figure 4.50 shows the three selectors after Web Clinic receives a
copy of its room. Start by predicting the counts before the copy.

<!-- figure:javascript-room-grouping -->

1. Read the three panels. The room name panel has **1** group. The
   room object and room code panels each have **2**. Find Robotics
   Night and Web Clinic together in both `ENG-101` groups.
2. Select **Copy the Web Clinic room object**. The room object panel gains
   a third group labeled `ENG-101 · copy`. As Figure 4.51 shows, the
   code panel still puts both engineering events together. All three
   events remain under Lab 1 in the name panel.
3. Select **Restore the shared room object**. The center panel returns
   to two groups. In a second terminal at the repository root, run
   `node --test labs/week-04-state/grouping-model.test.js`.
   Five tests should pass. In the test that reads a copied room, find
   the assertion that explains why a newly constructed object with
   engineering's fields cannot retrieve the original Map group.

<!-- media:week-04-grouping-workshop -->

The assertion expects `byReference.get({ ...engineering })` to return
`undefined`. Each spread expression creates a new object, so this one
matches neither the original room reference nor the copy used to build
the second engineering group. Both events can still be retrieved through
`byCode["ENG-101"]` because the two room objects carry the same code.

## Room lookup workshop - Match codes across two lists

From the repository root run `npm run serve:state-workshop`. Keep the
server running and open its printed address in a browser. Change the
path to `/lookup-workshop.html`. In Figure 4.52 count the directory
records examined for each event. Keep the last event in the result
even though its room cannot be found.

<!-- figure:javascript-room-lookup -->

1. In the initial view, check the four schedule rows, including
   Design Studio. Figure 4.53 shows six scan comparisons, two Map
   entries, and four indexed lookups. Robotics Night and Web Clinic
   both resolve to `ENG-101`.
2. Select **Add ART-201**. Design Studio now has a room. The directory
   has three entries and the scan comparison count rises to seven.
   There are still only four lookups because there are four events.
3. Select **Try a duplicate room code**. Check the message below the
   counts. The duplicate is rejected and all four displayed rows remain.
   Select **Reset the directory** to reproduce Figure 4.53.
4. In a second terminal at the repository root, run
   `node --test labs/week-04-state/lookup-model.test.js`. Five tests
   should pass. Explain why adding the last room increases the scan
   count by one even though all four events are scanned again.

<!-- media:week-04-lookup-workshop -->

Only the search for `ART-201` goes farther. The other three searches
stop at the same matches as before, examining one, two, and one room
respectively. The final search examines three rooms instead of two.
The counts add up to `1 + 2 + 1 + 3 = 7`.

## Clock transition workshop - Compare local readings and elapsed time

From the repository root, run `npm run serve:state-workshop`. Leave
the server terminal open. Open the printed address and set the path
to `/transition-workshop.html`. Figure 4.54 connects local readings
to the UTC timeline. Identify which shift skips an hour and which
one repeats an hour.

<!-- figure:javascript-clock-transition -->

1. Read **Autumn overlap** in the example selector. Figure 4.55 shows
   05:30 and 06:30 UTC. Both local readings are 01:30, with offsets
   `-04:00` and `-05:00`. The elapsed time is 60 minutes.
2. Select **Spring gap**. The local clock goes from 01:59 to 03:00.
   Exactly one minute elapsed. Work out whether any instant in
   that interval could display as 02:30 in New York.
3. Select **09:00 on two calendar dates**. Both readings show 09:00
   on successive dates. Divide the displayed 1,380 minutes by 60
   to get 23 hours.
4. In a second terminal at the repository root, run
   `node --test labs/week-04-state/transition-model.test.js`.
   Five tests should pass. Find the test that formats the same
   pair of instants in two zones. Explain what stayed the same.

<!-- media:week-04-transition-workshop -->

On the spring transition there is no 02:30 in New York, because
the display jumps directly across it. In the two-zone test,
the clock readings change while the elapsed time stays at
60 minutes. The calculation depends on the stored instants.

## Event edit workshop - Keep, clear, or replace a field

At the repository root, run `npm run serve:state-workshop` and
leave it running. Open the printed address in a browser and change
the path to `/edit-workshop.html`. Check Figure 4.56 before applying
an edit. Predict what each proposed note value will do to the
existing text.

<!-- figure:javascript-event-edit -->

1. With **Leave both fields out** selected, choose **Apply edit**.
   The JSON text is `{}`. The current event still shows three
   seats and the laptop note.
2. Select **Clear the note and set zero seats**, then apply it.
   Figure 4.57 shows the original event beside the new one.
   The current note is `null` and the seat count is 0.
3. Select **Set an empty note** and apply it. The note now shows
   `""`. The seat count stays 0 because the input omits `seats`.
4. Choose **Reset the event** to restore the laptop note and
   three seats. Select **Send a seat count as text** and apply
   it. The page reports the seat error and keeps the laptop
   note even though the proposed note was `null`.
5. In a second terminal at the repository root, run
   `node --test labs/week-04-state/edit-model.test.js`.
   Five tests should pass. Explain why a valid clear operation
   can still be rejected as part of an edit.

<!-- media:week-04-edit-workshop -->

The function validates both candidate values before returning a new
event. When the seat value fails, no new event is returned. The
page keeps the same current record and shows the reason. This
lets an organiser correct the whole proposed edit and try again.

## Title length workshop - Count and cut at character boundaries

From the repository root run `npm run serve:state-workshop`.
Keep the server terminal open. Open the printed address and
change its path to `/length-workshop.html`. Use Figure 4.58
to predict the four counts before reading the browser output.

<!-- figure:javascript-title-length -->

1. Read the original title with the preview limit at **3**.
   Figure 4.59 shows 19 UTF-8 bytes, 10 UTF-16 code units,
   7 code points, and 4 grapheme clusters. The grapheme
   preview keeps three whole symbols. The diagnostic JSON
   shows the partial code point from the code-unit cut.
2. Move **Preview limit** to **0**. Both previews become empty.
   The four counts still measure the original title.
3. Choose **Try decomposed café**. The preview limit returns
   to 4. Compare the preview with the diagnostic JSON.
   The first keeps the accent and the second shows `"Cafe"`.
4. Replace the text with precomposed `Café` and keep the
   same limit. The cluster count stays 4. The UTF-8 count
   falls from six to five bytes because the final letter's
   representation changes.
5. In a second terminal at the repository root, run
   `node --test labs/week-04-state/length-model.test.js`.
   Five tests should pass. Find the assertion that checks whether
   the cut string contains a lone surrogate.

<!-- media:week-04-length-workshop -->

The test calls `isWellFormed()` on both previews. For the
initial three-unit cut it returns `false` because the cut
contains just the first half of a surrogate pair. For
the grapheme preview it returns `true`.

## Text replacement workshop - Trace the match and the inserted text

From the repository root, run `npm run serve:state-workshop`
and leave that terminal open. Open the printed address in
a browser and change the path to `/replacement-workshop.html`.
Use Figure 4.60 to predict which outputs will expand `$&`
before you inspect the panels.

<!-- figure:javascript-text-replacement -->

1. Read the original sign and the initial replacement
   `[$&]`. Figure 4.61 shows brackets around the first
   `A.1`, brackets around both `A.1` labels, and two literal
   copies of `[$&]`. Read the two match offsets, 0 and 6.
2. Change **Replacement text** to `West`. All three
   results now use the same replacement wording. The
   first result still changes only one occurrence.
3. Clear **Search text**. All three outputs return to the
   original sign. Now type `AB1`. Only the last label
   changes. The original sign remains above the panels.
4. Read the room example in the right panel. Walk through
   the captures for `SC-114` and explain why the last
   segment of `EN / 2 / 03` retains its zero. In a second
   terminal at the repository root, run
   `node --test labs/week-04-state/replacement-model.test.js`.
   Five tests should pass.

<!-- media:week-04-replacement-workshop -->

The groups for `SC-114` are `SC`, `1`, and `14`.
For `EN-203`, the third group is the string `"03"`.
The callback inserts that string directly. It never
converts it to the number 3.

## Module order workshop - Find the read that runs too early

Run `npm run serve:state-workshop` from the repository root.
Keep the terminal open and open its printed address in a browser.
Set the path to `/module-order-workshop.html`. In Figure 4.62,
follow each arrow from the importer to its dependency.

<!-- figure:javascript-module-order -->

1. Predict which examples will produce a seat count.
   Click **Run the three module examples**. Figure 4.63 shows
   a `ReferenceError` in the first panel and 3 seats in each
   of the other two.
2. Open `eager-plan.js` and `eager-summary.js` under
   `labs/week-04-state/module-order/`. Locate the
   initializer that reads `capacity` before the plan
   initializes it. Compare it with the function body in
   `deferred-summary.js`.
3. Open `independent-summary.js` and `capacity.js`.
   Trace the single arrow and explain why the top-level
   subtraction works there.
4. In a second terminal at the repository root, run
   `node --test labs/week-04-state/module-order.test.js`.
   Three tests should pass. Identify the assertion that
   distinguishes an expected runtime error from a seat count.

<!-- media:week-04-module-order-workshop -->

The first test checks that importing the eager plan
rejects with `ReferenceError`. The deferred test waits
for module evaluation before calling `buildPlan()`.
The last test reads the computed export directly because
the capacity provider can evaluate before the summary.

# Exercises

## Foundation

### Exercise 1 - Values and types

State the type and value produced by `typeof 42`, `typeof "42"`, `typeof null`,
`Array.isArray([])`, and `typeof (() => 1)`.

### Exercise 2 - Binding or object change

Explain which operation fails and why: `const event = { capacity: 80 };`, then
`event.capacity = 90;`, then `event = { capacity: 100 };`.

### Exercise 3 - Strict comparison

Predict `0 === false`, `0 == false`, `"" || "Untitled"`, and
`"" ?? "Untitled"`. Explain the conversion or short-circuit rule.

### Exercise 4 - Trace a branch

For remaining-seat values `0`, `8`, and `18`, trace the `eventStatus` branch and
give the returned status.

## Application

### Exercise 5 - Write a total function

Write `occupancyPercent(event)` that returns a rounded percentage and rejects a
non-positive capacity. Explain the chosen error.

### Exercise 6 - Array pipeline

From the laboratory data, produce titles of featured events with more than 15
remaining seats. Do not mutate the source array.

### Exercise 7 - Scope diagnosis

Explain why a `const remaining` declared inside a function cannot be read after
the function returns. Show how returning it repairs the data flow.

### Exercise 8 - Identity diagnosis

Two bindings refer to the same event object. A change through one appears through
the other. Explain why and show a shallow-copy update.

## Challenge

### Exercise 9 - Boundary table

Design cases for `eventStatus`: ordinary open, exactly 10 seats, one seat, zero
seats, over-registration, and invalid numeric data. State the expected result.

### Exercise 10 - Debug a failing calculation

The Console shows `"8062"` after adding capacity and registrations obtained from
form fields. Diagnose the result and repair the calculation without relying on
implicit coercion.

### Exercise 11 - Choose loop or transformation

Choose between a loop, `filter()`, `map()`, and `find()` for four tasks: logging
every title, selecting technology events, constructing summary objects, and
locating the first full event. Explain each choice.

### Exercise 12 - Test quality

Critique a test that only calls `seatsRemaining()` with one ordinary valid event.
Propose a compact set that provides stronger evidence.

### Exercise 13 - Prove the environment before debugging code

A student says “JavaScript is broken.” Their terminal prompt shows
`C:\Users\Student>`, `dir package.json` reports that the file is absent, and
`npm run serve:week04` reports `ENOENT`. Explain what the evidence proves, what it
does not prove, and give the next three commands or actions in order.

### Exercise 14 - Separate source, command, and output

Classify each item as source code, a shell command, or runtime output:
`console.log(2 + 3);`, `node labs/week-04/hello.js`, and `5`. Explain why typing
the output line back into the shell is a category mistake.

### Exercise 15 - Trace browser script loading

The HTML page appears, but the Console has no greeting. Network shows the HTML
request with status 200 and `hello-brower.js` with status 404. Identify the most
likely defect, the exact evidence that supports the diagnosis, and the repair.

### Exercise 16 - Trace a closure

Call `createRegistrationCounter(5)` twice, producing `first` and `second`. Predict
the results of `first()`, `first()`, and `second()`. Explain which bindings each
returned function retains.

### Exercise 17 - Diagnose the temporal dead zone

Explain why `console.log(category); const category = "arts";` throws rather than
printing `undefined`. Contrast the behavior with legacy `var` without recommending
`var` for new code.

### Exercise 18 - Preserve a method receiver

An object method uses `this.title`. Explain why assigning the method to a new
variable and calling that variable fails in a module. Show two repairs: one using
an explicit parameter and one using `bind()`.

### Exercise 19 - Follow a prototype lookup

An object owns no `describe` property, but its prototype does. Trace the lookup.
Then add an own `describe` property and explain which function is called.

### Exercise 20 - Choose Array, Object, Map, or Set

Choose a collection for an ordered event schedule, one event record, a lookup by
event object identity, and unique category names. Defend each decision from the
required operations.

### Exercise 21 - Validate a JSON boundary

`JSON.parse('{"capacity":"80"}')` succeeds. Explain why this does not make the
capacity valid for arithmetic and write the next validation steps.

### Exercise 22 - Reason about Unicode length

Explain why a string's `.length` may differ from the number of symbols perceived
by a reader. State when code-unit length, code-point iteration, and grapheme
segmentation are appropriate.

### Exercise 23 - Draw a module graph

Draw arrows for `index.js` importing `events.js`, and `events.test.js` importing
the same module. Explain why `events.js` should not import either interface file.

### Exercise 24 - Repair accidental sorting mutation

A function calls `events.sort(compare)` and a later test observes a different
source order. Repair the function and explain the identity difference between
`sort()` and `toSorted()`.

### Exercise 25 - Place the concept in the right chapter

Classify each topic as core language in this chapter, DOM/event work in Chapter
5, asynchronous API work in Chapter 6, or module/tooling architecture in Chapter
7: closure, `querySelector`, `fetch`, prototype, `addEventListener`, npm package
selection, promise rejection, and TypeScript narrowing.

### Exercise 26 - Explain the four-file architecture

For `hello.js`, `hello-browser.html`, `hello-browser.js`, and `index.html`, state
the execution host, the action that starts it, its observable output, and its
direct JavaScript dependency. Then explain why `hello-browser.html` and
`index.html` are not redundant pages.

### Exercise 27 - Trace array indexes precisely

For `const values = [12, 18, 25];`, give `values.length`, the first index, the
last valid index, `values[1]`, and `values[3]`. Write a counted loop that visits
exactly the three existing values and explain why `<= values.length` is wrong.

### Exercise 28 - Choose mutation or copying deliberately

An instructor must display events in title order without changing the order
stored in `events`. Choose between `sort()` and `toSorted()`, write the operation,
and explain which array identity each observer sees. Then explain whether nested
event objects were cloned.

### Exercise 29 - Distinguish a hole from stored `undefined`

Compare `["a", , "c"]` and `["a", undefined, "c"]`. Predict the value of index
`1`, the result of `1 in array`, and the behavior expected from `map()` at that
index. Explain why ordinary course data should remain dense.

### Exercise 30 - Read one array pipeline as data flow

Given three events, two of which are featured, trace
`events.filter((event) => event.featured).map((event) => event.title)`. State the
element type and maximum length after each stage, whether either stage changes
the source array, and why the result objects would still be shared if the second
callback returned event objects instead of titles.

### Exercise 31 - Select and trace every basic loop form

Choose among `for...of`, counted `for`, `while`, and `do...while` for these
requirements: visit every event value; print each event with its index; retry
while a condition remains false; and perform one attempt before testing. For
each choice, name the state, condition, progress step, and exit argument.

### Exercise 32 - Diagnose an infinite and an off-by-one loop

Explain both defects in `for (let index = 0; index <= events.length; index -= 1)`.
Write the corrected header and state the first invalid array access produced by
the comparison defect if the update defect were repaired separately.

### Exercise 33 - Explain `var` without recommending it

Predict the output and scope of `var status` declared inside an `if` block within
a function. Then compare reading `var status`, `let status`, and `const status`
before their declaration lines. Explain why “hoisting moves the line” is only a
mental model.

### Exercise 34 - Design input and return contracts

Write `eventMetrics(event, precision = 0)` so it returns one object containing
`remaining` and `percentFull`. Validate the event and precision. Show calls with
the default and an explicit precision, then destructure the returned object.
Explain why two separate return statements cannot return two values from one call.

### Exercise 35 - Classify function call forms

Classify each as direct, method, constructor, callback, indirect, bound,
recursive, or immediately invoked: `fn(x)`, `obj.fn(x)`, `new Model(x)`,
`items.map(fn)`, `fn.call(obj, x)`, `fn.bind(obj)`, a call to `walk()` inside
`walk()`, and `(function () {})()`. State which forms establish `this` from a
receiver or explicit binding.

### Exercise 36 - Manipulate an array under two identity contracts

Starting with `const categories = ["technology", "arts", "community"]`, replace
`"arts"` with `"culture"` first by mutating the existing array and then by
creating a new array. Add and remove an end value, locate `"community"`, and
produce an alphabetic copy. State the source identity and return value after
each operation.

---

### Exercise 37 - Follow the request through all three stages

With three seats available, predict the middle and last columns for
`""`, `"0"`, `" 003 "`, and `"4"`. Name the first check that rejects
each invalid result. What exact field should a caller read from the result
for `"4"`?

### Exercise 38 - Detect an integer that already lost precision

A developer starts with `Number("9007199254740993")` and converts the
result to `BigInt` because the record number must preserve every digit.
Explain why the resulting value is wrong. Give a representation for the
identifier in the program and in a JSON message.

### Exercise 39 - Design tests for a different policy

Campus Hub decides that `"003"` should be rejected but `"3"` should
still be accepted. Where would you enforce the rule? Identify one changed
test and two tests that should keep their original results. Explain whether
the meaning of “no seats available” changes.

### Exercise 40 - Trace the invariant

For `[2, 0, 5]`, state what the total means at the start of each iteration and identify the final failed test.

### Exercise 41 - Keep an index current

Replace an event record with a new object in the array. What does a previously built Map contain? Decide how to keep the lookup correct.

### Exercise 42 - Explain a sort tie

Two events have the same remaining seats. What should a numerical comparator return? How would you make the final order independent of the input order?

### Exercise 43 - Repair a weak boundary test

A test supplies 3 available seats and a threshold of 2. It still passes after `>=` is replaced by `>`. Which additional case detects the defect?

### Exercise 44 - Isolate a proposed room change

Two reviewers start from the same event. One plans to change the room name
while keeping the other fields as they are. Which objects need to be new?
How would you test that the published room remains unchanged?

### Exercise 45 - Interpret a descriptor

The workshop's scratch example prints `true 2`, then `id`. Why can the
own property `revision` be read even though it is absent from the list?
Predict what `Reflect.ownKeys(record)` will return.

### Exercise 46 - Predict demand and cleanup

In the generator workshop, change all three seat counts to zero. Predict
the result and trace in both panels. Then restore the original counts and
explain why the first-result trace skips `hall` but still ends with `closed`.

### Exercise 47 - Decode the same bytes in two orders

Predict the unsigned 16-bit values of `[1, 2]` in big-endian and
little-endian order. Explain what changes after writing zero through
`bytes.subarray(0, 1)`, and why the earlier slice is unaffected.

### Exercise 48 - Find a Turkish title without changing it

Predict the result of searching for `ışık` in the workshop's records.
Explain why casing with `tr-TR` matters and why the returned title
still starts with a capital letter.

### Exercise 49 - Separate timestamp format from calendar validity

Classify `2026-04-31T10:00:00Z` and `2026-04-30T13:00:00+03:00`
at the lab's date boundary. Which check rejects each input, and why?

### Exercise 50 - Compare one instant across two clocks

For `2026-12-16T22:30:00Z`, predict the day, hour, and minute in UTC
and Istanbul. Which value would you use to compare two events in time?

### Exercise 51 - Trace an import failure to its phase

Compare `{"version":1,"events":[}` and `{"version":1,"events":{}}`.
Which check fails for each input, and what path does the lab show?

### Exercise 52 - Predict the list after a failed batch

The current list contains `0042` and `garden`. In the next batch, the
first event with ID `library` is valid and the second repeats that ID.
Give the error location and the list displayed after the attempt.

### Exercise 53 - Preserve meaning at export

Predict the JSON text for `{ id: "0042", seats: 0, note: undefined }`.
Why should a receiving program preserve the ID as a string?

### Exercise 54 - Read named captures and preserve a label

Given `SC-105`, predict the names and values of the three captures.
Which captured value should remain a string when displayed, and why?

### Exercise 55 - Compare a candidate with an accepted room

The note contains `EN-203 / XY-105 / SC-299`. Which items appear
in the search results? Which are accepted after applying the
campus rules?

### Exercise 56 - Trace a repeated global test

The same `/EN-203/g` object is tested three times against
`"EN-203"`. Predict each Boolean result and the value of
`lastIndex` after each call.

### Exercise 57 - Separate a saved value from a live import

Open the module workshop on a fresh page. Predict the live count, the opening
count, and the summary object after one reservation. Explain which expression
is evaluated once and which name follows changes in another module.

### Exercise 58 - Repair a missing named export

The browser receives `seat-pool.js` successfully, but the Console reports
that it does not provide an export named `available`. Repair the import so
that the entry module can use `available` as its local name. Which stage
failed, and which evidence tells you the file path worked?

### Exercise 59 - Trace the call stack

During the visit to Web Clinic in the campus programme, which
`countSeats` calls are active? Give the Engineering subtotal before
the Web Clinic returns and after Engineering has added its result.

### Exercise 60 - Change the explicit stack's order

Suppose the iterative function starts at child index 0 and pushes
children in increasing index order. Which root child is visited first
and why? Will the total still be five for the workshop tree?

### Exercise 61 - Choose a traversal for deep input

A valid programme might contain several thousand nested groups.
Which implementation would you use, and which input property must
still be checked if groups can refer back to other groups?

### Exercise 62 - Track the units

Calculate the unit and total in kuruş for four tickets priced at
`"2.5"` lira each. Explain which direction the parser pads the
fraction and what the two digits represent.

### Exercise 63 - Allocate a remainder

Divide 100 kuruş among three people. Predict the quotient and
remainder using `BigInt`. Give a deterministic rule that accounts
for all 100 kuruş.

### Exercise 64 - Move the quote between programs

Give a JSON record for a 5,985 kuruş quote in Turkish lira.
Explain how the receiver gets an exact integer back, and which
representation it uses to display the amount.

### Exercise 65 - Trace the invariant

A ledger starts with capacity four and one registration. Predict
the result and the remaining count after successive requests for
2, 2, and 1 seats. Explain which request does not change the state.

### Exercise 66 - Repair a detached method call

A callback runs after `const reserve = ledger.reserve`. Invoking
`reserve(1)` raises an error. Explain why and show two ways to
retain the receiver when passing an action to the callback.

### Exercise 67 - Export data from an instance

`Object.keys(ledger)` prints `[]`. Write the expression that
produces a plain record for serialization. Can assigning to
the record's `registered` property change the ledger?

### Exercise 68 - Predict two rankings

Take input B, C, A, D with seat counts 2, 10, 2, 0. Give the
result of sorting by seats descending and the result when event
identifier is the secondary key. Explain the two middle positions.

### Exercise 69 - Catch a broken comparison

A colleague passes `(a, b) => a.remaining > b.remaining` to
`toSorted()`. What does it return for C, B and for B, C?
Explain which comparator rule fails. Write a numeric comparator
that places larger seat counts first.

### Exercise 70 - Preserve an observer's source order

Two views share `const source = events`. One needs a ranked
list and the other shows original arrival order. Choose
`sort()` or `toSorted()` for the first view. Explain what
would happen to both views if the ranked view then edited an
event object in its returned array.

### Exercise 71 - Reconcile both directions

For registrations `S-02, S-01, S-02, S-03` and completions
`S-01, S-04`, give the unique registration set, both
differences, and the intersection. Which result belongs in
the training reminder list?

### Exercise 72 - Keep the display in registration order

Registrations are inserted as `S-03, S-01, S-02`, and
completions as `S-01, S-03`. Predict the iteration order
of the intersection and give a JavaScript expression that
returns its members in registration order.

### Exercise 73 - Choose the correct membership key

Two rows have the object values `{ id: "S-02" }` and
`{ id: "S-02" }`. Each literal creates a different object.
What is the size of a set containing both objects? How would
you count the number of distinct participants?

### Exercise 74 - Explain both names

The preview receives capacity 0. What error does the ledger
throw, what error does `preparePreview()` throw, and how
can the caller find the original message?

### Exercise 75 - Trace an unexpected exception

Predict the outcome of calling `attemptPreview(null, setBusy)`.
Does it return an `ok: false` record? In what order is the
callback called?

### Exercise 76 - Preserve a pending result

A colleague adds `return false` after `setBusy(false)` in the
`finally` block. What would the caller receive after a
successful preview and why? Write the version that preserves
the successful result.

### Exercise 77 - Classify the three instants

The published policy excludes the deadline itself. Predict
the results for `now = deadline - 1`, `now = deadline`,
and `now = deadline + 1`. Identify the case that detects a
mistaken `<=`.

### Exercise 78 - Stabilize a time-dependent test

A test calls `canRegisterAt(Date.now(), deadline)` and expects
`true`. It passes in the morning and fails once registration
closes. Rewrite the call to test the open side without
depending on the computer's clock.

### Exercise 79 - Distinguish refusal from invalid input

Choose one pair of arguments that gives `false` and another
that raises `RangeError`. Explain why these results call for
different responses at the interface.

### Exercise 80 - Trace a shared loop binding

A function uses `for (var index = 0; index < 3; index += 1)`
and stores `() => index` in each iteration. Predict
the result of calling all three functions after the
loop. Explain how many bindings those functions read.

### Exercise 81 - Separate a position from an identifier

The first event is `robotics` and the last is `music`.
The page stores one callback with index 0 and one
with the identifier `robotics`. What does each select
after an in-place reversal? What does the identifier
callback return if Robotics Night is removed?

### Exercise 82 - Find the declaration that matters

Compare `for (let i = 0; i < 3; i += 1)` with
`let i; for (i = 0; i < 3; i += 1)`. Both loop
bodies store `() => i`. Give the results after each
loop and explain why they differ.

### Exercise 83 - Count reads and computations

Start with a new reader and `const event = { capacity: 8, registered: 5 }`.
Read it twice, assign `event.registered = 6`, read it once, invalidate
the entry, then read it twice. List the five returned values. After each read,
record `reader.computations` and say whether the reader hit or missed.

### Exercise 84 - Track identity across an update

Read `event` once with eight seats and five registrations. Then set
`const next = { ...event, registered: 6 }` and read `next` twice.
What does the reader return for each call? Read `event` again. Which result
will the original key yield, and why might a callback still display it?

### Exercise 85 - Choose a complete cache key

Suppose `countSeats(event, includeReserved)` uses a Boolean flag to include
seats held in reserve. A developer caches the result by event object alone.
Describe a sequence that exposes the problem and redesign the lookup.
Explain which updates must invalidate results if records are edited in place.

### Exercise 86 - Predict the keys that survive conversion

Group `[1, "1", 2]` with a selector that returns each item unchanged.
Write the two bucket lists for `Object.groupBy()` and `Map.groupBy()`.
Explain why the total number of items is the same.

### Exercise 87 - Rebuild after an event moves

Group three events by room code as in the workshop. Then update
Web Clinic's `room` property in place to the science room.
What is stored in the old engineering bucket? What should be stored
in the engineering and science buckets after rebuilding?

### Exercise 88 - Turn buckets into a summary

Suppose the workshop events carry `registered` values 5, 7, and 4 in
input order. Group by room code. Write a function that returns one
record per room with its code, event count, and total registrations.
Give the two output records. State what your function produces for
an empty schedule.

### Exercise 89 - Keep the original event order

The event codes are `ENG-101`, `SCI-101`, `ENG-101`, and `ART-201`
in that order. The directory lists only `ENG-101` and `SCI-101`.
Write the expected room match for each event and say which rows remain
after filtering to confirmed rooms.

### Exercise 90 - Diagnose two different duplicates

Two events refer to `ENG-101`. The directory also contains two room
records with that code. Which repetition is valid? Explain what
`find()` returns and what a Map built with unconditional `set()`
stores. Choose a rule for constructing a reliable index.

### Exercise 91 - Estimate the work before measuring

Suppose 30 events all reference a room missing from a directory of
12 distinct rooms. Count the scan comparisons and the Map build
entries and lookups. Then explain why the comparison counts alone
cannot establish how fast either version runs.

### Exercise 92 - Distinguish two identical clock readings

On 1 November 2026 in New York, one arrival is stored as
`05:30Z` and a second as `06:30Z`. Both display 01:30.
Identify the offset for each, decide which arrival came first,
and calculate the difference in elapsed minutes.

### Exercise 93 - Choose the meaning of tomorrow

An event starts at 09:00 in New York on 7 March 2026.
Give the UTC time of the same local reading on 8 March.
If a job should instead run exactly 24 hours after the first
event, what local time should it show?

### Exercise 94 - Specify a form policy for a gap

A student enters 02:30 on 8 March 2026 for a New York event.
Describe the result if the form rejects nonexistent times.
Compare it with a policy that moves the appointment forward
by the one-hour gap. State what the form should show after
applying each policy.

### Exercise 95 - Predict three edits in sequence

Start with three seats and the note `"Bring a laptop."`.
Apply `{"seats":0}`, then `{"note":null}`, then `{"note":""}`.
State both field values after each edit. Explain why the seat
count stays at zero in the last two steps.

### Exercise 96 - Catch two mistakes in a default

A developer computes `edit.seats || current.seats` and
`edit.note ?? current.note`. The current event has three seats
and a laptop note. What does this code produce for
`{"seats":0,"note":null}`? Rewrite both selections so that
present fields keep their values.

### Exercise 97 - Trace a value across the wire

Run `JSON.stringify({note: undefined, seats: 0})` and
`JSON.stringify({note: null, seats: 0})`. Give the two texts
and describe their effect on the original event. Then explain
what happens if the receiving code is given the literal text
`{"note":undefined}`.

### Exercise 98 - Count an accent without guessing

Compare `"Caf\u00E9"` with `"Cafe\u0301"`. For each
string, give the number of UTF-8 bytes, UTF-16 code units,
Unicode code points, and grapheme clusters. Explain why the
two labels can look the same despite different counts.

### Exercise 99 - Trace the third code unit

In the workshop title, what are its first three UTF-16 code
units? Why does `slice(0, 3)` produce a lone surrogate?
Name the three graphemes selected by a three-grapheme cut.

### Exercise 100 - Specify two limits for one title

A card has a three-grapheme preview. A storage service
accepts at most 12 UTF-8 bytes of title text. Would the
workshop's first three graphemes fit under that byte limit
if a separate field stored that preview? Explain how you
would enforce each rule.

### Exercise 101 - Predict first, all, and literal replacements

Start with `"A.1 | A.1 | AB1"`, search for `"A.1"`,
and use `"[$&]"` as the replacement value. Give the
outputs of `replace()` with a string, `replaceAll()`
with a string, and `replaceAll()` with a callback that
returns the value. Explain why `AB1` remains unchanged.

### Exercise 102 - Read a callback's input position

A callback in `"AB1 | A.1 | A.1".replaceAll("A.1", callback)`
returns each match position as a string. Predict the two
positions and the final output. Explain whether the
first replacement affects the position passed for the second.

### Exercise 103 - Preserve the room field in a formatter

Predict `formatRoomLabels("EN-203 then SC-114")`. Why
does using `Number(room)` in the callback change the
first result? What happens if you use `replaceAll()`
with the same pattern after removing `g`?

### Exercise 104 - Find the first invalid read

Start at `eager-plan.js`. Name the import it follows,
then name the binding the dependency tries to read.
Explain why finding that export during linking leaves
the evaluation error possible.

### Exercise 105 - Check when a deferred calculation executes

The deferred graph returns 3 when the page calls
`buildPlan()` after import. Suppose `deferred-summary.js`
also adds `export const early = readRemaining();` at the
top level. What happens when the page imports the deferred
plan? Explain the timing.

### Exercise 106 - Draw ownership arrows

A page and its summary both need capacity. Draw both
modules' imports when `capacity.js` owns that value.
Then describe an alternative in which the summary
receives capacity as a function argument.

# Worked answers

## Answer 1

The results are `"number"`, `"string"`, `"object"`, `true`, and `"function"`.
The `null` result is a historical `typeof` behavior, not evidence that null has
ordinary object properties. `Array.isArray()` is the intentional array check.

## Answer 2

Changing `event.capacity` succeeds because the object is mutable. Assigning a
new object to `event` fails because `const` prevents rebinding. The misconception
is that `const` recursively freezes the value; it protects the binding.

## Answer 3

`0 === false` is false because the types differ. `0 == false` is true after loose
equality conversion. `"" || "Untitled"` returns `"Untitled"` because the empty
string is falsy. `"" ?? "Untitled"` returns the empty string because it is
neither null nor undefined. Use `??` when an empty string is valid data.

## Answer 4

Zero enters the first branch and returns `"full"`. Eight fails the zero test but
satisfies `<= 10`, returning `"almost full"`. Eighteen reaches the final branch
and returns `"open"`. Branch order makes the boundary behavior explicit.

## Answer 5

```js
function occupancyPercent(event) {
  if (!Number.isFinite(event.capacity) || event.capacity <= 0) {
    throw new RangeError("Capacity must be a positive finite number.");
  }
  if (!Number.isFinite(event.registered)) {
    throw new TypeError("Registered must be a finite number.");
  }
  return Math.round((event.registered / event.capacity) * 100);
}
```

The range error identifies a numeric value outside the accepted domain; the type
error identifies unsuitable numeric data. A project may standardize differently,
but the contract and tests must agree.

## Answer 6

```js
const titles = events
  .filter((event) => event.featured && seatsRemaining(event) > 15)
  .map((event) => event.title);
```

Both methods return new arrays. The existing event objects remain shared, but
this pipeline reads rather than mutates them.

## Answer 7

The local binding belongs to the function's lexical scope and is unavailable to
the caller. Return the value and bind the call result:

```js
function remainingFor(event) {
  const remaining = event.capacity - event.registered;
  return remaining;
}
const remaining = remainingFor(event);
```

## Answer 8

Assignment copies the object reference, not a separate object. Use
`const updated = { ...original, registered: 63 };` to create a new outer object.
This is shallow: nested objects would still be shared and require deliberate
copying when independent mutation is necessary.

## Answer 9

Expect `open` for 18, `almost full` for exactly 10 and for 1, and `full` for zero.
The supplied implementation clamps over-registration to zero and therefore also
returns `full`. Non-numeric data must throw `TypeError`. This set covers both
branch boundaries and the validation contract.

## Answer 10

Form values are strings, so `+` concatenates them. Convert and validate first:

```js
const capacity = Number(capacityInput.value);
const registered = Number(registeredInput.value);
if (!Number.isFinite(capacity) || !Number.isFinite(registered)) {
  throw new TypeError("Capacity and registrations must be numbers.");
}
const total = capacity + registered;
```

## Answer 11

Use `for...of` for logging because the purpose is a side effect for every value;
`filter()` for selecting technology events; `map()` for constructing one summary
per event; and `find()` for the first full event. A loop could implement all four,
but the named methods communicate the result shape directly.

## Answer 12

One ordinary case misses zero, over-registration, boundary values, missing
properties, strings, and non-finite numbers. A compact stronger suite includes an
ordinary subtraction, exactly full, over-registered clamping, each status
boundary, and invalid inputs that must throw. Tests should verify both returned
values and the promised error type.

## Answer 13

The evidence proves that npm searched `C:\Users\Student` and did not find the
project manifest there. It does not prove that Node.js, npm, or the JavaScript
source is defective. First open the authorized coursework folder in VS Code or
run `cd` with its exact path. Second run `dir package.json` and stop unless the
file is listed. Third run `npm run serve:week04` from that verified root. The
reasoning follows the boundary named by `ENOENT`: a missing path in the current
directory, not a language failure.

## Answer 14

`console.log(2 + 3);` is JavaScript source code stored in a `.js` file.
`node labs/week-04/hello.js` is a shell command that asks Node.js to execute a
named file. `5` is runtime output produced after the expression is evaluated.
Typing `5` into a shell treats evidence as though it were a command name; the
shell then searches for a program named `5`, which is unrelated to the original
calculation.

## Answer 15

The spelling `hello-brower.js` is missing the `s` in `browser`. Status 200 for the
HTML proves that the server and document request worked. Status 404 for the
script proves that the URL requested by `src` did not match an available file,
so no JavaScript source was delivered for execution. Change the HTML attribute
to `src="hello-browser.js"`, save, reload, and verify a 200 script response before
checking the Console message.

## Answer 16

The results are `6`, `7`, and `6`. Both calls through `first` retain the same
`count` binding created by the first factory call. `second` retains a different
binding created by the second call. A closure preserves lexical access; it does
not create one global counter shared by every factory call.

## Temporal dead zone - Answer 17

The `const` binding exists during scope preparation but remains inaccessible in
the temporal dead zone until its declaration is evaluated. Access therefore
throws `ReferenceError`. A `var` binding would already contain `undefined`, but
that behavior can hide ordering defects and `var` is function scoped. Declare
the `const` before its first use.

## Answer 18

An ordinary method obtains `this` from the call site. After detachment,
`describe()` has no receiving object, and strict module code supplies
`undefined`. An explicit data-flow repair is
`const describe = (value) => event.describe.call(value); describe(event);`.
A receiver-preserving repair is `const describe = event.describe.bind(event);`.
Prefer an explicit parameter for domain calculations when object receiver
semantics add no value.

## Answer 19

JavaScript first checks the object's own properties. Finding no `describe`, it
follows the internal prototype link and finds the method there. After an own
`describe` property is added, lookup stops at the object and calls that function;
the own property shadows the inherited property without deleting it.

## Answer 20

Use an array for the ordered schedule because position and iteration order
matter. Use a plain object for one event record with stable named fields. Use a
`Map` when event objects themselves are keys because object property keys cannot
preserve arbitrary object identity in the same direct way. Use a `Set` for unique
category names because membership and duplicate removal are its purpose.

## Answer 21

Parsing validates JSON grammar only. The property remains a string. First verify
that the parsed value is a non-null object and owns `capacity`; then decide
whether the contract accepts numeric strings. If it does, reject an empty string,
convert with `Number()`, and require `Number.isFinite(capacity)` plus the domain
range. If the contract requires a JSON number, reject the string directly.

## Answer 22

`.length` counts UTF-16 code units, and one Unicode code point can require two.
Combining marks and emoji sequences can also join several code points into one
perceived grapheme. Code-unit length is appropriate for low-level string
positions defined that way; `[...text]` supports code-point iteration; an
`Intl.Segmenter` with grapheme granularity is appropriate when the interface
must count user-perceived characters.

## Answer 23

Both arrows point toward `events.js`: `index.js -> events.js` and
`events.test.js -> events.js`. The domain module contains calculations shared by
the browser entry and tests. Importing either interface back into the domain
module would create unnecessary coupling and may produce a cycle. Dependency
direction should point from interface and verification code toward the reusable
domain boundary.

## Answer 24

Use `const ordered = events.toSorted(compare);`. `sort()` rearranges the same
array object and returns that object, so every holder observes the new order.
`toSorted()` creates a new array with the ordered references, leaving the source
array order unchanged. Nested event objects remain shared in both arrays.

## Chapter placement - Answer 25

Closure and prototype are core language concepts in this chapter.
`querySelector` and `addEventListener` belong to DOM and event programming in
Chapter 5. The Chapter 6 topics are `fetch` and promise rejection. npm package
selection and TypeScript narrowing belong to module and tooling architecture in
Chapter 7. The classification follows responsibility: language
semantics, browser document interaction, time-dependent host work, or project
organization and static checking.

## Four-file architecture - Answer 26

`hello.js` is started by the Node.js command and writes to the terminal.
`hello-browser.html` is requested by its browser URL, displays the minimal
orientation document, and requests `hello-browser.js`. That JavaScript file runs
in the browser and writes to Developer Tools > Console. `index.html` is requested
at the laboratory root, displays the Campus Hub interface, and loads `events.js`
as a module. The two HTML files are not redundant: one isolates the browser's
HTML-to-script loading path with two messages; the other supplies the integrated
laboratory interface and a visible output target for reusable event logic.

## Array indexes - Answer 27

The length is `3`; the first index is `0`; the last valid index is `2`, which is
`values.length - 1`; `values[1]` is `18`; and `values[3]` is `undefined`.

```js
for (let index = 0; index < values.length; index += 1) {
  console.log(values[index]);
}
```

The condition uses `<` because length counts elements while indexing begins at
zero. `index <= values.length` permits `index === 3`, one position beyond the
last element.

## Mutation or copying - Answer 28

Use `const ordered = events.toSorted((a, b) =>
a.title.localeCompare(b.title));`. `ordered` is a new array identity in title
order, while every observer of `events` retains the original order. `sort()`
would reorder and return the existing `events` array. Neither operation deeply
clones the event objects; corresponding entries in the two arrays can still
refer to the same objects.

## Sparse and explicit elements - Answer 29

Both index reads produce `undefined`. For the sparse array, `1 in array` is
false and `map()` skips the missing index, leaving a hole in the result. For the
explicit array, the `in` result is true and `map()` calls the callback with
`undefined`. Dense arrays give every position a deliberate value, making
iteration, validation, serialization, and tests less surprising.

## Array pipeline - Answer 30

The source contains three event objects. `filter()` visits them and returns at
most three event objects; under the stated data it returns two. `map()` then
visits those two objects and returns exactly two strings. Neither method changes
the source array. If `map()` returned each event object instead, the outer result
array would be new but its elements would still be references to the existing
objects, so later object mutation could be observed through both arrays.

## Loop selection - Answer 31

Use `for...of` to visit event values: the iterator supplies progress and exits
after the final value. Use counted `for` when the index must be printed: initialize
at zero, continue while the index is less than length, and increment once per
iteration. Use `while` for condition-governed retry when zero attempts may be
valid; the body must change the state read by the condition. Use `do...while`
when one attempt is required before the first test. The syntax differs, but every
choice still needs a reason it terminates.

## Loop defects - Answer 32

`<=` allows `index === events.length`, which is beyond the last valid index.
`index -= 1` moves away from termination after starting at zero, so the condition
remains true while the index becomes negative. The corrected header is
`for (let index = 0; index < events.length; index += 1)`. If only the update were
repaired, the first invalid access would be `events[events.length]`.

## `var` behavior - Answer 33

The `var` binding belongs to the containing function and remains readable after
the `if` block. During function-environment creation it is initialized to
`undefined`; its assignment occurs only when execution reaches the initializer.
An early `var` read therefore produces `undefined`, while early `let` and `const`
reads throw `ReferenceError` because the bindings are in their temporal dead
zone. “Moving the line” is a teaching model: the engine creates environment
records and bindings; it does not edit or reorder the source file.

## Input and return contracts - Answer 34

```js
function eventMetrics(event, precision = 0) {
  if (!event || !Number.isFinite(event.capacity) || event.capacity <= 0 ||
      !Number.isFinite(event.registered)) {
    throw new TypeError("Event requires positive capacity and numeric registration.");
  }
  if (!Number.isInteger(precision) || precision < 0 || precision > 4) {
    throw new RangeError("Precision must be an integer from 0 through 4.");
  }
  const remaining = Math.max(0, event.capacity - event.registered);
  const percentFull = Number(
    ((event.registered / event.capacity) * 100).toFixed(precision),
  );
  return { remaining, percentFull };
}

const ordinary = eventMetrics(events[0]);
const precise = eventMetrics(events[0], 1);
const { remaining, percentFull } = precise;
```

Each call crosses the function boundary once and therefore returns one value.
The object groups two named logical results. The first executed `return` ends the
call; a later return statement is reached only on a different control-flow path.

## Call forms - Answer 35

`fn(x)` is direct; `obj.fn(x)` is a method call; `new Model(x)` is a constructor
call; `items.map(fn)` causes callback invocation; `fn.call(obj, x)` is indirect
with explicit `this`; `fn.bind(obj)` creates a bound function whose later call
uses that receiver; the inner `walk()` is recursive; and `(function () {})()` is
an immediately invoked function expression. Method, `call`/`apply`, bound, and
constructor forms deliberately establish `this`. Direct module calls normally
have `this === undefined`; callback receivers depend on the API and should not be
guessed.

## Array identity contracts - Answer 36

`categories.splice(1, 1, "culture")` mutates the existing identity and returns
an array containing the removed `"arts"`. Starting again from the original,
`const replaced = categories.with(1, "culture")` returns a new array and leaves
the source unchanged. `push("sports")` mutates and returns the new length;
`pop()` mutates and returns `"sports"`; `indexOf("community")` returns `2` or
`-1` when absent; and `toSorted((a, b) => a.localeCompare(b))` returns a new
alphabetic array. None of these outer-array copies deeply clones nested objects.

---

## Answer 37

`Number("")` gives `0`, but the workshop rejects the blank text before
conversion. `Number("0")` also gives `0`. Here the text passes the digit
check and the number passes the precision check. The range check rejects
it because one is the minimum. `" 003 "` trims to `"003"`, converts to
`3`, and returns a `fits` result with `remaining: 0`. `"4"` converts to
`4` and is a valid request. The comparison returns
`{ kind: "not-enough", requested: 4, shortBy: 1 }`. Read `kind`
first and then `shortBy`. Neither branch should treat zero as a missing
value or call a valid request invalid merely because the event is full.

## Answer 38

The first conversion has already rounded the number to 9,007,199,254,740,992.
`BigInt` would preserve that rounded integer exactly, not recover the
original. For an identifier, keep the original checked text as a string and
place it in quotes in the JSON message. If the program really needs to compute
with a large integer, pass the checked original text straight to `BigInt`.
The representation decision belongs at the point where the data enters.

## Answer 39

Check the spelling before conversion, because `"003"` and `"3"` both
become `3`. After trimming, the format rule can require a single zero or a
nonzero first digit followed by any number of digits using
`/^(0|[1-9][0-9]*)$/`. The range step still rejects the single zero.
Update the leading-zero test to expect `syntax`. Keep the tests that
`"3"` with three seats fits exactly and `"4"` with three seats returns
`shortBy: 1`. Zero available seats remains a valid snapshot even though a
request must ask for at least one seat.

## Answer 40

The total contains the values strictly before index `i`. It starts at 0. After each body the totals are 2, 2, and 7. The index advances to 3, making `i < seats.length` false before an additional read.

## Answer 41

The Map keeps the original reference, even though the array now holds a replacement. Write the replacement into the index under the same ID or rebuild the index. Validate uniqueness at insertion so two different records cannot silently share a key.

## Answer 42

A seat-only comparator returns zero. Stable sorting preserves the input order of the tied pair. Use a documented secondary comparison, such as a unique event ID, if the output should have the same order regardless of input order.

## Answer 43

Use exactly 2 available seats. The rule admits the equal boundary, so the expected result is acceptance. Also check 1 and 3 to constrain both sides of the boundary.

## Answer 44

Create a new outer record and a new room object. Copy the other fields
from the published record, then provide the replacement room in the
outer expression. Test that the edited record and edited room have
different identities from the published ones. After writing the draft
room name, assert the original name separately. A test that checks only
the draft's name would pass even if the source changed too.

## Answer 45

The property was defined with `enumerable: false` by default. It still
belongs to the record and a direct read gives 2. `Object.keys()` lists the
record's own enumerable string keys, while `Reflect.ownKeys(record)`
also returns the non-enumerable own key. Here its result is
`["id", "revision"]`.

## Answer 46

With no eligible event, both consumers check `studio`, `garden`, and
`hall` in that order. Neither receives a value and each trace ends in
`closed`, because the generator reached the end of its loop. With
the original counts, the first consumer receives `garden` and breaks.
The loop closes the iterator, executing its `finally` before another
event can be checked.

## Answer 47

Big endian gives `1 × 256 + 2 = 258`. Little endian gives
`2 × 256 + 1 = 513`. The subarray is a view of the same memory, so
writing zero changes the original bytes to `[0, 2]`. A big-endian
read now gives 2. The earlier slice copied those two bytes into an
independent buffer, so its first byte stays at 1.

## Answer 48

The title `Işık Laboratuvarı` matches because Turkish lowercasing
maps its initial `I` to `ı`. The keys are derived from the query
and the title. The filter returns the original record, so the title
shown to the user retains its capital letter.

## Answer 49

April 31 passes the shape check and fails the calendar check. If the
parser rolls it into May, formatting it back with `toISOString()`
produces a different date. The second input gives a valid offset and
could be parsed by a contract that accepts offsets. It fails this
lab's shape check because the required suffix is `Z`.

## Answer 50

In UTC, the display reads day 16 at 22:30. In Istanbul, adding three
hours at this instant crosses midnight, so the display reads day 17
at 01:30. Compare the instants as numeric timestamps. Locale and
time zone are inputs to display formatting.

## Answer 51

The first input cannot be parsed because the array closes incorrectly.
The lab reports a syntax failure at `$`, the root. The second parses
and produces an object whose `events` value is an object. The batch
contract requires an array there, so the reported path is `events`.

## Answer 52

The failure path is `events[1].id`. The check finds a repeated ID
when it visits the second record. At that point the candidate list has
one event, but the importer returns a diagnostic instead of that list.
The caller still displays `0042` and `garden`.

## Answer 53

The text is `{"id":"0042","seats":0}`. The string retains the exact
spelling of the identifier, including the leading zeros, and the zero
seat count is a numeric value. The property `note` is omitted because
its value is `undefined`.

## Answer 54

The captures are `building: "SC"`, `floor: "1"`, and `room: "05"`.
The floor can become the number 1 for a range comparison. Keep `05`
as the room label so the printed code keeps both digits.

## Answer 55

The scan finds all three spellings because each has two uppercase
letters, a hyphen, and three digits. Only `EN-203` satisfies the
campus rules. `XY` is outside the building set and room `99`
exceeds the limit of 30.

## Answer 56

The first call returns `true` and advances `lastIndex` to 6.
The second starts at position 6, returns `false`, and resets
`lastIndex` to 0. The third starts at 0 and returns `true` with
`lastIndex` at 6 again. The trace depends on reusing the same
expression object.

## Answer 57

The page reads `remaining` as `1` and `openingCount` as `2`.
`readSeatSummary()` returns `{ remaining: 1, full: false }`. Calling
`reserveSeat()` changes the pool's binding, and both imports read that
binding. The initializer of `openingCount` ran once and stored the number
`2`.

## Answer 58

The path has resolved and the file has arrived. The error is in the
linking step. The braces request a named export, so replace
`import { available }` with `import { remaining as available }` if the
page needs the local name `available`. Use `available` in the entry
module and keep the exporter unchanged. After reloading, the initial
count and the updated count should both appear when expected.

## Answer 59

From bottom to top, the active calls are Campus Hub, Engineering,
and Web Clinic. Robotics Night has already returned and Engineering
has accumulated 3. The Web Clinic returns 2 to Engineering, which
then holds 5. The Campus Hub frame receives that subtotal only when
the Engineering call returns.

## Answer 60

Engineering is pushed first and Arts is pushed last. Since `pop()`
removes the last item, Arts is visited first. The traversal still
visits every node exactly once, so the integer seat total remains
`0 + 2 + 3 = 5`. The new order changes the trace even though the
sum is the same.

## Answer 61

Use the explicit stack to avoid an additional JavaScript call frame
at every level of nesting. If links can lead back to an ancestor,
the input may contain a cycle. A cycle can keep a loop running even
with an explicit stack. Validate the tree contract first or define
graph traversal rules that mark visited nodes and say how to count
shared events.

## Answer 62

The fraction `"5"` is padded on its right to `"50"`, meaning
50 kuruş. The calculation is `2n * 100n + 50n = 250n` per ticket,
then `250n * 4n = 1000n` in total, or 10.00 lira. Padding on the
left would read the fraction as five kuruş and change the amount.

## Answer 63

`100n / 3n` gives `33n` and `100n % 3n` gives `1n`.
Use a stable ordering, such as original booking order. Give the
first person 34 kuruş and the next two 33 each. The sum is 100.
The remainder is one unit of the same currency.

## Answer 64

One contract uses `{"currency":"TRY","totalMinor":"5985"}`.
The receiving program checks the currency and the field's
decimal-integer spelling and range before calling `BigInt("5985")`.
It then reconstructs the major-unit decimal string `"59.85"` for
locale-aware formatting. Saving the currency code gives meaning to
the integer. The display string belongs at the presentation boundary.

## Answer 65

The first request succeeds and leaves one seat. The second
returns `false` and still leaves one seat. The method returns
before the addition when the request exceeds availability.
The last succeeds and leaves zero seats. The registration
count progresses from 1 to 3, stays at 3, and reaches 4.

## Answer 66

A property read gives the function value without retaining the
object before the dot. A plain call then sets `this` to
`undefined` in this strict-mode method. Use
`const reserve = ledger.reserve.bind(ledger)` and later call
`reserve(1)`, or pass `() => ledger.reserve(1)` as the action.
The bound function supplies the receiver itself. The arrow
function performs a method call when invoked.

## Answer 67

Use `const record = ledger.toRecord()` and serialize `record`
with `JSON.stringify(record)`. The method constructs a fresh
object and copies numbers into it. Changing `record.registered`
updates only that property. The private field changes through
the ledger's own methods.

## Answer 68

The seat-only ranking is C, B, A, D. C has 10, and D has
0. B and A both have 2, so stability retains B before A.
The two-key ranking is C, A, B, D. The seat comparator
returns zero for the tied pair, and the identifier comparison
places A before B.

## Answer 69

For C, B the Boolean is `true`, which becomes 1. For B, C
it is `false`, which becomes 0. Swapping the arguments gives
“tied” instead of reversing the sign. Use
`(a, b) => b.remaining - a.remaining`. This returns -8 for C,
B and 8 for B, C. Both results place C ahead of B.

## Answer 70

Use `source.toSorted(compareBySeats)` for the first view.
The result has a separate array order, so the other view still
sees arrival order. The objects inside both arrays retain
their original identities. Editing an event in the sorted array
can therefore change the event shown in the other view. Create
a replacement record if the change belongs only to one view.

## Answer 71

The unique registration set has `S-02, S-01, S-03`.
The intersection has `S-01`. Registration minus completion
gives `S-02, S-03`, the reminder list. Completion minus
registration gives `S-04`, which needs a registration check.
The repeated `S-02` remains one member of the registration set.

## Answer 72

The intersection iterates as `S-01, S-03` because the two-member
completion set is smaller. Given the result in `eligible`, use
`[...registered].filter(id => eligible.has(id))` to get
`["S-03", "S-01"]`. The filter walks the registration order
and asks a membership question for each identifier.

## Answer 73

The set has size two. Its entries are separate object
references. Create `new Set(rows.map(row => row.id))` after
validating the identifiers. The resulting set has size one
because both rows supply the same string.

## Answer 74

The ledger throws `RangeError` because capacity must be a
positive safe integer. `preparePreview()` catches it and
throws `PreviewError` with the range error as its cause.
The layer that catches the preview error can read
`error.cause.message` for the original validation message
and `error.message` for the operation's context.

## Answer 75

`setBusy(true)` runs first. Destructuring `null` throws
`TypeError` before the inner constructor check. The outer
catch rethrows it because it is outside the recognized
`PreviewError` class. The finally block calls
`setBusy(false)` before the exception reaches the caller.
There is no returned result record.

## Answer 76

The caller receives `false`. The return from `finally`
replaces the earlier planned return. Keep the block as
`finally { setBusy(false); }`. With cleanup completing
normally, the caller receives the success record prepared
inside `try`.

## Answer 77

The results are `true`, `false`, and `false`.
Only the middle case changes under `<=`, which includes
equality. The neighboring cases remain useful because they
verify that the rule accepts the earlier side and rejects the
later side.

## Answer 78

Use `assert.equal(canRegisterAt(deadline - 1, deadline), true)`.
Choose a valid fixed deadline and supply the instant one
millisecond before it. The assertion now checks an input
whose relationship to the bound is the same every time it runs.

## Answer 79

With a valid deadline, `canRegisterAt(deadline, deadline)`
returns `false` because the registration window has closed.
`canRegisterAt(NaN, deadline)` throws `RangeError` because
the first argument is unusable. The page can report closure in
the first case. In the second, diagnose the source of the
invalid timestamp instead of treating it as a real late request.

## Answer 80

The results are 3, 3, and 3. All the functions read
the same function-scoped binding. The last increment
sets that binding to 3, and the loop exits. Each
function then reads the value present at the time of
its call.

## Answer 81

After reversal, the index callback reads the current
item at position 0, which is `music`. The identifier
callback searches for `robotics` and finds the same
event in its new position. If the event was removed,
its lookup produces `undefined`. The result still
carries the identifier the callback attempted to find.

## Answer 82

The first loop returns callbacks that read 0, 1,
and 2 because the header gives each iteration a
separate binding. The second loop assigns to the
one `i` declared before it. All three functions
read 3 when they are called after that loop.

## Answer 83

The first read misses and computes `8 - 5 = 3`. The second hits and returns
3. Updating `registered` changes the fields while preserving the key, so the
third read hits and still returns 3. After deletion, the fourth read misses
and computes `8 - 6 = 2`. The fifth hits and returns 2. The results are
`3, 3, 3, 2, 2`. The counts after those reads are `1, 1, 1, 2, 2`.
Deletion itself performs no seat calculation.

## Answer 84

The first read of `event` returns 3. The first read of `next` returns 2
on a miss and the second returns 2 on a hit. The original object still holds
five registrations and its entry still holds 3. A callback that closed over
the original record can still read that entry even after a page replaces the
record in its list. If the callback needs the latest registration count, have
it resolve the current record by identifier before calling the reader.

## Answer 85

Take an event whose results are 5 with reserved seats included and 3 with
them excluded. Read with `true` first, then with `false`. An event-only
cache returns 5 again. With `WeakMap<event, Map<boolean, number>>` as a
description of the data structure, the outer lookup selects the event and
the inner lookup selects the rule. Store 5 under `true` and 3 under
`false`. If a registration or reserve field changes in place, remove the
event's outer entry before the next read. This removes both results in one
operation. Two independent readers can also work if the update invalidates
both entries.

## Answer 86

The object result holds `"1" → [1, "1"]` and `"2" → [2]`.
The first two elements yield the same string key. The Map holds
`1 → [1]`, `"1" → ["1"]`, and `2 → [2]`. It preserves the
difference in key type. The arrays contain the three original items
because grouping appends every item to exactly one bucket.

## Answer 87

The old engineering array still contains Robotics Night and Web Clinic.
Web Clinic's `room` now points to the science object because the array
holds the original event reference. The old grouping operation ran before
the update and will not run again on its own. After regrouping,
`ENG-101` has Robotics Night and `SCI-101` has Web Clinic followed by
Optics Demo, in their relative input order.

## Answer 88

Use each array's length for its event count. Sum the `registered` fields,
starting at zero, to count registrations. This code assumes the numeric
fields have already been validated. An empty schedule gives no groups
and produces an empty array.

```js
export function summarizeRooms(events) {
  const groups = Object.groupBy(events, event => event.room.code);
  return Object.entries(groups).map(([code, group]) => ({
    code,
    eventCount: group.length,
    registrations: group.reduce((total, event) => total + event.registered, 0),
  }));
}
```

For `ENG-101` the result is `{ code: "ENG-101", eventCount: 2, registrations: 12 }`.
For `SCI-101` it is `{ code: "SCI-101", eventCount: 1, registrations: 4 }`.
The room code panel in Figure 4.51 shows the totals alongside the group
members. A registration count describes attendance entries. A person who
registers for both events contributes twice.

## Answer 89

The four matches in event order are Engineering Lab, Science Lab,
Engineering Lab, and `null`. The left-side event list determines the
order, regardless of the order of rooms in the directory. Filtering
for a non-null room retains the first three rows in the same order.
Design Studio disappears from the filtered report, so use that
report only when it should omit events with unresolved rooms.

## Answer 90

Several events may use one room. The directory promises a unique
room for each code, so two room records with that code violate the
match rule. `find()` returns the first matching record. Unconditional
`set()` leaves the last record under that key. Both outcomes depend
on directory order. Reject a repeated code with `has()` before calling
`set()`. A valid directory gives both approaches the same match.

## Answer 91

Each missing code requires reading all 12 candidates, so scanning
uses `30 × 12 = 360` comparisons. Building the index creates 12
entries, and producing the schedule calls `get()` 30 times. The
build also checks `has()` 12 times for duplicates. A predicate
comparison, a Map insertion, and a Map lookup do different work.
Time them on the target runtime and decide whether the index can
be reused across multiple requests before comparing performance.

## Answer 92

05:30 UTC becomes 01:30 with `-04:00`, and 06:30 UTC becomes
01:30 with `-05:00`. The first arrival came an hour earlier.
The difference is 60 minutes. Displaying the offset gives
the reader a way to distinguish the two rows.

## Answer 93

At 09:00 on 7 March the offset is `-05:00`, so the event starts at
14:00 UTC. The next day's 09:00 has offset `-04:00` and lands at
13:00 UTC. An elapsed delay of 24 hours ends at 14:00 UTC instead.
That instant displays as 10:00 on 8 March in New York.

## Answer 94

Rejection leaves the appointment incomplete. Explain that the
clock skips 02:30 on that date in New York and keep the input
visible so the student can select an available time. Moving
forward by the gap means adding one hour to the wall time.
The result is 03:30 at `-04:00`, which is 07:30 UTC. Display
03:30 and the New York zone and explain that a one-hour
adjustment was applied before confirming the appointment.

## Answer 95

After the first edit, the event has 0 seats and the laptop
note. The second edit keeps 0 seats and stores `null`.
The third edit keeps 0 seats and stores `""`. Only the first
text includes the `seats` key. Leaving out that key preserves
the latest value, which is already zero.

## Answer 96

The seat expression produces 3 because logical OR treats 0
as falsy. The note expression keeps the laptop note because
the nullish coalescing operator uses its right operand for
`null`. Select the values by presence instead.

```js
const seats = Object.hasOwn(edit, "seats") ? edit.seats : current.seats;
const note = Object.hasOwn(edit, "note") ? edit.note : current.note;
```

Validate those candidates before applying them. Figure 4.57 shows
the corrected result with zero seats and a cleared note.

## Answer 97

The first string is `{"seats":0}`. Serialization omits the
`undefined` property, so the server or receiving function
keeps the laptop note. The second string is
`{"note":null,"seats":0}`. Its `null` instructs the receiver
to clear the note. Both accepted edits set the seat count to
zero. The literal text `{"note":undefined}` has invalid JSON
syntax. Parsing fails before either field can change.

## Answer 98

The precomposed form uses 5 UTF-8 bytes, 4 UTF-16 code
units, 4 code points, and 4 grapheme clusters. The
three ASCII letters use one byte each and the precomposed
é uses two. The decomposed form uses 6 bytes, 5 code units,
5 code points, and 4 clusters. Its four ASCII letters use
four bytes and the combining accent uses two. The two
code points e and combining acute form a single cluster.

## Answer 99

The first three code units are `0x0041` (A), `0x0301`
(combining acute), and `0xD83D` (the first unit of the
woman code point). The slice ends before the second unit
of that last code point. The three grapheme clusters are
A with acute, the technologist emoji, and the ticket.
Figure 4.59 shows the two previews side by side.

## Answer 100

The first three clusters use `3 + 11 + 4 = 18` bytes.
The preview meets the three-grapheme display rule and would
exceed the 12-byte storage limit. Generate the card preview
by slicing grapheme segments. For the field the service
actually stores, encode the chosen value and check its
byte count. If the service stores the original title, that
value takes 19 bytes and also exceeds its limit.

## Answer 101

`replace()` produces `"[A.1] | A.1 | AB1"`.
`replaceAll()` with the string produces
`"[A.1] | [A.1] | AB1"`. With a callback it produces
`"[$&] | [$&] | AB1"`. The first argument is literal
text. Only a substring that contains the dot at the
same position can match, so `AB1` remains unchanged.
Figure 4.61 shows the three results.

## Answer 102

The first match starts at position 6, and the next
starts at 12. The final result is `"AB1 | 6 | 12"`.
The callback receives an offset into the original
string for every match. Even though `"6"` is shorter
than `"A.1"`, that first insertion has no effect on
the offset supplied for the second match.

## Answer 103

The result is `"EN / 2 / 03 then SC / 1 / 14"`.
`Number("03")` gives 3, and formatting that number
as text loses the leading zero. The room value is
an identifier segment. Keeping the capture as text
preserves its spelling. A regular expression without
`g` passed to `replaceAll()` throws a `TypeError`
before replacing any text.

## Answer 104

The plan imports `remaining` from `eager-summary.js`.
The summary imports `capacity` from the plan. Its
initializer for `remaining` tries to read that binding
before the plan executes `export const capacity = 8`.
Linking resolves which export the name refers to.
Evaluation initializes its value, and that step has
yet to occur when the summary reads it.

## Answer 105

The top-level initializer calls the function as soon
as evaluation reaches that line in the summary.
`readRemaining()` then reads `capacity` before the
plan initializes it. The import rejects with a
`ReferenceError`. A later function call works only if
the graph finishes evaluating first.

## Answer 106

Draw `page.js → capacity.js` and
`summary.js → capacity.js`, with each arrow labeled
“imports capacity.” The capacity module imports neither
consumer. Alternatively, the page imports the capacity
and passes it to a function such as
`remainingSeats(capacity, registered)` exported by the
summary. That summary uses its arguments to calculate
the result. The diagram needs an arrow from the page
to the summary function and no summary-to-page import.

# Debugging clinic

## Symptom 1 - `ReferenceError: remaining is not defined`

Locate the first application frame and inspect the spelling and lexical scope.
The name may be declared inside another block or function. Repair the data flow
with a parameter or return value rather than creating an unexplained global.

## Symptom 2 - `TypeError` mentions reading a property of undefined

Trace the expression left of the property access. An array lookup may not have
found an item, or a function may not have returned a value. Verify the producer
before adding optional chaining; `?.` can hide a violated required-data contract.

## Symptom 3 - The calculation concatenates digits

Inspect each input with `typeof`. Convert at the input boundary, validate the
converted number, and keep domain functions numeric. Do not scatter conversions
through later calculations.

## Symptom 4 - A test changed another test's data

Look for shared mutable objects or arrays. Construct fresh fixtures per test or
copy the changed level. Test isolation is a design property, not a matter of test
execution order.

---

# Retrieval quiz

1. What is the difference between ECMAScript and a browser API?
2. What does an expression produce?
3. When should a binding use `let` rather than `const`?
4. Why can a property of a `const` object change?
5. Why is `typeof null` not a sufficient null test?
6. What is the difference between `===` and `==`?
7. When is `??` safer than `||`?
8. What must change during a loop to support termination?
9. What happens when a function reaches its end without `return`?
10. Where is a function parameter binding available?
11. Why does `map()` not guarantee deep immutability?
12. What is the difference between dot and bracket property access?
13. Why can two bindings observe the same object mutation?
14. When should a function throw rather than invent a result?
15. What do normal, boundary, and invalid-input tests contribute?
16. What evidence proves that Node.js is available in the current terminal?
17. Why must `package.json` be visible before an npm project command?
18. What is the difference between saving a file and running it?
19. Why can an HTML page appear even when its JavaScript request fails?
20. Which browser panel proves whether `hello-browser.js` returned status 200 or 404?
21. What does the call stack record?
22. What is a closure?
23. Why does an arrow function not replace every ordinary function?
24. How does prototype property lookup stop?
25. When is `Map` a clearer choice than a plain object?
26. What is the difference between `sort()` and `toSorted()`?
27. What does successful `JSON.parse()` prove, and what does it not prove?
28. Why can `.length` misrepresent user-perceived text length?
29. What does an `import` declaration add to a module graph?
30. Why are DOM, asynchronous APIs, and tooling developed in later chapters?
31. Why are `hello.js` and `hello-browser.js` both useful even when their first calculations are similar?
32. For an array of length four, what are the first and last valid indexes?
33. What is the difference between `find()` and `filter()` when nothing matches?
34. Why can a copied array still expose mutation of a nested event object?
35. What distinguishes a sparse hole from an element whose value is `undefined`?
36. Why does `var` remain visible outside an `if` block inside the same function?
37. Which loop form guarantees that its body executes at least once?
38. What happens when a function is called with fewer or more arguments than named parameters?
39. How can one function call return several logically named results?
40. Which array operations in the walkthrough preserve the source array identity and contents?
41. Does a successful number conversion guarantee acceptance?
42. When does an index need to be updated after a record replacement?
43. Why distinguish an event ID from an array index?
44. Which defect does testing the exact threshold reveal?
45. What does shallow spread preserve for a nested room?
46. Which operation closes a generator when its `for...of` consumer breaks?
47. Which typed-array operation returns a view that shares the source buffer?
48. Why must a binary reader know the byte order?
49. In Turkish, which lowercase letter corresponds to `I`?
50. Why can an invalid calendar date pass a shape check?
51. What does the time zone supplied to a formatter change?
52. What can a successful call to `JSON.parse()` establish about an event?
53. What does `events[1].seats` identify?
54. When does the caller publish a candidate list in the import workshop?
55. What does `exec()` return when it cannot find a match?
56. Which flag would let the two input anchors also recognize line boundaries?
57. Why is a pattern match for `EN-299` insufficient for acceptance?
58. Which module can assign to the exported `remaining` binding?
59. Why can two imports read the same count while a second tab starts at two?
60. Why does an event with `seats: 0` reach the base case?
61. Why does the explicit stack push the last child first?
62. What determines the maximum number of active recursive calls in a tree?
63. Why does the parser accept `0.1` and return `10n`?
64. What happens if a calculation multiplies `1995n` by the number `3`?
65. Does a comma in the Turkish display change the quote's stored integer?
66. Why does the ledger compute `remaining` with a getter?
67. Why can a valid request return `false`?
68. Does `Object.keys(ledger)` reveal the private fields?
69. What does a negative comparator result say about the argument order?
70. What determines the relative order of tied records in a stable sort?
71. Why can changes to a record in a `toSorted()` result still appear in the original list?
72. Which operation finds identifiers present in both registration and training?
73. Why is `completed.difference(registered)` unsuitable for a training reminder list?
74. Which input's order controls the initial intersection in the workshop?
75. What does the `cause` property preserve in `PreviewError`?
76. When does the cleanup run relative to a return from the `try` block?
77. Why does the outer catch throw an unrecognized error again?
78. What does an exclusive deadline mean for a request at that instant?
79. Why does the test pass a timestamp instead of calling `Date.now()`?
80. Which boundary row changes when `<` is replaced by `<=`?
81. Why do three callbacks created in a `var` loop all read 3 after a three-iteration loop?
82. When can remembering a `let` loop index still select the wrong record?
83. What does `find()` return when the captured event identifier is absent?
84. An event object already has the cached value 0. Does `cache.has(event)`
    return true or false?
85. A new event object has the same fields as a cached event. Does its first
    read find the old cache entry?
86. Why can a reachable `Map` keyed by old event objects hold more memory
    than intended after a page replaces its records?
87. What does the callback passed to `groupBy()` return for each item?
88. If a `Map.groupBy()` key is an object, can a freshly made copy retrieve
    its original bucket?
89. If a grouped event's room code changes in place, does the previous
    grouping automatically move the event?
90. How many rows does `attachRooms()` create for four events if two
    room codes cannot be resolved?
91. Why check `has()` before inserting each room into the index?
92. What needs to be rebuilt if the room directory replaces a room object?
93. Can the same local clock reading in one time zone refer to two instants?
94. Which values does the workshop subtract to compute elapsed time?
95. Does adding exactly 24 hours always give the same local reading tomorrow?
96. Does `Object.hasOwn({note: null}, "note")` return true or false?
97. What happens to a current field when the edit omits its key?
98. What happens to the note when this lab receives
    `{"note":null,"seats":"0"}`?
99. What does JavaScript's string `.length` count?
100. How can two strings have equal grapheme counts and different byte counts?
101. Which operation gives a preview of the first three whole graphemes?
102. How many matches does `replace()` change when its search is a string?
103. What does `$&` insert when it appears in a replacement string?
104. How can the workshop insert the literal characters `$&`?
105. Can two module imports link successfully and still fail during evaluation?
106. What makes the deferred read in the workshop succeed?
107. Which direction do the arrows in Figure 4.62 point?

## Quiz answers and misconception notes

1. ECMAScript defines the language; a browser API is supplied by the browser host.
2. An expression evaluates to a value; a statement controls or performs execution.
3. Use `let` when the algorithm deliberately reassigns that binding.
4. `const` prevents rebinding, not mutation of the referenced object.
5. It returns the historical string `"object"`; use `value === null`.
6. Strict equality compares without coercive type conversion; loose equality may convert.
7. Use `??` when falsy values such as `0`, `false`, or `""` remain valid.
8. State relevant to the condition must progress toward termination.
9. The call returns `undefined`.
10. A parameter is local to that function call's scope.
11. It creates a new array but may retain references to the same nested objects.
12. Dot notation uses a source-level property name; brackets evaluate a key expression.
13. Both contain references to one object identity.
14. Throw when the input violates a contract and no honest domain result exists.
15. They check ordinary behavior, decision edges, and rejection of invalid contracts.
16. `node --version` must print the expected version in that terminal; an installer file alone is not runtime evidence.
17. npm reads that manifest for named scripts and project metadata; absence usually means the terminal is in the wrong directory.
18. Saving writes editor contents to disk; running asks a runtime to read and execute the saved source.
19. The HTML and JavaScript are separate requests; the first can succeed while the second returns 404 or contains an error.
20. The Network panel records the request URL and Hypertext Transfer Protocol (HTTP) status; the Console reports execution messages and errors.
21. It records active calls and the route by which execution reached the current frame.
22. It is a function together with continued access to the lexical environment where it was created.
23. An arrow captures surrounding `this` and cannot serve as a constructor; ordinary functions receive call-site `this` and can have prototype behavior.
24. Lookup stops at the first matching own or inherited property, or at a `null` prototype when no match exists.
25. Use `Map` for dynamic keyed data, especially when keys are not strings or when frequent keyed insertion and deletion are central.
26. `sort()` mutates and returns the same array; `toSorted()` returns a newly ordered array.
27. It proves valid JSON grammar. It does not prove the parsed value has the required shape, types, range, or authorization.
28. It counts UTF-16 code units; visible graphemes may contain multiple code units and code points.
29. It adds a directed dependency from the importing module to the exporting module.
30. They add distinct host and project responsibilities. Learning their boundaries after core language semantics makes integrated failures traceable.
31. The first isolates Node.js and terminal execution; the second proves browser-host execution after an HTML document requests it.
32. The first index is `0` and the last is `3`, expressed generally as `length - 1`.
33. `find()` returns the first value or `undefined`; `filter()` always returns an array, which may be empty.
34. Spread and copying array methods create a new outer array but preserve references to nested objects unless those objects are copied too.
35. A hole has no property at that index and some methods skip it; an explicit element exists and stores the value `undefined`.
36. `var` is scoped to the containing function or script, not to an ordinary block.
37. `do...while` tests after the body, so the first iteration occurs before the first condition check.
38. Missing parameters receive `undefined` unless defaults apply; extra arguments are evaluated but remain unnamed unless rest parameters or `arguments` read them.
39. Return one object or array that groups the results, then destructure it at the call site.
40. `with()`, `toSorted()`, `slice()`, spread, and the other copying methods return new arrays; the source remains unchanged, although nested objects may still be shared.
41. No. The safe-integer rule, accepted range, and availability still need checking.
42. When the same key should now resolve to the new object. The old index continues to hold the old reference.
43. An ID names the event across views. An index names a position in one particular view.
44. It detects a rule that accidentally uses `>` when the intended rule is `>=`.
45. It preserves the reference to the room. Copy that path when a draft must own its room independently.
46. The loop calls the iterator's `return()` method if provided. In the workshop the generator executes `finally`.
47. `subarray()` returns a view. `slice()` copies elements into new storage.
48. The same byte positions can have different significance. The order specified by the data format determines the decoded value.
49. It corresponds to dotless `ı`. Dotted `İ` becomes `i`.
50. A shape check reads the positions of digits and separators. It takes a calendar check to determine if those components make a real date.
51. The formatter shows what a clock in that zone reads at the recorded instant. The timestamp stays the same.
52. It establishes that the input was valid JSON. The event contract still checks the structure and fields.
53. It identifies the `seats` field of the second event.
54. The caller publishes the candidate only after all records pass, including the check for repeated IDs.
55. It returns `null`. Check that result before reading a capture group.
56. The multiline flag `m` changes the behavior of `^` and `$`.
57. The code follows the expected spelling. The campus room rule restricts the final two digits to 01 through 30.
58. `seat-pool.js` declares the binding and can change it. A caller uses `reserveSeat()` to request a change. Its imported name is read-only.
59. Both consumers in one tab resolve their specifiers to one instance of the pool. The second tab loads its own document and module graph and evaluates `remaining = 2` there.
60. The test checks whether the `seats` field exists. A zero value still belongs to an event and contributes zero to the total.
61. The last pushed item is popped first. Pushing from last to first leaves the first child on top, matching the recursive visit order.
62. The number of nodes on the longest root-to-leaf path determines the peak number of active traversal calls. Sibling visits happen one after the other.
63. The single fractional digit represents tenths of a lira. Padding it on the right gives `"10"` hundredths, or ten kuruş.
64. The expression throws `TypeError` because the operands mix `BigInt` and `Number`. After validation, multiply by `3n` to get `5985n`.
65. The separator is part of the localized text. Both formats derive from the same `BigInt` in kuruş.
66. The difference is derived from capacity and the current registered count. Computing it on read keeps it consistent with every accepted reservation.
67. A positive safe integer meets the input contract. It still needs to fit within the current number of available seats. An oversized request leaves the count unchanged.
68. Private fields are outside ordinary property enumeration. Use a public method such as `toRecord()` if the class is meant to expose those values as data.
69. The first argument is ordered before the second. Only the sign matters.
70. The input sequence determines the relative order of records the comparator treats as equivalent. Add a second key if the domain requires another rule.
71. The new array contains references to the same record objects. Copy or replace a particular record when it needs independent state.
72. `registered.intersection(completed)` retains members belonging to both sets.
73. It finds people who completed training without a registration. A reminder list needs `registered.difference(completed)`.
74. The smaller completion set controls the initial order. The attendance display explicitly filters the registration order.
75. It preserves the original `RangeError` object from the registration ledger, including its validation message.
76. Cleanup runs after the return value is prepared and before that value is delivered to the caller.
77. The outer layer knows how to report a `PreviewError`. Rethrowing other failures preserves their diagnostic information and avoids classifying them as invalid capacity.
78. The request is already outside the open registration window. The decision returns `false`.
79. A fixed input gives a repeatable result and lets the test reach a precise boundary without waiting.
80. The row where `now` equals `deadline`. It changes from closed to open because `<=` includes equality.
81. They close over the same function-scoped binding, which the final increment leaves at 3.
82. The index names a position. If the array is reordered, a different record can occupy that position.
83. It returns `undefined`. The interface can show that the event is unavailable.
84. True. Membership tests whether the key has an entry. Zero is a valid value,
    so this read can reuse the calculation.
85. It misses. Field equality does not make two object identities equal.
    The first read calculates the result and associates it with the new key.
86. The `Map` keeps references to its keys and values. Even after the page
    discards an old record, that entry still makes it reachable. Delete
    obsolete entries or use a weak association if you only need object-key
    lookups and the entry can disappear with its key.
87. It returns the key that identifies the item's group. The method
    appends the original item to the array under that key.
88. The copy cannot retrieve it. A Map checks object identity for these
    keys. Use the original object or group by a stable field such as the code.
89. The event remains in its old bucket until you rebuild or explicitly
    update the grouping. Reading a property of that event can nonetheless
    reveal its new value because the bucket holds the same object.
90. Four. The function visits each event once and keeps unresolved
    events with `room: null`. Only a later filter would remove them.
91. The directory must give one answer per code. The check rejects
    ambiguous records before a later insertion overwrites the earlier one.
92. Rebuild the index from the current directory and join the event list
    again. The previous index and output rows hold the old reference.
93. Yes. During the autumn overlap, 01:30 happens with two
    different offsets. Each maps to its own UTC timestamp.
94. It subtracts the underlying millisecond values of the end and
    start instants, then divides the difference by 60,000.
95. The local reading can change when the zone's offset changes.
    Use the intended local date and zone to place a calendar appointment.
96. True. The key is an own property even though its value is `null`.
97. It stays at its current value because the omitted key conveys
    no instruction to change it.
98. It stays at its current value. The seat type fails validation,
    so the entire edit is rejected before the page replaces the record.
99. It counts UTF-16 code units. One code point may require a pair
    of code units, and one grapheme may contain several code points.
100. Grapheme segmentation groups code points into visible characters.
     Different code-point sequences, such as a composed letter and
     its decomposed form, can occupy the same number of graphemes
     while their encodings use different numbers of bytes.
101. Segment with grapheme granularity, take the first three segment
     strings, and join them with an empty separator.
102. It changes the first match if one exists. It returns a
     string equal to the source when no match is found.
103. It inserts the entire matched substring in that position.
104. Supply a callback that returns `"$&"`. Its return value
     is inserted directly as text.
105. Yes. Linking resolves names. Evaluation can still encounter
     a binding whose initializer has yet to execute.
106. The page calls the function after both modules have evaluated.
     The imported capacity binding then holds 8.
107. From the importing module to the dependency it imports.
     Opposite arrows between the same pair show a cycle.

---

# Session summary

- JavaScript is the course's primary programming language; hosts supply additional APIs.
- Values have types, while bindings give values names within lexical scopes.
- Prefer `const`; use `let` for deliberate reassignment, and understand `var` when maintaining legacy function-scoped code.
- Strict equality and explicit conversion keep data boundaries visible.
- Branches choose paths; `for...of`, `for`, `while`, and `do...while` express different repetition questions and still require progress toward an exit.
- Function contracts distinguish parameters from arguments, normal returns from exceptions, and direct, method, callback, constructor, indirect, bound, recursive, and immediate calls.
- Arrays represent ordered collections; objects represent named properties.
- Object assignment shares identity, while spread creates only a shallow copy.
- Active function calls form a stack; closures retain access to lexical bindings.
- Ordinary method calls receive `this` from the call site, while arrows capture it.
- Prototype delegation underlies objects and class syntax.
- Arrays, objects, maps, and sets answer different collection questions.
- JSON, Unicode text, dates, regular expressions, and numbers each have explicit boundaries.
- ECMAScript modules make dependencies and top-level scope visible.
- Errors and failing assertions are structured evidence.
- Small automated tests make expectations repeatable but prove only tested behavior.

## Glossary

Table 4.15 defines the chapter's working vocabulary. These definitions are
deliberately concise; the numbered sections provide the mechanisms and examples.

**Table 4.15 - Session 4 glossary**

| Term | Working definition |
|---|---|
| Argument | A value supplied at a function call site. |
| Array | An indexed, ordered object commonly used as a collection. |
| Binding | An association between an identifier and a value. |
| Boolean | The primitive logical type containing `true` and `false`. |
| Branch | One possible path selected by control flow. |
| Callback | A function supplied to another operation to be called later or for each value. |
| Call stack | The ordered record of function calls that have started and not yet returned. |
| Class | Syntax for constructing objects whose methods are shared through a prototype. |
| Closure | A function together with continued access to its defining lexical environment. |
| Coercion | Conversion performed by language rules, sometimes implicitly. |
| ECMAScript | The standardized language specification implemented as JavaScript. |
| Expression | Source code that evaluates to a value. |
| Function | A callable object that packages behavior behind parameters and a result. |
| Hoisting | The observable consequence of declarations being processed during environment creation before ordinary statement evaluation. |
| Mutation | A change to an existing object's state. |
| Iterable | A value that can produce an iterator, enabling `for...of` and spread. |
| JSON | A text data format for a defined subset of values; parsed data still requires validation. |
| Map | An insertion-ordered keyed collection whose keys may be values of any type. |
| Module | A source unit with private top-level scope and explicit imports and exports. |
| Identifier | A legal source-code name used for a binding, property, or other named construct. |
| Literal | A value written directly in source code, such as `18` or `"open"`. |
| Object | A value with identity and keyed properties. |
| Parameter | A local binding declared by a function for an incoming argument. |
| Primitive | An immutable non-object value such as a string, number, or boolean. |
| Prototype | An object consulted when a property is absent from the receiving object. |
| Set | An insertion-ordered collection of unique values. |
| Scope | The region of source code in which a binding is available. |
| Statement | Source code that performs or controls an execution step. |
| Test assertion | A comparison between observed and expected behavior. |
| Runtime | Software and host facilities that execute program instructions. |
| Return value | The single JavaScript value delivered when a function call completes normally; it is `undefined` when no expression is returned. |
| Source code | Human-authored program text stored in files. |
| Terminal | A text interface for running shell commands and reading their output. |
| Temporal dead zone | The part of a scope where a `let` or `const` binding exists but cannot yet be accessed. |
| `this` | A call-dependent value supplied to an ordinary function, commonly the receiver in a method call. |
| `var` | A legacy-compatible function- or script-scoped binding form initialized to `undefined` during environment creation. |

## Primary references and further reading

1. Ecma International, [ECMAScript 2026 Language Specification](https://tc39.es/ecma262/2026/). Use it as the normative authority for language semantics.
2. MDN, [JavaScript Guide](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide). Use its approachable chapters for a second explanation and reference links.
3. MDN, [JavaScript fundamentals curriculum](https://developer.mozilla.org/en-US/curriculum/core/javascript-fundamentals/). Use its outcomes to audit beginner coverage and identify the later DOM and asynchronous layers.
4. MDN, [Indexed collections](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Indexed_collections). Use it to compare indexing, array methods, sparse arrays, and typed-array boundaries.
5. MDN, [What is JavaScript?](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/What_is_JavaScript). Use it to revisit the relationship among HTML, CSS, JavaScript, and browser APIs.
6. Node.js, [Official download page](https://nodejs.org/en/download). Use it to obtain the latest supported patch release rather than copying a stale installer link.
7. Visual Studio Code, [Getting started](https://code.visualstudio.com/docs/getstarted/overview). Use it for current installation, workspace, and editor-interface guidance.
8. Node.js, [Test runner documentation](https://nodejs.org/docs/latest-v26.x/api/test.html). Use it for the tested command and test lifecycle.
9. Node.js, [Strict assertion documentation](https://nodejs.org/docs/latest-v26.x/api/assert.html). Use it to interpret equality failures and diffs.
10. University of Washington CSE 154, [Web Programming](https://courses.cs.washington.edu/courses/cse154/). Use its language, DOM, service, and database sequence as a comparison for course pacing.
11. Harvard CS50, [HTML, CSS, JavaScript](https://cs50.harvard.edu/college/2026/fall/weeks/html/). Use it as a compact comparison for variables, control flow, and events after prior programming foundations.
12. University of Helsinki, [Full Stack Open: JavaScript](https://fullstackopen.com/en/part1/java_script/). Use it as an exercise-rich bridge toward React after completing this chapter's foundations.
13. Marijn Haverbeke, [Eloquent JavaScript, 4th edition](https://eloquentjavascript.net/). Use Chapters 1-6 for additional language practice.
14. Axel Rauschmayer, [Exploring JavaScript](https://exploringjs.com/js/). Use it as an optional precise language companion after the first reading.
15. MDN, [Loops and iteration](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Loops_and_iteration). Use it to compare `for`, `while`, `do...while`, `for...of`, and `for...in` against the operation being expressed.
16. MDN, [`var` statement](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/var). Use it to verify function scope, initialization, redeclaration, and global-script behavior in legacy code.
17. MDN, [Functions](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions). Use it for parameter forms, return behavior, first-class function values, and advanced callable boundaries.
18. MDN, [Array](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array). Use it to check current mutating, copying, iterative, searching, and ordering methods.
19. Stanford University, [CS142 JavaScript Basics](https://web.stanford.edu/class/cs142/lectures/JavaScriptBasics.pdf). Use its progression from operators and functions to objects as a compact review. Consult the current language specification rather than relying on the slides for modern declaration guidance.
20. MDN, [Number.isSafeInteger()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/isSafeInteger) and [JSON.parse()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON/parse). Use them to distinguish successful conversion from exact representation and an application's own input policy.
21. MDN, [Temporal](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal). Use the overview and compatibility notes when choosing date and time facilities beyond this session.
22. [The Modern JavaScript Tutorial](https://javascript.info/) and [GeeksforGeeks JavaScript tutorial](https://www.geeksforgeeks.org/javascript/javascript-tutorial/). Use their examples for further practice and consult the language specification for exact semantics.
23. [The structured clone algorithm](https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API/Structured_clone_algorithm) and [Object.defineProperty()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/defineProperty). Check what a snapshot preserves and which rules an own property carries.
24. [Exploring JavaScript, synchronous iteration](https://exploringjs.com/js/book/ch_sync-iteration.html) and [MDN's typed arrays guide](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Typed_arrays). Follow an iterator one step at a time and compare views over a byte buffer.
25. [Unicode Normalization Forms](https://www.unicode.org/reports/tr15/) and [locale-sensitive lowercasing](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/toLocaleLowerCase). Check canonical equivalence separately from casing.
26. [Date and time string format](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date#date_time_string_format) and [formatToParts()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/DateTimeFormat/formatToParts). Compare what is accepted at input with what gets displayed.
27. [JSON data interchange format](https://www.rfc-editor.org/rfc/rfc8259) and [JSON.stringify()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON/stringify). Compare what the interchange format can express with the values JavaScript serializes.
28. [Named capturing groups](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Named_capturing_group), [matchAll()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/matchAll), and [lastIndex](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/lastIndex). Use these to compare a single extraction with a sequence of searches.
29. [MDN JavaScript modules](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules) and [ECMAScript scripts and modules](https://tc39.es/ecma262/multipage/ecmascript-language-scripts-and-modules.html). Compare browser loading and import syntax with the language's linking and evaluation rules.
30. [Harvard CS50, Algorithms](https://cs50.harvard.edu/x/notes/3/#recursion), [Eloquent JavaScript, Functions](https://eloquentjavascript.net/03_functions.html), and [MDN's call-stack error reference](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Too_much_recursion). Compare base cases and recursive progress, then examine the errors produced by excessive call depth.
31. [MDN Number.EPSILON](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/EPSILON), [BigInt](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/BigInt), and [Intl.NumberFormat.format()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat/format). Compare binary precision, exact integer calculation, and locale-aware output.
32. [MDN private elements](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Classes/Private_elements) and [getters](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions/get). Compare private state with properties that can be discovered through ordinary object operations.
33. [Harvard CS50, Algorithms](https://cs50.harvard.edu/x/notes/3/) and [MDN on sort](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/sort) and [toSorted](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/toSorted). Compare the sorting problem with the JavaScript callback and return-value contracts.
34. [MDN on Set](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Set) and the [ECMAScript keyed collections specification](https://tc39.es/ecma262/multipage/keyed-collections.html#sec-set-objects). Check set membership, directional differences, and the iteration order of intersections.
35. [MDN on error causes](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/cause), [MDN on try, catch, and finally](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/try...catch), and [Eloquent JavaScript, Bugs and Errors](https://eloquentjavascript.net/08_error.html). Follow a failure through recovery, rethrowing, and cleanup.
36. [MIT Software Construction, Testing](https://web.mit.edu/6.031/www/sp21/classes/03-testing/) and the [Node.js test runner](https://nodejs.org/api/test.html). Review input partitions and boundary values, then use named test cases to exercise the contract.
37. [MDN JavaScript closures](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Closures), [MDN for statement](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/for), and [Cornell's environment model notes](https://courses.cs.cornell.edu/cs3110/2021sp/textbook/interp/lambda_env_model.html). Follow a closure's defining environment, then examine JavaScript's per-iteration loop bindings.

## What changes often?

Core value, control-flow, function, array, and object semantics are stable.
New ECMAScript editions add capabilities, Node.js download versions, diagnostics,
and test-runner features evolve, and browser or editor interfaces change. Always
use the latest available Node.js 26 LTS patch compatible with the course engine
constraint. Technical review date: **16 December 2026**.

## Instructor teaching guide

### Suggested twelve-to-fourteen-hour sequence

1. Tool roles, installation verification, folders, and terminals, 45 minutes.
2. First Node.js and browser programs with evidence, 45 minutes.
3. Runtime boundary, values, bindings, and expressions, 55 minutes.
4. Operators, equality, conversion, branches, and trace tables, 60 minutes.
5. `const`, `let`, legacy `var`, declaration timing, and scope comparison, 55 minutes.
6. `for...of`, counted `for`, `while`, `do...while`, exit reasoning, and loop tracing, 75 minutes.
7. Parameters, defaults, rest, destructuring, return shapes, call forms, and scope, 90 minutes.
8. Arrays, practical manipulation, identity, copying, searching, and transformations, 85 minutes.
9. Errors, tests, and debugging demonstration, 35 minutes.
10. Call stack, temporal dead zone, closures, and first-class functions, 65 minutes.
11. `this`, prototypes, and classes, 65 minutes.
12. Maps, sets, iteration, JSON, Unicode, dates, and regular expressions, 80 minutes.
13. Modules, strict mode, memory, and the Chapters 5-7 boundary, 50 minutes.
14. Guided laboratory, mastery extension, and evidence review, 150 minutes.

### Demonstrations that expose misconceptions

- Run `typeof document` in browser and Node.js to separate language from host.
- Reassign a `const`, then mutate a property of a `const` object.
- Read a `var` before assignment, compare it with the temporal dead zone, and then show why an `if` block does not contain `var`.
- Compare `0`, `"0"`, `false`, an empty string, and an empty array under strict comparison and conditions.
- Step through `eventStatus()` at 0, 10, and 11 seats.
- Trace the same three-value collection through `for...of`, counted `for`, `while`, and `do...while`; require a termination argument for each.
- Call one function directly, as a method, as a callback, and through `call()`; compare arguments, `this`, and return shape.
- Copy an array with spread, mutate a nested object, and observe shallow sharing.
- Break one assertion and read actual, expected, operator, and stack evidence.
- Call two closure factories and show that their captured bindings are independent.
- Detach a method, observe its lost receiver, and compare an explicit parameter with `bind()`.
- Trace an own-property miss through a prototype and then shadow the property.
- Compare `sort()` and `toSorted()` while another binding observes the source array.
- Parse valid JSON containing an invalid domain type and require a second validation step.

### Assessment and inclusion

Accept a trace table, spoken walkthrough, or debugger-step recording as formative
evidence when these demonstrate the same reasoning. Provide code as text rather
than images, allow additional time for syntax entry, and grade contract reasoning
separately from typing speed. A complete submission must still pass the same
behavioral tests and explain one failure repair.
