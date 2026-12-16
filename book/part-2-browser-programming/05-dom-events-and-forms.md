# Session 5 - The Document Object Model, Events, and Forms

Chapter 4 taught the JavaScript language without pretending that JavaScript and
the browser are the same thing. We can now cross that boundary deliberately.
The browser gives JavaScript a live representation of the page, reports user and
system activity as events, and implements the behavior of forms. Together these
facilities turn the Campus Hub document into an interactive application.

This chapter starts with one visible paragraph and one button, then develops the
same ideas into a searchable event explorer. The progression matters. A student
who can explain each small boundary—source markup to live document, event to state,
state to rendering, and form control to validated data—can later reason about a
framework such as React instead of merely memorizing its syntax.

## Session map

Table 5.1 moves from observation to a tested feature. Each phase asks students
to state what they expect before using the browser to gather evidence.

**Table 5.1 - Session 5 learning sequence and inspectable evidence**

| Phase | Central question | Evidence |
|---|---|---|
| Observe | What page does JavaScript actually interact with? | Source HTML is compared with the live Document Object Model |
| Select and change | How does code find and update the intended element? | A selector, null check, and safe mutation produce a visible result |
| Model | Where should application state live? | One state object is transformed into a repeatable rendering |
| Respond | How does the browser report interaction? | Event properties and the propagation path are inspected |
| Collect | How does a form become structured data? | Named controls appear in `FormData` |
| Validate | How are useful and accessible errors reported? | Native constraints and custom messages are tested with keyboard and screen-reader-oriented evidence |
| Engineer | How do larger interfaces remain predictable and efficient? | DOM work is batched, observed, and contained behind explicit component boundaries |
| Verify | How do we know behavior remains correct? | Pure model tests pass and browser output is inspected |

Follow one student through the chapter. She opens Campus Hub, finds a lecture, saves it,
and then narrows the list with a form. Each action raises a different question. Which
object represents what she sees? Which event records her action? Which values belong to the
application, and which are merely displayed? Keep those questions beside you in the lab. A
single symptom, such as an unchanged counter, can have a different cause at each stage.

## Prerequisites

Complete Chapters 2–4 or be able to read semantic HyperText Markup Language
(HTML), elementary Cascading Style Sheets (CSS), and JavaScript functions,
arrays, objects, modules, and tests. Work from the
repository root—the folder that contains `package.json`. Chapter 0 explains how
to find that folder and how to distinguish a server terminal from an ordinary
command terminal.

Before starting, open the Campus Hub page from the preceding chapter and find one heading
in the browser's Elements panel. Then find that heading in the HTML file in your editor. If
you can point to the source line and the corresponding element in the panel, you have the
two starting views for this session. Keep the editor and browser open side by side.

## Learning outcomes

After this chapter, you should be able to:

1. distinguish HTML source text from the browser's live Document Object Model (DOM);
2. explain the roles of `window`, `document`, nodes, elements, and text nodes;
3. select elements with CSS selectors and handle a missing result safely;
4. traverse nearby elements without depending on a fragile page shape;
5. update text, attributes, properties, classes, and data attributes deliberately;
6. create, clone, insert, replace, and remove nodes;
7. choose `textContent` instead of `innerHTML` for untrusted plain text;
8. keep application state separate from its rendered representation;
9. explain event dispatch, capture, target, and bubble phases;
10. distinguish `event.target` from `event.currentTarget`;
11. use default prevention and propagation control only for their actual purposes;
12. apply event delegation to dynamic collections;
13. remove listeners or use an abort signal when their lifetime ends;
14. read form controls with `FormData` and interpret successful controls;
15. use native constraint validation and add custom validation accessibly;
16. preserve server-side validation as the final trust boundary;
17. provide visible, programmatic, and focus-aware feedback;
18. explain progressive enhancement and the consequences of disabled JavaScript;
19. debug DOM and event behavior with browser developer tools; and
20. build and test the interactive Campus Hub event explorer;
21. separate DOM reads from writes to avoid repeated synchronous layout work;
22. use `MutationObserver` when code must observe changes made outside its own state model;
23. explain light DOM, shadow DOM, event retargeting, and the purpose of custom elements;
24. choose events that preserve native keyboard, pointer, form, and assistive-technology behavior; and
25. explain form ownership, reset, serialization encoding, and file-input boundaries.

By the end, be prepared to explain a no-op as well as a successful interaction. For
example, trace why an invalid submission never enters a submit handler, or why filtering a
saved event out of view leaves the saved count unchanged. In each case, identify the
browser signal, the application state, and the evidence visible to a user.

---

# 1. From HTML source to a live document

Consider this source file:

```html
<p id="status">Three events are available.</p>
```

On disk it is a sequence of characters written in **HyperText Markup Language
(HTML)**. The browser parses those characters and creates objects connected as a
tree. JavaScript interacts with those objects, not directly with the bytes in
the file. This object system is the **Document Object Model (DOM)**. “Document”
refers to the loaded page; “object model” means that its parts are exposed as
objects with properties and methods. A browser application programming
interface (API) is the set of properties and methods that browser objects make
available to JavaScript.

Figure 5.1 follows one source fragment into its live representation and then
back to pixels. A DOM change can alter what the user sees, but it does not rewrite
the original HTML file on disk.

<!-- figure:dom-source-live-tree -->

The browser starts with characters, such as the angle brackets in an opening tag. The HTML
parser interprets those characters and creates objects in memory. JavaScript can then
change those objects while the downloaded source stays the same. This is why reopening the
original file in an editor and inspecting the running page answer different questions. In a
table, for example, a parser can create a `tbody` around rows written directly inside
`table`. The Elements panel reveals the resulting parent, which is the one selectors
actually query.

## 1.1 The important browser objects

The browser exposes several related objects. They are not interchangeable.
Table 5.2 shows both what each object represents and the work it supports.

**Table 5.2 - Browser objects and their responsibilities**

| Name | Meaning | Example responsibility |
|---|---|---|
| `window` | The browsing context's global object | viewport, timers, location, global events |
| `document` | The loaded HTML document | select and create document nodes |
| `Node` | The general tree-object interface | parent/child relationships, removal |
| `Element` | A node created from an element such as `<button>` | attributes, classes, selector matching |
| `HTMLElement` | HTML-specific element behavior | `hidden`, `dataset`, focus behavior |
| `Text` | Character data inside an element | the words displayed inside a paragraph |

The rows also express an inheritance relationship: an
`HTMLElement` is an `Element`, and an `Element` is a `Node`; a `Text` object is
also a `Node`, but it is not an element.

An element is a node, but not every node is an element. Text and comments are
nodes too. This explains why `childNodes` may include whitespace text nodes while
`children` contains only element children. Figure 5.2 shows the useful
specialization rather than suggesting that these are unrelated object types.

<!-- figure:dom-interface-map -->

`document` is the document node. In an HTML document, `document.documentElement` is the
root element, ordinarily `<html>`. The doctype belongs to the document, and the head and
body belong to the root element. A text node can be the child of a paragraph. Consequently,
a method that accepts text and nodes, such as `append()` on an element, can put text beside
child elements. An element selector such as `querySelector("p")` returns the paragraph
itself. This difference becomes important when you traverse indentation and line breaks in
Section 2.1.

## 1.2 Source, DOM, and rendered page can differ

The parser may repair invalid nesting. Browser extensions may insert nodes.
JavaScript may change the tree after loading. Therefore:

- **View page source** shows the received source text;
- the **Elements** panel shows the current DOM; and
- the page viewport shows the current visual rendering.

When debugging, first decide which of these three kinds of evidence answers your
question. Looking only at source cannot explain a node created later by
JavaScript.

Open Elements and select a visible heading. In the Styles panel temporarily clear a
checkbox next to a declaration, or temporarily add `display: none` to that element. Its box
disappears from the rendered page, and the element is still selectable in the tree. Undo
the edit. Now edit the heading's text in Elements. The screen changes, and reloading
restores the downloaded markup. For a third view, inspect the heading in the Accessibility
panel when your browser offers one. Its computed role and name describe what assistive
technology can encounter.

## 1.3 What the parser does, and when the document is ready

The browser reads HTML in order. It recognizes a start tag, creates an element
object, attaches it at the correct point in the tree, and continues through the
document. Text between tags becomes text nodes. A closing tag changes where new
nodes will be attached. This is why the page source is not a screenshot: it is
input to a parsing process that produces a structured tree.

The parser also encounters other resources. A stylesheet may affect when the
browser can paint useful output; an ordinary script can pause parsing while it
is fetched and run. A script marked `defer` waits until parsing is complete,
then runs before the `DOMContentLoaded` event. A module script is deferred by
default. The `load` event waits for more dependent resources, such as images, so
it is later than needed for ordinary DOM selection.

`document.readyState` gives you three checkpoints. While it reads `loading`, parsing is
still under way. At `interactive`, the parser has finished and deferred or module scripts
may still be completing the work that precedes `DOMContentLoaded`. At `complete`, the
document's load processing has reached its final state. A stylesheet can delay the
execution of a script that waits for it, indirectly delaying `DOMContentLoaded`. When the
question is whether the controls exist, check the parse or script checkpoint. When the
question is whether an individual image loaded, inspect that image's request or load state.

## 1.4 When can a script safely select the document?

This book loads application modules in the document head with `type="module"`:

```html
<script type="module" src="app.js"></script>
```

Module scripts are deferred: the browser finishes parsing the document before
executing them. The elements in the body therefore exist when `app.js` runs. A
classic script loaded in the head without `defer` can run before later elements
exist. Another valid option is to register a `DOMContentLoaded` listener when a
script may be loaded at different points. Do not add both a defer strategy and
a readiness listener without a reason; one clear loading contract is easier to
understand.

A script loaded on demand can arrive after `DOMContentLoaded`. Give that script two paths.
If `document.readyState === "loading"`, register a one-time `DOMContentLoaded` listener.
Otherwise, call the initializer immediately. In the usual deferred script used by the lab,
the document is already parsed, so the script can initialize directly. Decide separately
how many times initialization may run. When revisiting a view or mounting a component again
is possible, remove its earlier listeners as part of teardown or guard against a second
registration.

---

# 2. Select and traverse elements

`document.querySelector()` accepts a CSS selector and returns the first matching
element, or `null` when no match exists.

```js
const status = document.querySelector("#status");

if (!status) {
  throw new Error("Expected #status in the document.");
}
```

The check is not ceremonial. A renamed `id`, wrong page, or script-loading error
can produce `null`; the explicit error identifies the broken HTML–JavaScript
contract close to its cause. Optional chaining such as `status?.remove()` is
appropriate only when absence is genuinely acceptable.

`document.querySelectorAll()` returns a static `NodeList` of all current matches.
“Static” means that a later matching element is not silently added to that
already returned list. Convert only when an array operation is needed:

```js
const cards = [...document.querySelectorAll(".event-card")];
const fullCards = cards.filter((card) => card.dataset.remaining === "0");
```

`getElementById("status")` is also clear for one identifier. Consistency and
readability matter more than inventing a performance competition for a small
page.

Selectors can be scoped to an element instead of the whole document:

```js
const cards = eventList.querySelectorAll(".event-card");
```

This searches descendants of `eventList`, which reduces accidental matches in
another part of the page. A selector is a contract with the markup. If the HTML
class is renamed, the JavaScript selector must be reviewed. Prefer a stable
identifier or data attribute when it better describes the behavior than a class
whose name exists only for visual styling.

Distinguish a failed match from a malformed query. A valid `querySelector("#missing")`
returns `null` if the identifier is absent. A malformed selector such as `"["` throws a
`SyntaxError`. If a particular element is essential, report the missing element when you
initialize the page. If matching an identifier that comes from data, use `CSS.escape()`
before interpolating it into a selector, or compare known elements' `dataset` values as
plain strings. Scope the query to the card or container you intend to work with so that
repeated card markup remains predictable.

## 2.1 Move through a local relationship

Selectors find elements from a root. Traversal moves from an element already in
hand:

- `closest(selector)` searches the element and then its ancestors;
- `matches(selector)` asks whether the element itself matches;
- `parentElement`, `children`, `firstElementChild`, `nextElementSibling`, and
  `previousElementSibling` express structural relationships.

Prefer a relationship that states intent:

```js
const card = saveButton.closest("[data-event-id]");
```

Avoid brittle chains such as `parentElement.parentElement.children[1]`. A small
HTML wrapper change would break that chain even though the meaningful
“containing event card” relationship remained intact.

For a one-time lookup, `querySelectorAll()` is often preferable to a live
collection because the result is a stable snapshot. If the interface changes,
query again when you need current matches. This distinction matters when you
loop over elements while adding or removing them: a live collection can change
under the loop, while a static list retains the matches it captured.

A static `NodeList` preserves the selection's membership at the time of the query. It holds
references to the selected objects, so a later text change on one of those objects is
visible through the earlier list. A live collection recalculates membership after a change.
If a loop removes the item at index 0 of a three-item live collection, the former item at
index 1 moves to index 0. Advancing the loop to index 1 now skips it. Create an array with
`Array.from(collection)` before deleting, or repeatedly remove the first remaining element.
Use `firstElementChild` to skip whitespace nodes and `firstChild` when every node matters.

---

# 3. Read and change the DOM safely

Finding an object does nothing visible by itself. A program must read or change
the appropriate interface.

Start each update by naming the kind of value you are writing. An event title is text. The
selected category is control state. The destination of a registration link is a URL. The
template contains the document structure. Once you have named the value, the operation
follows naturally. Set the title as text, set the form property, resolve and check the
destination, or clone the template.

## 3.1 Text, HTML, and security

Use `textContent` for plain text:

```js
status.textContent = "Showing 2 matching events.";
```

The browser treats the assigned characters as text. By contrast, `innerHTML`
parses a string as markup. If that string contains untrusted data, an attacker
may introduce dangerous elements or attributes; this is a common route to
Document Object Model cross-site scripting (DOM XSS), a form of cross-site
scripting (XSS). Figure 5.3 contrasts the two data paths.

<!-- figure:safe-dom-content -->

Use `innerHTML` only when HTML parsing is genuinely required and the markup is
trusted or correctly sanitized with a reviewed sanitizer. Escaping one or two
characters by hand is not a general sanitizer.

Try setting a status element's `textContent` to the string `"<em>Design studio</em>"`. The
angle brackets appear as characters. An external registration link needs a different check.
Resolve a candidate URL against the appropriate base, confirm its protocol is allowed, and
decide which hosts make sense for the feature before assigning the link. Constructing the
element with DOM methods controls how document structure is created. The destination policy
controls where the link can take a user.

## 3.2 Attributes and properties are related, not identical

HTML attributes provide initial declarative information. DOM properties expose
current object state. For a checkbox, `getAttribute("checked")` describes whether
the attribute exists in markup, while `checkbox.checked` reports the current
checked state after user interaction.

```js
checkbox.checked = true;                 // current state
button.setAttribute("aria-pressed", "true"); // expose the current pressed state
```

Use dedicated properties when they express the state accurately. Use
`setAttribute`, `getAttribute`, `hasAttribute`, and `removeAttribute` when the
attribute itself is the intended interface. The `aria-pressed` attribute is
part of Accessible Rich Internet Applications (ARIA), which provides
accessibility semantics when native HTML alone does not express a control's
state.

HTML boolean attributes are true when present. For a button, both `disabled` and
`disabled="false"` mark it as disabled. To enable that button from JavaScript, assign
`button.disabled = false` or remove the attribute. The string `"false"` is appropriate for
an Accessible Rich Internet Applications (ARIA) state such as `aria-pressed`, where it is a
defined value. Before changing an unfamiliar attribute, check whether it is boolean,
enumerated, or a free-form string.

## 3.3 Classes, visibility, and data attributes

`classList` changes named presentation states without rebuilding the entire
class string:

```js
card.classList.toggle("event-card--saved", isSaved);
panel.hidden = !isOpen;
card.dataset.eventId = event.id;
```

`dataset.eventId` corresponds to `data-event-id`. Data attributes are useful for
stable identifiers or small declarative metadata. They are strings, visible to
the client, and not secure storage. Do not put secrets or authoritative prices
in them.

Direct `style` assignments create inline styles and are appropriate for values
that are truly calculated at runtime. Prefer classes for named visual states so
CSS retains responsibility for presentation.

Decide separately whether visitors should see a region, whether they should operate it, and
whether assistive technology should expose it. The usual `hidden` state removes a region
from presentation. `aria-hidden="true"` affects accessibility exposure and is unsafe on a
subtree containing controls that can still receive focus. An `inert` subtree is unavailable
for focus and user interaction and is excluded from the accessibility tree. If a collapsing
panel contains the active control, return focus to its visible toggle. Check the result
with Tab in addition to looking at the screen.

## 3.4 Create, clone, insert, replace, and remove

The browser can construct nodes one at a time:

```js
const item = document.createElement("li");
item.textContent = "Robotics night";
eventList.append(item);
```

For repeated, semantically rich markup, an HTML `<template>` keeps the structure
readable and inert until cloned:

```js
const fragment = cardTemplate.content.cloneNode(true);
fragment.querySelector(".event-card__title").textContent = event.title;
eventList.append(fragment);
```

`append` adds content, `prepend` adds it first, `before` and `after` place
siblings, `replaceChildren` deliberately replaces a container's content, and
`remove` detaches a node. A `DocumentFragment` groups work without introducing
an unwanted wrapper element.

Moving an existing element with `append()` moves that same object; it does not
make a copy. Use `cloneNode(true)` when a deep copy is intended, and remember
that copying an `id` can create duplicate identifiers. A `<template>` avoids
showing its contents before cloning. When populating a clone, check that the
expected descendants exist just as you would for elements in the main document.

A clone gets copies of markup and descendant nodes. Registrations made with
`addEventListener()` stay with the original objects. This is one reason a single listener
on the list can serve cloned cards. When cloning a template with identifiers, check
references such as a label's `for` and each `aria-describedby`. They must point to the
intended unique element after insertion. Appending a `DocumentFragment` moves its children
into the destination, leaving the fragment empty. Keep a reference to a child before
inserting if you plan to inspect that particular node afterward.

## 3.5 Attributes, properties, and form-control state in practice

The attribute/property distinction becomes especially visible in controls. A
text input's `value` property is its current value, while its markup attribute
supplies the initial value. After a user types, reading the attribute may still
return the old text. Read the property for current input.

Likewise, `disabled` and `readOnly` are not interchangeable. A disabled control
cannot be interacted with and is generally omitted from form submission. A
read-only text control can still receive focus and its value can be submitted.
Use the state that matches the interaction you intend, not merely the one that
looks convenient.

An unchecked box can still have a `checked` attribute in the markup if the user cleared a
default selection. Read its current `checked` property to know what the user chose. Read
`defaultChecked` to predict the state after a normal form reset. In a number input,
`valueAsNumber` yields `NaN` for an empty value and the number zero for a valid input of
`0`. Keep those cases separate. In the Console, compare the property, the attribute, and
`new FormData(form)` before and after changing the control.

---

# 4. State first, rendering second

An interactive application needs to remember facts that are not merely visual:
the current search query, selected category, availability filter, and saved
event identifiers. These facts form **application state**.

```js
let state = {
  query: "",
  category: "all",
  availableOnly: false,
  savedIds: new Set(),
};
```

The page is a representation of that state. Treating CSS classes or displayed
words as the only source of truth makes behavior hard to predict. Instead, an
event produces new state and `render()` makes the DOM agree with it. Figure 5.4
shows the loop. All arrows are used together; they are not alternative modes.

<!-- figure:state-render-loop -->

```js
function render() {
  const visible = deriveVisibleEvents(events, state);
  eventList.replaceChildren(...visible.map(createEventCard));
  savedCount.textContent = String(state.savedIds.size);
}
```

An effective render is **idempotent** for the same state: calling it twice should
not duplicate cards or invent new state. Pure functions such as
`deriveVisibleEvents(events, state)` are especially testable because they do not
need a browser.

Rebuilding a short teaching list is clear and acceptable. Very large interfaces
may preserve and update identified nodes to reduce work and protect focus,
selection, and media state. Frameworks automate parts of that reconciliation;
they do not remove the underlying state-and-render reasoning.

This model separates three questions. The **event handler** identifies what
happened, the **state transition** records the new fact, and the **rendering
function** derives what should be visible. Saving an event changes the saved
identifier set; filtering asks whether an event belongs in the current results;
rendering creates the cards and count. Keeping these jobs distinct makes the
application easier to test and prevents a CSS class from becoming the only
record of important application data.

An event's identifier answers which event is saved. A DOM node answers which particular
button is in the document at this instant. They have different lifetimes. Rebuilding the
list can create an equivalent button for the same event, complete with the correct label
and pressed state. The old button is detached, so focus must be considered explicitly. Take
the identifier before replacement, find the corresponding action afterward, and restore it
when appropriate. If the action disappears, choose a stable control that makes sense for
the operation. Leave the focus in the filter input when it is already there. Figure 5.14
follows this sequence through two different button objects.

---

# 5. Events: how the browser reports activity

An **event** is an object describing an occurrence: a pointer activation, key
press, changed form value, submitted form, completed resource, or many other
conditions. Code registers a listener rather than repeatedly asking whether the
occurrence happened.

```js
saveButton.addEventListener("click", (event) => {
  console.log(event.type);
});
```

The browser calls the listener later and supplies the event object. This is
event-driven execution: registration happens now; invocation happens when the
event is dispatched.

Read an event registration as a complete sentence. The object before `addEventListener()`
says where you listen. The event name says what you are listening for. The callback says
what work to do when the event reaches that object. If a click seems to do nothing, first
check which of these three facts is wrong. A handler can be registered successfully for the
wrong element or event type.

## 5.1 Target, current target, and propagation

When a user activates a button nested inside a card, the event is dispatched
along a path. It travels down in the **capture phase**, reaches the **target
phase**, and normally travels back up in the **bubble phase**. Figure 5.5 follows
one click; it is a single dispatch with phases, not three separate clicks.

<!-- figure:event-propagation -->

- `event.target` is the deepest object from which the event was dispatched.
- `event.currentTarget` is the object whose listener is currently running.

The two can differ when an ancestor listens for bubbled events. Prefer
`currentTarget` in a listener attached directly to the intended control; use
`target` carefully when implementing delegation.

Some events do not bubble in the same way. `focus` and `blur`, for example, have
bubbling alternatives `focusin` and `focusout`. A shadow tree can also retarget
events; `event.composedPath()` exposes the propagation path permitted across
that boundary.

Imagine a text label wrapped in a `span` inside a Save button. The click can start at the
span, pass through the button, and reach the list's bubble listener. Reading
`currentTarget` in that listener identifies the list every time. Save a reference to that
list or the values you need before awaiting other work, because `currentTarget` becomes
`null` once dispatch has ended. Event properties also answer separate questions. `bubbles`
controls the ordinary ascent through ancestors, and `composed` concerns crossing a shadow
boundary.

## 5.2 Listener options and lifetime

The third argument to `addEventListener` can be an options object:

```js
const controller = new AbortController();

window.addEventListener("resize", updateLayout, {
  passive: true,
  signal: controller.signal,
});

controller.abort(); // removes listeners using this signal
```

- `capture: true` listens during capture;
- `once: true` removes the listener after its first invocation;
- `passive: true` promises not to call `preventDefault()` in that listener;
- `signal` ties listener lifetime to an `AbortController`.

Alternatively, call `removeEventListener` with the same event type, function
reference, and capture setting. Removing obsolete listeners avoids duplicated
behavior and prevents detached interface objects from being retained needlessly.

Use `once` for a genuine one-time observation, such as recording the first activation in a
demonstration. When removing a listener by hand, pass the same callback reference and
capture setting you used when registering it. A newly written arrow function with the same
body is a different reference. For a view with several listeners, a fresh `AbortController`
for each mount lets one call to `abort()` remove the whole group when the view is closed.
Keep listeners that need to cancel a default action out of passive registrations.

## 5.3 Three methods that solve different problems

`event.preventDefault()` cancels a cancelable browser default, such as form
navigation. It does not stop bubbling. `event.stopPropagation()` stops the event
from continuing along the propagation path. `event.stopImmediatePropagation()`
also prevents later listeners on the same object from running. Broad propagation
stops can hide events from other components and analytics; use them only when
the interaction contract requires it.

Predict two outcomes before running an experiment. Which listeners will still run, and will
the browser still take the default action? For a cancelable event, `preventDefault()`
changes the second answer while the event can still be canceled. `stopPropagation()`
prevents travel to further objects. Other listeners on the same object can still run.
`stopImmediatePropagation()` also prevents those later listeners. Make the cancellation
decision inside the synchronous part of the handler. A continuation after `await` can
arrive after the browser has already proceeded.

## 5.4 Event delegation

Cards can be replaced during every render. Attaching a listener to every new
button would require repeated setup. Instead, attach one listener to their
stable container and identify the relevant bubbled event.

```js
eventList.addEventListener("click", (event) => {
  const button = event.target.closest(".event-card__save");
  if (!button || !eventList.contains(button)) return;

  const card = button.closest("[data-event-id]");
  if (!card) return;
  save(card.dataset.eventId);
});
```

Figure 5.6 shows that delegation uses propagation plus a selector; it is not a
special browser event type.

<!-- figure:event-delegation -->

The containment check matters when a listener can observe a match nested inside
another component. Delegation works best for a collection with shared behavior.
Direct listeners remain simpler for one stable control.

Work inward from the delegation boundary. First establish that `event.target` is an
`Element` before calling `closest()`. Then find the matching control and check that it
belongs to the list. `closest()` can search above the list as well as inside it. In a more
complex view with nested lists, also check which list owns the matching action. In Campus
Hub, a click on text within a Save button and a click on its icon should identify the same
event. A click on the card heading should leave the saved set unchanged.

## 5.5 Choose the event that represents the user's intent

`click` represents activation and works for a native button with pointer and
keyboard input. Do not recreate button keyboard behavior on a `<div>`.
`input` reports value changes as they occur; `change` usually reports a committed
change. `submit` belongs on the form and covers button activation and Enter-key
submission. Pointer events unify mouse, pen, and touch input where coordinates or
gestures are genuinely needed. Keyboard listeners are appropriate for
keyboard-specific commands, not as a substitute for semantic controls.

For text input, `input` usually fires as the value changes. `change` generally
fires when a value is committed, which can be later for text fields. A user
typing with an input method editor (IME) may produce composition events while
forming one character. Avoid treating every intermediate composition string as
a finished search if that would disrupt the user. For ordinary small filters,
`input` is appropriate, but test the expected interaction with the input
methods your audience uses.

JavaScript can also dispatch a `CustomEvent` to communicate a meaningful
application event between components. A custom event is not a substitute for a
native `submit` or `click` when one already describes the user action. When you
create a custom event, decide whether it should bubble and what data belongs in
its `detail` field. Document event names and payload shapes as carefully as any
other interface.

For a search field, `input` reports edits such as typing and pasting. `change` reports a
committed value, with timing dependent on the control. A native button's `click` also
represents activation from the keyboard. Some writing systems compose characters over
several steps using an input method editor (IME). If intermediate text would produce
distracting results, check `event.isComposing` and update when composition finishes.
Assigning to `input.value` in JavaScript does not itself fire an `input` event. In a
program-controlled update, call the same state-update function you use for edits.

---

# 6. Forms turn controls into data

A form is more than a visual grouping. It defines controls, names, values,
validation constraints, and a submission contract. JavaScript should cooperate
with this native model.

```html
<form id="event-filter">
  <label for="query">Search events</label>
  <input id="query" name="query" type="search">

  <label>
    <input name="availableOnly" type="checkbox">
    Show events with seats
  </label>
  <button type="submit">Apply filters</button>
</form>
```

The `id` connects the label to the input. The `name` identifies submitted data.
An input without a name can still appear on screen but normally contributes no
entry to form submission.

The label relationship is functional, not decorative. Clicking a label usually
focuses its control, and assistive technology can announce the control's name.
For related choices, use `<fieldset>` with a `<legend>` so the group has a
programmatic name. A placeholder is not a replacement for a visible label: it
can disappear while the user types and may have insufficient contrast.

Read a field in four ways. The label tells the person what to enter. The control's `id`
lets a label or script identify it. Its `name` supplies the key contributed to form data.
Its current value supplies the corresponding data. A field can be associated with a form by
its `form` attribute even when located elsewhere in the document. Give auxiliary buttons
`type="button"` and make the intended submit controls explicit with `type="submit"`.

## 6.1 Read successful controls with FormData

```js
const data = new FormData(filterForm);
const query = String(data.get("query") ?? "");
const availableOnly = data.get("availableOnly") === "on";
```

`FormData` follows the browser's form rules. Generally, enabled named controls
are **successful controls**. An unchecked checkbox contributes no entry; controls
inside a disabled fieldset generally do not contribute; multiple controls may
share a name, so use `getAll()` where multiple values are expected. File inputs
produce `File` objects rather than ordinary strings.

The submit button used to submit a form can contribute its own name and value.
Modern event handling can construct `new FormData(form, event.submitter)` when
that distinction matters.

**Table 5.3 - Common form controls and the entries they contribute**

| Markup and current state | Typical `FormData` result | Teaching point |
|---|---|---|
| `<input name="query" value="robot">` | `query` -> `"robot"` | A text value is serialized as text. |
| Checked checkbox named `availableOnly` | `availableOnly` -> `"on"`, unless a `value` is specified | A checkbox contributes only when checked. |
| Unchecked checkbox with the same name | No `availableOnly` entry | Absence is not an empty string; interpret it deliberately. |
| Two checked controls named `topic` | Two `topic` entries | Use `getAll("topic")` to retain both. |
| `<select name="category">` | `category` -> selected option's value | The value can differ from the visible option label. |
| Disabled named control | Normally no entry | Disabled controls are not successful controls. |
| `<input type="file" name="poster">` | `poster` -> a `File` object | File data is not an ordinary text value. |

Table 5.3 describes common cases, not every rule in the HTML Standard. A form's
`method` and `action` define the normal submission destination and request
method. A `GET` form places successful values in the URL query, which is useful
for shareable searches and filters. A `POST` form sends values in the request
body and is normally used when an operation changes server state. `POST` is not
automatically private or secure; HTTPS and appropriate server controls still
matter. Do not put passwords, tokens, or private data in a `GET` query string,
where values can appear in history, logs, and copied URLs.

Try three cases with the same field name. An absent name gives `null` from `get()`. A named
empty text field can give the empty string. Repeated names, such as checked boxes for
several campus interests, give several entries. Use `getAll()` for the interests.
`Object.fromEntries()` retains only the last value for a repeated key. File controls can
contribute `File` objects with name, size, and type metadata, so decide whether fields are
text or files before normalizing them at the model boundary.

## 6.2 Handle submission at the form boundary

```js
filterForm.addEventListener("submit", (event) => {
  event.preventDefault();
  state = readFilterState();
  render();
});
```

Listening for one button's click would miss some submissions. A listener on
the form receives `submit` whether the browser started the attempt with the
keyboard, a button, or `requestSubmit()`, provided validation allows it to
continue. Calling `form.requestSubmit(button)` starts the submission algorithm
with a given submit button but does not click it. With no button argument,
`event.submitter` is null. The method does not pick the first button for you.
Direct `form.submit()` skips native constraint validation and the `submit`
event. Section 10.6 lets you observe each difference.

Inside a form, a `<button>` defaults to submit behavior unless its type is
specified. Write `type="submit"` for the form's main action and
`type="button"` for a control that should only perform a local action. This
small declaration prevents a save or expand button from unexpectedly
submitting the form.

Figure 5.7 shows the complete boundary. Native validation occurs before an
ordinary submit event. JavaScript may enhance the response, but the server must
validate again because clients can be modified or bypassed.

<!-- figure:form-submit-validation -->

A form with two submit buttons can express two intentions, such as previewing and
publishing. Read `event.submitter` to identify the button when an actual button initiated
the submission. Button settings such as `formaction`, `formmethod`, and `formnovalidate`
can override the form's default behavior for that attempt. To initiate the normal
validation and submit-event sequence from your script, use `requestSubmit()`. Pass the
button when its overrides or contributed name and value matter. Section 10.6 lets you
verify the difference with an event trace.

---

# 7. Validation that helps rather than punishes

HTML provides useful constraints: `required`, appropriate input types, `min`,
`max`, `minlength`, `maxlength`, `step`, and `pattern`. Use them when they express
the real rule.

```html
<label for="email">University email</label>
<input id="email" name="email" type="email" required
       aria-describedby="email-help email-error">
<p id="email-help">Use the address where confirmations should arrive.</p>
<p id="email-error"></p>
```

The Constraint Validation API exposes the result:

```js
if (!form.checkValidity()) {
  form.reportValidity();
}
```

`checkValidity()` checks and returns a Boolean. `reportValidity()` also asks the
browser to present its native feedback. Each control has `validity` flags such
as `valueMissing`, `typeMismatch`, `patternMismatch`, `tooShort`, and
`rangeOverflow`, plus a localized `validationMessage`.

An invalid control can fire `invalid` even though the form never fires
`submit`. Unlike `submit`, `invalid` does not bubble. Observe it on the
control itself, or register a capture listener on an ancestor on its event
path. In Figure 5.12 the input is inside the form, so a capture listener on
the form sees the input's event. An external control's `form` attribute
assigns ownership, not a new place in the document tree.

Plan validation at three points. Use declared browser constraints for basic checks such as
a required field. Add a client rule for relationships such as an ending time after a
starting time. When data crosses a network boundary, validate on the server before
accepting it. A field passing the browser checks is useful feedback to the user. The server
must still decide whether the request is internally consistent and acceptable for that
application.

## 7.1 Custom rules

Use `setCustomValidity(message)` when a real rule cannot be represented by
attributes. An empty string clears the custom error.

```js
function validateDateRange() {
  endDate.setCustomValidity("");
  if (startDate.value && endDate.value && endDate.value < startDate.value) {
    endDate.setCustomValidity("End date must not be earlier than start date.");
  }
}
```

Revalidate when either related value changes and before submission. Never leave
an obsolete custom message set after the user corrects the value.

Native constraints communicate common rules without requiring custom code.
`required` checks that a value is present; `type="email"` checks a
browser-defined email-like syntax, not whether an address exists or belongs to
the person. `min` and `max` constrain numeric or date values, while `step`
limits allowed increments. `pattern` uses a regular expression for a value's
expected shape. Choose constraints that describe the real rule, and explain any
rule the browser cannot infer.

When a control is invalid, inspect `validity.valid` and the specific flags
before choosing a message. The `invalid` event fires on invalid controls and
does not bubble in the ordinary way. During an attempted submission, the browser
may focus an invalid field and show native feedback before it dispatches the
form's `submit` event. If native messages are replaced, the application becomes
responsible for clear, accessible error text and predictable focus management.

Clear the custom error with `setCustomValidity("")` whenever the rule is satisfied.
Recompute it when either field in a relationship changes. For a script-driven update, run
the validation function after assigning the values. A stale custom message can stop the
browser at the constraint-checking stage, before the `submit` listener could clear it.
Inspect `willValidate`, `validity.customError`, and `validationMessage` together to find
out whether the control participates and which condition it reports.

## 7.2 Accessible error and status feedback

Color alone does not identify an error. Provide text that states what happened
and how to correct it. Associate field-specific help and errors with the control,
for example through `aria-describedby`. After an invalid submission, an error
summary can link to affected controls, and focus can move to the summary or first
invalid control when that movement is predictable and useful.

For results that update without navigation, a stable `role="status"` region can
announce a concise outcome:

```html
<p id="filter-status" role="status" aria-live="polite"></p>
```

Create the live region before the update and change its text afterward. Do not
announce every keystroke with a long message. Preserve the user's entered values
after an error. These practices support everyone, including keyboard users,
screen-reader users, people with low vision, and people correcting a simple typo.

Avoid moving focus after every live filter update. The status message can report
the result count while focus remains in the search field. When submission fails,
moving focus to an error summary can be useful because the user explicitly asked
to submit. These are different moments and deserve different focus behavior.

Client-side validation improves feedback; it is not a security boundary. The
server must validate authorization, data types, lengths, ranges, relationships,
and business rules using data it receives.

Give each message a job. A field description explains the expected format while a person is
filling it in. An error identifies the field and says how to recover. A status such as “3
events found” reports the result of an action and can be announced without moving focus.
Use stable identifiers to associate help and error text with the field. After an
unsuccessful attempt, place the error where the user can find it again. Verify the keyboard
route and, when available, listen with a screen reader for whether the message arrives at
the right time and is read only as often as intended.

---

# 8. Progressive enhancement and failure boundaries

**Progressive enhancement** begins with meaningful HTML and adds CSS and
JavaScript without making the underlying task unnecessarily dependent on them.
A real search form can submit to a server when JavaScript is unavailable, while
JavaScript can intercept the same submission for a faster in-page experience.
That baseline works only when the server's `action` actually implements the
search. An empty action on a static teaching server reloads the current document
with query parameters; it does not filter records by itself.

The Campus Hub teaching lab uses in-memory sample data, so interactive filtering
requires JavaScript. The solution includes a `<noscript>` explanation and
meaningful page structure, but this is a graceful explanation rather than a
fully working no-JavaScript search. A production version should either render
the initial events on the server and give the form a functioning server action,
or clearly state which feature requires scripting. In a production application,
decide explicitly which operations must work without client scripting and
design the server contract accordingly.

Treat the following as separate failure boundaries:

1. the HTML or JavaScript resource may fail to load;
2. a selector contract may no longer match;
3. data may have an unexpected shape;
4. a listener may run twice or not at all;
5. rendering may destroy focus or stale state may overwrite new state;
6. validation may reject valid input or accept unsafe input; and
7. an accessibility announcement may be absent or excessively noisy.

Specific boundaries lead to specific evidence and useful error messages.

Write down the baseline before adding JavaScript. Which links work with ordinary
navigation, and which form actions have a real destination? A static course server can
serve the files used in the exercise. A production fallback also needs a route that knows
how to handle the submitted values. Once you intercept a submission, the script is
responsible for showing progress and reporting a failure after cancellation. If the
operation writes data, tell the user what is known about its outcome before offering to
retry.

---

# 9. Guided laboratory: Campus Hub event explorer

The laboratory integrates DOM selection, state, rendering, delegation, forms,
accessibility, and pure-model tests. Figure 5.8 shows the completed browser
output. It is an evidence screenshot, not a conceptual illustration.

<!-- media:week-05-browser-output -->

Treat the laboratory as three small builds. First make the model answer which events are
visible and which are saved. Then make the browser display a supplied state. Finally
connect the controls to those two parts. At the end of each build, write an observation
that another student can reproduce. This gives you a useful starting point when the
integrated page behaves unexpectedly.

## 9.1 Start from the correct directory

Open VS Code with the repository folder, then open **Terminal > New Terminal**.
In Windows Command Prompt, verify the project marker:

```text
dir package.json
```

In PowerShell, the equivalent is:

```powershell
Get-Item package.json
```

The command must show the repository's `package.json`. If it does not, do not run
the npm command yet; use `cd` to enter the cloned repository folder.

The working directory belongs to a particular terminal. Opening a second terminal can give
you a different directory. In Windows Command Prompt, use `cd` with no arguments to print
the current directory, then `dir package.json` to check for the manifest. This check
matters even when the editor is displaying the correct folder. Use your editor to open the
lab files, and keep the terminal that runs the server visible so you can read its address
and stop it with Ctrl+C when finished.

## 9.2 Run the starter

In the first terminal—the **server terminal**—run:

```text
npm run serve:week05:starter
```

Leave this terminal running. Open `http://localhost:8000/` in the browser. The
server terminal is not a special application; it is simply the terminal whose
current job is the local server. Open a second terminal for tests and Git
commands.

Read the address printed by the server and inspect the tab's address bar. If the tab is
blank, open the Console and check the first error. In Network, reload with the panel open
and check the document and script rows. A working document request and a failed script
request explain how a page shell can be present while interaction is absent. If both load,
inspect whether the intended starter or solution is running before you change source files.

## 9.3 Inspect the four files

The starter contains:

- `index.html`, which declares the form, status region, result container, and
  reusable template;
- `styles.css`, which presents the interface;
- `model.js`, which holds sample data and pure state transformations; and
- `app.js`, which connects browser events to state and rendering.

Follow imports from `app.js` into `model.js`. Then locate each selected `id` in
`index.html`. This establishes the contract before editing.

Choose one field, such as the search input. Trace it from its label and name in HTML, to
the listener in the browser module, to the normalized filter given to the model. Then find
a class used only to style the result. This exercise gives you a map of the files before
you change them. Put pure selection rules with the model and locate document operations in
the browser module.

## 9.4 Complete the model

Implement `seatsRemaining`, `deriveVisibleEvents`, and `toggleSaved`. Do not
mutate the incoming `Set`; return a new one so a state change remains observable.
In the second terminal run:

```text
npm run test:week05
```

Expected evidence ends with `Week 5 DOM, events, forms, and model checks passed.`
If a test fails, read its expected and actual values before changing code.

Pick one input for which you can predict the answer without a browser. Start with two
events from different categories. Save one identifier, then filter for the other category.
The visible collection should contain the other event and the saved identifier should still
be present. Test a query with surrounding spaces. Check that toggling returns the expected
collection and keeps the original set useful as the earlier state.

## 9.5 Complete browser rendering

Select the five required elements and fail clearly if any is missing. Clone the
template for each event. Fill text with `textContent`, store the event identifier
in `data-event-id`, reflect saved state with `aria-pressed`, and replace the
result container's children in one deliberate render. When no event matches,
render a readable empty-state message rather than leaving a large blank area.
Because rendering replaces card nodes, preserve keyboard focus on the same
event's replacement Save button after the user activates it. The tested solution
shows one way to do that; updating only the changed card is another valid design.

Inspect one rendered card in Elements. Confirm that its title is inside the cloned card,
its `data-event-id` matches the model identifier, and its Save button reports the
appropriate `aria-pressed` value. Filter to zero results and inspect the status and the
list. Clear the filter and confirm that the cards return with the right saved state. This
sequence exercises both branches of rendering and makes a stale display easier to spot.

## 9.6 Connect events

On the form's `input` event, construct `FormData`, create updated filter state,
and render. On `submit`, prevent navigation and render the same state. On the
result container's `click`, use delegation and `closest()` to find a save button
and its card.

Follow one keyboard action end to end. Tab to a Save button and press Space. The list
listener should recognize the button, the model should toggle one identifier, and rendering
should update the card and counter. The replacement button for that event should have
focus. Now type in the search field. The list may be rebuilt, and the search field should
retain focus because it lies outside the region being replaced.

## 9.7 Verify behavior, accessibility, and evidence

Test all of the following:

1. typing `robot` leaves one matching card;
2. selecting Arts shows the orchestra;
3. “Show events with seats” removes the full orchestra;
4. a saved button changes its text and `aria-pressed` value;
5. the saved count changes;
6. saving with the keyboard returns focus to the updated Save button;
7. a search with no matches displays a useful empty-state message;
8. Tab reaches every control in a logical order;
9. Enter submits the form without a page navigation; and
10. the status region reports the result count.

Open Developer Tools with `F12` or `Ctrl+Shift+I`, choose **Elements**, and find
the event card. Confirm its `data-event-id` and the button's `aria-pressed` state.
Choose **Console** and confirm there are no red errors. Choose **Network**, reload,
and confirm `index.html`, `styles.css`, `app.js`, and `model.js` returned successful
status codes.

Record a before and after for one mouse action and one keyboard action. In Console,
`document.activeElement` identifies the current focus. In Elements, compare the pressed
state and visible label. In the status region, check the count and what a user can act on
next. If a test fails, repeat it without changing inputs so you can distinguish a
consistent failure from an earlier state carried over from a different trial.

## 9.8 Compare with the tested solution

Stop the server with `Ctrl+C`, then run:

```text
npm run serve:week05:solution
```

Comparison is for explanation, not blind copying. For every difference, state
which contract it satisfies. Finally commit your work with a message such as
`Complete Week 5 DOM event explorer` and push to your coursework repository.

Run `npm run test:week05` in a second terminal at the repository root while the first
terminal serves the page. Read the test names to identify the model or workshop contracts
they cover. Then reproduce the focus check manually in your version and the worked
solution. A test assertion about the saved collection and a keyboard observation about the
saved button give evidence about different parts of the same action.

---

## 9.9 Advanced investigation: measure before optimizing

The basic laboratory deliberately redraws a short list because the code is easy
to inspect. Now collect evidence about that design rather than guessing about
performance. Open the **Performance** panel, record one filter operation, and
look for the script work followed by style, layout, and paint. Repeat with the
CPU throttling option if the work is too short to see clearly. Record the number
of visible cards, the interaction performed, and the longest task you observed.
This is a comparison exercise, not a benchmark that proves the application will
behave identically on every computer.

Then perform two controlled investigations:

1. save a card and verify that focus returns to the replacement button; and
2. temporarily add a `MutationObserver` to `#event-list`, save or filter once,
   and inspect the delivered mutation records.

Disconnect the observer after the experiment. The application already knows
when its own `render()` changes the list, so keeping an observer permanently
would duplicate its state model. The experiment exists to reveal the boundary,
not to prescribe an observer for every interface.

For a fair comparison, repeat the same interaction with the same data and browser
conditions. Inspect scripting, layout, and painting in the Performance recording before
changing code. Test a narrow viewport and keyboard operation again after an optimization.
For a short list, a simple replacement can be easy to reason about. As the list grows,
preserving stable items can improve both focus behavior and the amount of browser work.
Measure which cost matters for the observed page.

---

# 10. Advanced DOM engineering: scale without losing the model

The APIs introduced so far are enough to build a real interface. Larger pages
add two pressures: more work can occur in one interaction, and independently
authored components can share one document. The solution is not to abandon the
DOM. It is to make ownership, timing, and evidence explicit.

Keep the application contract visible as the implementation grows. Batching reads changes
how often the browser may have to compute layout. An observer changes how you learn about
work performed by other code. A component changes where the document and event boundaries
lie. Before adopting any of them, describe one behavior that must remain identical for a
person using the page.

## 10.1 Read, decide, then write

Changing a class or inserting a node does not necessarily cause an immediate
paint. The browser can defer and combine visual work. Some DOM reads, however,
need current geometry. A call such as `getBoundingClientRect()` may require the
browser to bring style and layout information up to date before returning an
answer. Repeatedly alternating a geometry read with a style write can therefore
force repeated layout work.

```js
// Harder for the browser to batch: read, write, read, write.
for (const card of cards) {
  const width = card.getBoundingClientRect().width;
  card.classList.toggle("event-card--compact", width < 320);
}
```

When the design genuinely needs measurements, collect them first, make the
decision in JavaScript data, and then perform the writes:

```js
const measurements = cards.map((card) => ({
  card,
  width: card.getBoundingClientRect().width,
}));

for (const { card, width } of measurements) {
  card.classList.toggle("event-card--compact", width < 320);
}
```

Figure 5.9 shows the three-stage discipline. This is a reasoning model, not a
claim that every DOM write is expensive. Measure an actual interaction before
adding caches, partial rendering, or scheduling machinery. For responsive
presentation, CSS media and container queries are usually better than measuring
width in JavaScript.

<!-- figure:dom-read-decide-write -->

A `DocumentFragment` or detached template clone can collect several new nodes
before one insertion. That reduces intermediate document changes and keeps
construction code coherent. It does not make inefficient algorithms disappear:
creating ten thousand unnecessary cards is still unnecessary work.

A rectangle from `getBoundingClientRect()` is relative to the viewport. Scroll the page and
read the same element again to see why the rectangle can change while the element's
document position stays fixed. If styles or DOM writes have invalidated layout, asking for
current geometry can force the browser to calculate it before returning. Gather the
measurements together, perform the calculations, then apply the updates. A
`requestAnimationFrame()` callback runs before a frame is presented. Within that callback,
repeated writes followed by geometry reads can still trigger extra layout work.

## 10.2 Observe changes made outside your state model

A `MutationObserver` reports batches of DOM changes after they occur. It is
useful when code must respond to changes it did not initiate directly, such as a
third-party widget, an editor, or a custom element observing assigned content.

```js
const observer = new MutationObserver((records) => {
  for (const record of records) {
    console.log(record.type, record.addedNodes.length);
  }
});

observer.observe(eventList, {
  childList: true,
  subtree: true,
});

// Later, when the observing responsibility ends:
observer.disconnect();
```

Figure 5.10 distinguishes an event from a mutation record. An event reports an
occurrence through a propagation path. A mutation observer receives a later
batch describing tree, attribute, or text changes in its observed scope. It does
not explain the user's intention and should not replace the application's own
state transition. Observe the narrowest useful root and options; observing the
entire document for every possible mutation creates noise and unnecessary work.

<!-- figure:mutation-observer-batch -->

The older mutation events are deprecated. Use `MutationObserver` when mutation
observation is the real requirement. If your own function performed the change,
call the next application step directly instead of waiting to rediscover your
own work through an observer.

Choose the smallest observation scope that answers your question. For a third-party region
that only needs you to react to changes of one attribute, observe that region with an
`attributeFilter`. Read the records as a batch delivered through a microtask. Several
changes may have happened by the time you read the current DOM. If your callback writes to
the region it observes, decide how it will distinguish genuine outside changes from its own
updates. During teardown, use `takeRecords()` before disconnecting if pending records still
matter.

## 10.3 Light DOM, shadow DOM, and custom elements

Most elements in this book belong to the document's ordinary tree, often called
the **light DOM** when it is contrasted with a component's shadow tree. A
**shadow root** gives a component an internal DOM subtree with style and selector
encapsulation. The page can place light-DOM children into named or default
`<slot>` positions, but the component retains an internal implementation
boundary.

Figure 5.11 shows these cooperating trees. The shadow tree is not a security
boundary: open shadow roots are inspectable, browser developer tools expose the
structure, and component inputs remain untrusted data. The boundary protects
component structure and styling contracts from accidental coupling.

<!-- figure:shadow-dom-boundary -->

Events may cross a shadow boundary when their `composed` behavior permits it.
Outside the component, the event target can be **retargeted** to preserve the
component boundary; `event.composedPath()` reveals the permitted dispatch path.
This is why code outside a component should listen for a documented public event
instead of depending on an internal button.

A **custom element** is a registered HTML element whose name contains a hyphen,
such as `<campus-event-card>`. Its class can use lifecycle callbacks:

```js
class CampusEventCard extends HTMLElement {
  connectedCallback() {
    if (this.dataset.ready === "true") return;
    this.dataset.ready = "true";
    this.textContent = this.getAttribute("title") ?? "Untitled event";
  }
}

customElements.define("campus-event-card", CampusEventCard);
```

`connectedCallback()` may run more than once when an element is moved or
reconnected, so setup must be repeatable or guarded and cleanup must accompany
long-lived resources. Rich components may use shadow DOM, observed attributes,
slots, and custom events, but none is mandatory for a custom element. Autonomous
custom elements and form-associated custom elements have additional contracts;
they are extension material, not a reason to replace native `<button>`,
`<input>`, or `<form>` behavior.

Moving an element can disconnect and reconnect it. Treat `connectedCallback()` as a
lifecycle entry point that may be called again. Add listeners and observers whose lifetime
matches the attachment, and release them in `disconnectedCallback()`. For a public event,
agree on a name, a small `detail` payload such as an event identifier, and whether it
should bubble or cross the boundary. An outside listener can work with that contract
without querying the component's private button. Use the shadow boundary for document and
styling encapsulation. Access decisions belong in the application and server.

## 10.4 Choose events by meaning and input independence

Table 5.4 compares common choices. Select the event that represents the task,
then use semantic HTML so browsers supply keyboard and accessibility behavior.

**Table 5.4 - Event choice by user intention and evidence**

| Intention | Prefer | Avoid as the only mechanism | Reason |
|---|---|---|---|
| Activate a native button | `click` | `mousedown` or `keydown` | native activation covers pointer and keyboard behavior |
| React while a form value changes | `input` | polling the value | the event reports user-caused value changes |
| React after a value is committed | `change` | assuming every keystroke is final | commitment timing differs by control type |
| Submit a form | `submit` on the form | only the button's `click` | Enter, assistive technology, and `requestSubmit()` can submit |
| Implement pointer geometry or a gesture | pointer events | mouse-only events | pointer events describe mouse, touch, and pen input |
| Implement a keyboard-specific command | `keydown` with `event.key` | numeric key codes | the command is genuinely keyboard-specific |
| Track focus moving within a component | `focusin` / `focusout` | assuming `focus` bubbles | the bubbling variants support delegation |

Keyboard commands need restraint. Do not override browser, operating-system, or
assistive-technology shortcuts. Respect `event.repeat` when holding a key should
not repeat an action, and avoid interpreting unfinished Input Method Editor
(IME) composition as a completed command. Pointer gestures need a cancellation
path such as `pointercancel`; a user can change direction, the browser can take
over scrolling, or the device can lose contact.

`isTrusted` distinguishes events dispatched by the user agent from events sent
by script, but it is not an authorization mechanism. A genuine click still
comes from an untrusted client. Security decisions remain on the server.

Decide first what action a person is taking. For choosing or saving, use native activation
and test with Tab and the activation keys. For a dragging interaction, pointer events
describe movement and cancellation. Provide an alternative that lets someone complete the
same task without a drag. For filtering text, test a paste as well as typing and
composition. If you add shortcuts, preserve familiar browser and assistive-technology
commands, and verify that shortcuts do not fire while the user is editing a field.

## 10.5 Form ownership, reset, encoding, and files

A control normally belongs to its nearest ancestor `<form>`. The `form`
attribute can associate it with a form elsewhere in the same document:

```html
<form id="event-search" action="/events" method="get"></form>

<label for="query">Search events</label>
<input id="query" name="query" form="event-search">
<button type="submit" form="event-search">Search</button>
```

Use this feature when layout requires separation; keeping controls inside the
form is easier to read when no such constraint exists. `form.elements` exposes
the owned controls, and `control.form` identifies the owner.

Reset is also a contract. A reset returns controls toward their initial values;
it does not automatically reset a separate JavaScript state object. Listen for
`reset` when application state must be synchronized, preferably allowing the
browser's default reset and then deriving state from the resulting controls.
Avoid using reset as a generic “clear” button without explaining its effect.

The `formdata` event permits a program to inspect or add entries after a
`FormData` object is constructed for the form. It is useful for derived values
that truly belong to submission, but hidden inputs are often clearer when the
value is declarative. Never add an authoritative price, role, or permission and
expect the server to trust it.

For a normal navigation, the form's method and encoding determine how entries
cross the network:

- `GET` represents them in the Uniform Resource Locator (URL) query;
- `POST` with the default `application/x-www-form-urlencoded` encoding sends
  name-value data in the request body; and
- a form containing file uploads normally uses `multipart/form-data`.

The `accept` attribute on a file input is a user-interface hint, not proof of a
file's content or safety. Browsers do not reveal an arbitrary local path to
JavaScript. Treat selected files as untrusted data; the server must enforce
size, type, authorization, storage, and malware-handling policy. This chapter
stops at the form boundary. Chapter 6 will send requests programmatically, and
later server chapters will validate and store received data.

A reset is an operation with a beginning and an end. The cancelable `reset` event occurs
before the controls are reset. If you initiate the reset in code, call `form.reset()` and
derive any model state after the call returns. If you are observing a reset button's
action, read the resulting controls in a following task and account for cancellation. Read
the form's actual reset values, which may include a default category or checked box. When
building a multipart file request, let the browser generate the matching boundary
information. The receiving application still needs to verify the file's contents and size
for the intended use.

---

## 10.6 Submission trace workshop - Follow one attempt at a time

The Campus Hub seat form has two actions. **Preview** and **Check availability**
both take a seat count, but they tell the receiving code what to do with it.
Predict what happens if the field is blank. Then try the same operation with
two seats. You will collect three kinds of evidence. The event trace shows
what ran. The entry list shows what the handler assembled. The Network
panel shows whether a document request was made. The experiment does not book
a seat or check live inventory.

Use three measures as you work. The event log tells you which callbacks ran. The address
bar tells you whether the current document's URL changed. The Network panel tells you which
requests the browser actually made. Read all three before attributing an outcome to a
particular browser step.

### Step 1 - Open the workshop and identify its files

In Visual Studio Code, open the course folder using **File > Open Folder**.
Check that `package.json` and `labs` appear at the same level in Explorer.
Select **Terminal > New Terminal** and run the following.

```text
dir package.json
npm run serve:submit-trace
```

The first line checks your current directory. The second starts a local
static server and prints `Open http://localhost:8085/`. Leave this terminal
running. Type that address in the browser's address bar. **Türkçe** opens
the Turkish version. If 8085 is already in use and this lab is not running,
use `node scripts/serve-static.mjs labs/week-05-submit-trace 8185` and open
`http://localhost:8185/`.

Read `index.html` and `trace.js` inside `labs/week-05-submit-trace`.
The `party` input requires a whole number from one through eight. The
two submit buttons share the name `intent` but have different values.
**Check availability** is outside the form in the markup. Its
`form="seat-form"` assigns it to the same form. In the browser's Console,
compare `document.querySelector("#check").form.id` with
`document.querySelector("#check").closest("form")`. The first reports
`"seat-form"` and the second is `null`. The button has an owner without a
form ancestor.

Keep the workshop and the original event explorer in separate tabs. Read the tab titles and
compare the addresses before each trial. In the workshop tab, enable Preserve log in
Network to retain earlier request evidence after a navigation. Clear the previous rows just
before each recorded trial.

### Step 2 - Watch the browser block a blank field

Open Developer Tools with **F12** or **Ctrl+Shift+I**. Select **Network**,
turn on **Preserve log**, and choose the **Doc** or **Document** filter.
Make sure recording is active. Clear older requests so the next navigation
would be easy to spot. Leave **Number of seats** blank and choose **Request
check** under **Try it from JavaScript**.

The local button calls `form.requestSubmit(check)`. The browser rejects
the empty required field. The form's capture listener records `invalid`
from the input and the `valueMissing` flag. Figure 5.12 shows the trace.
There is no `submit` step and no new document request. Absence of a request
alone would not tell you why the page stayed put. The trace supplies the cause.

<!-- media:submit-trace-blocked -->

Before activating the check button, predict where the invalid event starts. It starts at
the control. The form can observe it with a capture listener because the event travels
through the capture path. The log should identify the control while the document address
remains the same. Put the field in a valid state before investigating the next part of the
sequence.

### Step 3 - Compare a handled submission with a click

Enter `2`. Activate **Request check** again. A submit event now arrives
with `#check` as `event.submitter`. In Figure 5.13 the first row records
`requestSubmit(check)`, not a click on **Check availability**. The handler
cancels the default navigation and constructs a snapshot with the same
button included. Here is the part of the listener responsible for that choice.

```js
form.addEventListener("submit", (event) => {
  event.preventDefault();
  const button = event.submitter;
  const data = button ? new FormData(form, button) : new FormData(form);
  // The workshop displays these entries instead of sending them.
});
```

In Figure 5.13, `defaultPrevented = true` explains why
there is still no new document request. `party=2` is present because the
input is named and enabled. `intent=check` comes from the named submitter.
Constructing the entry list in memory does not send it. The listener is
not passive and cancels the event during dispatch. Calling
`stopPropagation()` would not cancel the default action.

<!-- media:submit-trace-handled -->

Activate **Check availability** itself. The first row is now a click on
`#check`, but the form and the entries are the same. Choose **Request
without a button** next. `requestSubmit()` checks constraints and produces
a submit event, but its submitter is null. No button contributes `intent`.
Finally, focus the seat input and press **Enter**. In the reference browser,
that implicit submission uses **Preview**, the form's first submit button
in tree order. Do not write a new key listener to replace the browser's
submission algorithm. Observe the result and handle `submit`.

Compare the handled submission with a plain click on an auxiliary control. The document can
stay in place in both cases. Look for the submit entry, the submitter, and the list of form
data entries. These observations distinguish a successful form event with canceled
navigation from an action whose button type has no submission behavior.

### Step 4 - Observe navigation without the handler

Clear the seat count and activate **Compare direct submit**. The control
calls `form.submit()` in this local experiment. It bypasses validation
and the `submit` listener. The address changes to `/receipt.html?party=`
in the English lab or `/receipt-tr.html?party=` in the Turkish lab. The
destination is static, not a confirmation. The Network panel now shows
a document request with a **200** response. The empty value reached the
query, and no named submit button contributed an `intent`.

Use the destination's return link to repeat the experiment. Optionally,
disable JavaScript in Developer Tools for this local page and reload.
The two real submit buttons still use normal browser validation and
navigate with valid inputs. The three script-only actions are hidden until
the module loads. Restore JavaScript after the test. A real server must
validate every received value regardless of how the browser sent it. A
static file that returns 200 proves delivery of a document, not acceptance
of a reservation.

In Network, read the request's method and destination from the request details. In this
workshop the navigation uses GET and its query records the request's submitted entries. A
production operation that changes a reservation would need its own route and a method
appropriate to that action. Keep the network trace tied to the actual workshop route when
you describe your result.

### Step 5 - Explain the evidence

Open a second terminal from the course folder, leaving the server terminal
running. Execute the following.

```text
npm run test:submit-trace
```

Expect the line `Submission trace passed`. This check verifies the
documents, controls, and destinations. It does not simulate submitting a
form in a browser.

For your submission, include traces for a blank `requestSubmit(check)`,
the same action with `2`, and the direct call with a blank input. Record
the submitter, entries if constructed, and document-request outcome.
Use “not reached” when the browser never dispatched a submit event.
The [submission trace workshop](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall/tree/main/labs/week-05-submit-trace)
includes a separate browser check for the observed behavior.

**Instructor checkpoint.** Ask why the blocked and handled attempts both
leave the current document visible. The first never passed native validation.
The second passed validation and canceled navigation in the listener.
Students should use the trace, not the final screen alone.

For each trial, write a chain that begins with the control or method that started the
attempt. Continue with validation, dispatch, cancellation, and request evidence. Mark a
stage as unreached when an earlier stage prevents it. This is especially useful when two
trials leave the same page on screen for different reasons.

# 11. Debugging clinic

Table 5.5 pairs a visible symptom with the first piece of evidence to inspect.

**Table 5.5 - Symptoms, likely meanings, and first evidence**

| Symptom | Likely meaning | First evidence to inspect |
|---|---|---|
| White page | script error or hidden/empty content | Console error and Network response |
| `Cannot set properties of null` | selector found no element | selector spelling and live Elements panel |
| Click appears twice | duplicate listeners or nested activation | Event Listener Breakpoints and call stack |
| Click on icon is ignored | code compared `target` only with the button | inspect `target`, then use `closest()` |
| Form reloads the page | submit default was not prevented | submit listener and Console logging |
| Checkbox value seems missing | unchecked checkboxes are not successful controls | inspect `FormData` entries |
| Error remains after correction | custom validity was not cleared | `validationMessage` and validation handler |
| New cards do not respond | listeners were attached only to old children | delegation boundary or listener setup |
| Focus jumps while typing | rendering replaced the focused element | active element before and after render |
| Scrolling feels delayed | a wheel or touch listener may block the default | listener options and Performance recording |
| Observer callback floods the Console | scope or options are too broad, or the callback mutates what it observes | observer root, options, and callback writes |
| A component click has an unexpected target | a shadow boundary retargeted the event | `target`, `currentTarget`, and `composedPath()` |
| Reset changes controls but not results | JavaScript state did not follow the form reset | `reset` listener and post-reset state derivation |

Use breakpoints instead of inserting many guesses. In the **Sources** panel, add
an Event Listener Breakpoint for `click` or `submit`. When execution pauses,
inspect the call stack, `event.target`, `event.currentTarget`, state, and selected
elements. In **Elements**, the Event Listeners view reveals registered listeners.
The goal is to identify the violated contract, not merely make the symptom vanish.

Use the order in which evidence becomes available. Check Console for the first exception.
Locate the expected control in Elements and compare its current properties with its markup.
Observe the event and its target. Inspect the model result, then check what the renderer
actually wrote. Look in Network when a navigation or request was expected. This order keeps
you from debugging the server while the page is still missing a control or the browser has
blocked the form.

Figure 5.14 diagrams why the replacement action must be located using the event identifier.
Compare it with the behavior of the actual event explorer. In the completed lab a saved
event normally remains in the visible list after toggling. If you later add a “Saved only”
view, removing the saved state can also remove the action. Plan the focus destination for
that case before you add the filter.

<!-- figure:dom-focus-restoration -->

## 11.1 Keyboard focus workshop - Rebuild a list without losing your place

Imagine you have opened Campus Hub without a mouse. You press Tab until
**Save Robotics Night** has a visible outline. That outline marks the
control that will receive your next keystroke. Press Enter and the browser
activates the native button. The event is now saved. If the renderer
rebuilds the entire list, however, the old button leaves the Document
Object Model (DOM). A new button with the same words can appear in its
place while the browser has no focused control in the list. This is why
an update can look correct and still interrupt someone using the keyboard.

At the moment before replacement, `document.activeElement` lets us read
which node holds focus. The event ID `robotics` identifies the event
represented by that node. A reference to the old button still points to
the same object after replacement. Reading its `isConnected` property
now gives `false`. The new button is a separate object for the same event.
The distinction matters whenever a list can move, shrink, or change order.
An event's position can change while its identifier stays the same.

### Decide where the next keystroke belongs

Figure 5.14 gives the decision in outline. Start by checking whether the
active element belongs to the part of the page you will replace. If focus
is already on a filter above the list, let it stay there. If the focus
was on a card's Save button, remember that event's identity before
rebuilding. While creating the new list, store the new buttons in a
`Map` keyed by event identifier. After the fragment is inserted, look
up the event whose button had focus.

- **The same event is visible.** Focus its new button. The user can press
  Space or Enter again or Tab to the next item.
- **The event was filtered out.** Focus **Show unsaved only**. The user
  can change the filter there or Tab into the remaining events. This
  destination is available even if the list is empty.
- **Focus was outside the replaced list.** Leave it where it is. Moving
  focus into new results after every update would interrupt someone
  working with the controls above them.

The workshop uses the normal `focus()` behavior, so the browser can
scroll the destination into view when needed. On a longer page, scroll
preservation with `focus({ preventScroll: true })` is appropriate only
when the target is already visible or the application takes care of
revealing it. The visible outline comes from the `:focus-visible` style.
The button's `aria-pressed` attribute conveys the saved state independently
of the focus outline. The status line reports the action while focus
stays on a useful control. These are three different signals for the
user. [W3C keyboard-interface guidance](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/)
and the [MDN reference for focus()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/focus)
explain the keyboard and scrolling behavior.

### Read the rendering code

Open `labs/week-05-focus/focus.js`. This excerpt brings together the
parts of `render()` that handle focus. Between the two ends of the
excerpt, the loop fills `next` and `buttonsById` from the visible events.

```javascript
const active = document.activeElement;
const focusedId = list.contains(active) ? active.dataset.eventId : undefined;

// Build the fragment and index the buttons for visible events.

list.replaceChildren(next);
if (preserve.checked && focusedId) {
  const destination = buttonsById.get(focusedId) ?? filter;
  destination.focus();
}
```

The first two lines read focus while the current button is still
connected. `replaceChildren()` inserts the new cards, so a destination
in `buttonsById` now belongs to the document. The nullish coalescing
operator `??` chooses the filter when the lookup yields `undefined`.
The guard matters because a render can start while focus is on one
of the permanent controls. In that case `focusedId` is `undefined`
and the renderer leaves focus alone.

### Laboratory - Record the active element before and after

In the repository root, the directory containing `package.json`, run
`node scripts/serve-static.mjs labs/week-05-focus 8187`. Keep the terminal
running and open [the local workshop](http://localhost:8187/). Expect three
Campus Hub cards, two checkboxes, and an evidence panel beneath the cards.
The saved set is in memory and reload clears it.

1. With **Restore focus** checked and **Show unsaved only** clear, use Tab to reach **Save Robotics Night**. Press Enter. In Figure 5.15 the same event identifier appears under **Before replacement** and **After replacement**. The filled button reports the saved state and the outline shows where the next keystroke goes.
2. From that button, use Shift+Tab twice to reach **Restore focus**. Press Space to clear it, Tab twice to return to the button, then press Enter. In Chrome, **After replacement** now reports the document body. The action succeeded and the card is still visible. The control that previously received keystrokes was removed.
3. Reenable **Restore focus** and check **Show unsaved only**. Tab from the filter to the first unsaved card. Press Enter. In Figure 5.16 the saved card has disappeared and **Current focus** identifies the filter. Save the remaining cards and confirm that the filter still has focus when there are zero results.
4. While the filter has focus, press Space to show all events. All three appear again and the filter keeps focus. Write down which of the first three branches ran in this trial. It was the third branch because the focused checkbox was outside the list being replaced.

<!-- media:focus-restored -->

<!-- media:focus-filtered -->

For a second way to check the result, open the **Console** panel in the
browser developer tools after a trial. Evaluate `document.activeElement`
to see the browser's current focused node. Opening developer tools can
take keyboard focus away from the web page, so use the workshop's
**Before replacement** and **After replacement** fields for the original
moment. The [workshop files](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall/tree/main/labs/week-05-focus)
include instructions for both editions.

**Instructor checkpoint.** Ask what would happen if the events were
sorted immediately after saving. Students should be able to explain why
an identifier still locates the correct button after a move. If a
renderer can update a button in place, keep that node and change its
pressed state. The browser can then retain its focus naturally. Test
both approaches with Tab, Shift+Tab, and Enter because pointer activation
and keyboard navigation can expose different focus behavior.

---

## 11.2 Form reset workshop - Restore the controls and rebuild the results

Campus Hub starts with **Campus** in its search field and **Open seats
only** checked. Only **Campus Robotics** meets both conditions. Replace
the search with **Web** and clear the checkbox. The results now show
**Web Workshop**. When you ask to restore the filters, you expect
the search field, checkbox, and event list to agree again. Yet it is
possible to see **Campus** in the field while the page still displays
**Web Workshop**. The browser restored its controls, but the event list
was drawn from an earlier reading.

### Follow the values through the reset

Table 5.6 distinguishes the values that a reset connects. Read down
the table while imagining the user has typed **Web** and cleared the
checkbox.

**Table 5.6 - Defaults, current control values, and filters used by the results**

| Layer | Where to inspect it | Values before reset |
|---|---|---|
| Reset defaults | `query.defaultValue` and `openOnly.defaultChecked` | `"Campus"` and `true` |
| Live controls | `query.value` and `openOnly.checked` | `"Web"` and `false` |
| Filters used by the results | The `appliedFilters` object passed to the workshop's renderer | `{ query: "Web", openOnly: false }` |

The defaults start with `value="Campus"` and `checked` in the markup.
Typing changes the search field's current value. Toggling the checkbox
changes its current checkedness. Those edits leave the defaults intact.
Reset uses the defaults in effect when it runs. Code that deliberately
replaces `defaultValue` or `defaultChecked` can therefore change what
the next reset restores. Clearing the search is a separate operation that
assigns an empty string to `value`. Here, resetting returns the search
to `"Campus"`. [MDN's reference for defaultValue](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/defaultValue)
describes how the default relates to the markup attribute.

Figure 5.17 shows the timing when the application calls `form.reset()`.
The browser first dispatches a cancelable `reset` event. A listener
reading the controls at that point sees the edits. If it cancels the event
with `event.preventDefault()`, the controls keep those edits. Otherwise
the browser restores the controls before the method returns. The
application can then read the restored values and update the results.
A reset restores control values without sending an `input` or `change`
event for those restorations. A renderer wired only to those edit events
needs an explicit update after the reset. [HTML Standard, resetting a form](https://html.spec.whatwg.org/multipage/form-control-infrastructure.html#resetting-a-form)
and [MDN's reset() reference](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/reset)
describe the sequence.

<!-- figure:form-reset-order -->

### Put the renderer after the reset

The workshop's two buttons are `type="button"`. They share the same
`form.reset()` call so you can compare when the values are read.
The early branch renders inside the `reset` listener. The corrected
branch waits for the call to return. This excerpt is from
`labs/week-05-reset/reset.js`.

```javascript
form.reset();
const restored = readFilters();
after.textContent = describe(restored);
if (!readEarly && !cancelled) render(restored);
```

`readFilters()` reads the live search value and checkbox state together.
The renderer receives that pair and derives the visible event list.
The cancellation flag is set by the workshop's own listener. It describes
this page's decision. The return value of `form.reset()` is `undefined`
in both cases, so it cannot tell a caller whether a reset was canceled.
In this workshop, the **Cancel the next reset** checkbox stands outside
the form and the listener clears it after one use. Code that owns a
single reset action can use this same sequence to synchronize a model
and its view. When diagnosing an ordinary `type="reset"` button, remember
that the listener still observes the form before the default action.

### Laboratory - Find the first point at which the values differ

From the repository root, run `node scripts/serve-static.mjs labs/week-05-reset 8188`.
Leave the server terminal running and open
[the local workshop](http://localhost:8188/). Expect a filter form, an
event list, and four readings under **Reset evidence**. The event titles
are identical in both languages so the search trials use the same input.

1. Replace **Campus** with **Web** and clear **Open seats only**. Confirm that **Web Workshop** is the visible event. Predict the query and checkbox state inside a reset listener.
2. Choose **Reset · read too early**. Figure 5.18 shows the mismatch. The fields have returned to **Campus** and a checked box. **Inside the reset listener** and **Filters used by results** both show the earlier values. **After the call returns** shows the restored values.
3. Repeat the edit. Choose **Reset and update results**. In Figure 5.19 the after-call reading and applied filters agree. The listener still saw **Web** and an unchecked box. **Campus Robotics** now appears because rendering used the later reading.
4. Repeat the edit and select **Cancel the next reset**. Choose **Reset and update results**. The fields and event list keep the edit, and the status reports cancellation. Press the same button again. The checkbox has cleared, so the next reset can proceed.

<!-- media:form-reset-early -->

<!-- media:form-reset-synced -->

Keep a trace for each trial with the query, checkbox, and rendered event
title. For trial 2, the viewer should be able to locate the divergence
between the values the renderer consumed and the values left in the
form. For trial 4, the before and after readings should match because
the event was canceled. The [workshop files](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall/tree/main/labs/week-05-reset)
contain the shared script and both pages.

**Instructor checkpoint.** Ask a student to predict the effect of editing
`document.querySelector("#query").defaultValue` to `"Web"` before
resetting. Have them examine the defaults and the live values separately,
then use the corrected reset button. The reset and render should both
use the new default. The experiment makes the distinction between a
field's current value and its reset destination observable.

## Foundations clinic 5 - Separate control state, data state, and rendered output

With loaded data, change the threshold to 6 and submit. The app reports zero matches. This is valid input applied to valid data. Now clear the input and try to submit again. The native form control rejects the blank required field instead. Compare the two results: an empty set is a legitimate answer, while invalid input is a question the browser cannot accept yet.

In `app.js`, examine the submit listener. `preventDefault()` stops the ordinary submission, and `render()` translates the current validated records and threshold into cards. Instead of treating rendered cards as the source of truth, the code rebuilds the list from data. Titles are inserted with `textContent`; a title is treated as text rather than parsed as markup. The visual result, the form validity, and the record array are three distinct facts. Instructors can ask learners to name the one that changed at each step.

Run this checkpoint in the
[Foundations clinic](https://github.com/Mahyar2020/web-programming-coursework-2026_Fall/tree/main/labs/foundations-clinic).
Figure C.1 in the clinic appendix shows the browser evidence.

Try the threshold sequence 1, 6, and blank. With the supplied records, 1 leaves two events
visible and 6 leaves none. Submitting a blank threshold then triggers native validation.
The filter handler has no new submission to render, so the previous results remain. Record
the number of loaded records, the value and validity of the control, and the count of
displayed cards for each attempt. Use the differences to explain what changed at each
boundary.

# 12. Exercises

1. Draw the DOM tree for `<main><h1>Hub</h1><p>Open</p></main>`, including text nodes.
2. Explain why changing `textContent` does not rewrite `index.html` on disk.
3. Write a safe selection and failure check for `#saved-count`.
4. Compare `children` with `childNodes`.
5. Predict whether a previously stored `querySelectorAll(".card")` result grows
   after another card is appended.
6. Replace unsafe `panel.innerHTML = userName` with the appropriate operation.
7. Explain the difference between the `checked` attribute and property.
8. Write code that adds `event-card--full` only when `remaining === 0`.
9. Explain why `data-event-id` is useful but cannot securely hold a secret.
10. Create an `<li>` containing the text “Web seminar” and append it to `list`.
11. State the invariant that an idempotent `render()` should satisfy.
12. For a click on a `<span>` inside a button whose ancestor list has the
    listener, identify `target` and `currentTarget`.
13. Put capture, target, and bubble in dispatch order.
14. Explain why `preventDefault()` does not stop propagation.
15. Implement a one-use listener.
16. Explain when delegation is preferable to one listener per child.
17. Read all values named `topic` from `FormData`.
18. Explain why an unchecked checkbox may not appear in `FormData`.
19. Compare `requestSubmit()` and `submit()`.
20. Add a custom rule that rejects an end date earlier than a start date and
    clears the message after correction.
21. Design accessible feedback for three invalid fields.
22. Explain why client-side validation cannot authorize a student enrollment.
23. State one progressively enhanced alternative for event search.
24. Design one pure unit test and one browser interaction test for saving an event.
25. Given a checked checkbox with `name="availableOnly"` and `value="yes"`,
    what should `FormData.get("availableOnly")` return? What happens when it is
    unchecked?
26. Explain why `type="email"` cannot prove that an address exists.
27. Choose `disabled` or `readOnly` for a control whose value should still be
    submitted but should not be edited. Explain the keyboard consequence.
28. A render replaces the Save button currently focused by the keyboard user.
    Describe the failure and one safe repair.
29. A static server receives a GET query from the lab's empty form action. Why
    does that not implement search, and what would a production baseline need?
30. Explain how an input method editor can affect live filtering and name one
    way to avoid disrupting composition.
31. Give one suitable use for a bubbling `CustomEvent` and one reason not to
    replace the native `submit` event with a custom event.
32. A loop reads `getBoundingClientRect()` and then changes a class on each card.
    Rewrite its plan so geometry reads occur before DOM writes. Explain what
    evidence would justify the change.
33. Design a narrowly scoped `MutationObserver` that reports cards added to
    `#event-list`, and state when it must be disconnected.
34. Compare a user event with a mutation record. Which one should represent the
    intention “save this event,” and why?
35. Explain light DOM, shadow DOM, event retargeting, and the role of
    `composedPath()` in one component interaction.
36. A custom element attaches a listener in `connectedCallback()`. Explain why
    reconnecting it can duplicate behavior and give one safe design.
37. Choose the event for each task: activating a native button, live text
    filtering, committed selection, form submission, and a pen-drawing gesture.
38. Explain why `event.isTrusted === true` cannot authorize deletion of a
    university record.
39. Build a form whose search control and submit button are outside the `<form>`
    element but owned by it. State when this structure is justified.
40. Compare URL-encoded and multipart form submission. Explain why `accept` on a
    file input does not validate the uploaded file.
41. With the seat field blank, compare clicking **Preview** with calling
    `requestSubmit(check)`. Where does the form hear `invalid`, and
    why is there no new document request? What changes if the input is
    moved outside the form but keeps its association through `form`?
42. With two seats, predict the submitter and entries for **Check
    availability**, `requestSubmit(check)`, and `requestSubmit()`.
    Does constructing the entries send a request?
43. A classmate replaces `event.preventDefault()` with
    `event.stopPropagation()`. Predict the result of a valid submission.
    Compare it with `form.submit()` while the field is blank. What does
    a 200 response tell you?
44. A dynamically loaded view script arrives after `DOMContentLoaded`. Explain how it can
    start reliably and how it can avoid installing duplicate listeners.
45. Three cards are in a live collection. Predict the result of a forward loop that removes
    its current indexed item. Explain one reliable removal strategy.
46. A focused Save button is replaced during rendering. Predict what a variable referring
    to the old button tells you, and explain how to restore focus. Include the case where
    the card disappears.
47. A click begins on a span inside a Save button. Predict `target`, `currentTarget`, and
    `closest()` at the list listener. What should happen for a click on a heading?
48. A form has an empty named query, two checked boxes named interest, and a disabled named
    control. Predict `get("query")`, `getAll("interest")`, and `get()` for the disabled
    control. What changes if you use `Object.fromEntries()`?
49. An edit fixes the data, but the form still fails the earlier custom rule. Why might the
    submit callback never run? Explain what to read and when to update the rule.
50. A component is moved and its connection callback runs again. Explain one way to make
    its listeners and observer follow the component's lifetime.
51. Three events are reordered immediately after saving the middle event. Compare
    restoring focus by old list index with restoring it by event identifier.
52. An unsaved-only list loses its final card when the user saves it. Explain why the
    filter is a useful focus destination and give the expected evidence after restoration.
53. A user changes the filter while it has focus. The renderer makes fresh buttons.
    What evidence would show that it left the filter alone?
54. Campus Hub has the defaults `"Campus"` and `true`. The live controls
    show `"Web"` and `false`. Predict the readings inside `reset` and
    after `form.reset()` returns, with and without cancellation.
55. The fields are restored, yet the event list still shows **Web Workshop**.
    Explain two ways the application could arrive at this mismatch and how
    to correct it.
56. The live query is `"Web"`. You set the query field's `defaultValue`
    to `"Concert"` and the checkbox's `defaultChecked` to `false`.
    Predict the rendered result after a successful, synchronized reset.

# 13. Worked answers


## Answer 1

`main` is the root element in the fragment. It has `h1` and `p` element
children. `h1` contains a text node `Hub`; `p` contains a text node `Open`.
Whitespace between tags may also become text nodes, which is why element-only
traversal is often clearer for structural work.

## Answer 2

The browser parsed the file into in-memory objects. Assigning `textContent`
changes one of those live objects and therefore its rendering. Browsers do not
silently edit a developer's source file; reloading can restore the server's
original document unless the state is stored elsewhere.

## Answer 3

```js
const savedCount = document.querySelector("#saved-count");
if (!savedCount) throw new Error("Expected #saved-count in index.html.");
```

The error identifies both the missing contract and the file to inspect.

## Answer 4

`children` contains element children only. `childNodes` can also contain text,
comment, and other node types. Source indentation can therefore change
`childNodes` without changing the meaningful element structure.

## Answer 5

It does not grow. `querySelectorAll()` returns a static `NodeList` representing
the matches at selection time. Run the selector again to obtain the new card.

## Answer 6

```js
panel.textContent = userName;
```

This displays the characters as text instead of parsing them as potentially
dangerous markup.

## Answer 7

The attribute describes the markup's initial/default declaration. The property
reports and controls the live checked state, including user changes. Interactive
logic normally reads `checkbox.checked`.

## Answer 8

```js
card.classList.toggle("event-card--full", remaining === 0);
```

The second argument makes the intended Boolean rule explicit.

## Answer 9

The attribute keeps a stable event identifier near its rendered card and is easy
to read during delegated handling. It is visible in developer tools and can be
changed by the client, so a server must not trust it as a secret or authority.

## Answer 10

```js
const item = document.createElement("li");
item.textContent = "Web seminar";
list.append(item);
```

## Answer 11

Given the same state and data, repeated rendering should produce the same
observable interface without duplicate content or additional state changes.

## Answer 12

`target` is the nested `span`, the deepest dispatch target. `currentTarget` is
the ancestor list while its delegated listener is running. `closest("button")`
can move from the span to the activated control.

## Answer 13

Capture travels from ancestors toward the target, target processing occurs at
the target, and bubble normally travels back through ancestors.

## Answer 14

Default action and propagation are separate mechanisms. `preventDefault()`
cancels a cancelable browser action; the event can still reach ancestor
listeners unless propagation is separately stopped.

## Answer 15

```js
button.addEventListener("click", initializeOnce, { once: true });
```

The browser removes this registration after its first invocation.

## Answer 16

Delegation is useful when many current or future children share behavior and
their events bubble to one stable container. A direct listener is simpler for a
single stable control or for behavior that does not propagate appropriately.

## Answer 17

```js
const topics = new FormData(form).getAll("topic").map(String);
```

`getAll()` preserves multiple successful controls with the same name.

## Answer 18

Successful-control rules omit an unchecked checkbox, so no entry is produced.
Code must interpret absence deliberately, commonly as `false` for a Boolean
checkbox.

## Answer 19

`requestSubmit()` follows interactive submission: it performs constraint
validation and dispatches `submit`. `submit()` directly initiates submission and
bypasses those important steps.

## Answer 20

```js
function validateRange() {
  end.setCustomValidity("");
  if (start.value && end.value && end.value < start.value) {
    end.setCustomValidity("End date must not be earlier than start date.");
  }
}
start.addEventListener("input", validateRange);
end.addEventListener("input", validateRange);
```

Clearing first ensures that a corrected range can become valid.

## Answer 21

Place a concise error summary near the form heading, link each item to its
control, associate a specific message with each field using `aria-describedby`,
mark invalid state where appropriate, retain entered values, and move focus to a
predictable correction point after the failed submission. Do not rely on red
borders alone.

## Answer 22

The browser is controlled by the user; scripts and requests can be changed or
bypassed. The server must authenticate the student, check authorization and
capacity, validate the request, and enforce the final enrollment rule.

## Answer 23

Give the form a real server `action` and `method`. Without JavaScript it can
navigate to a server-rendered results page; with JavaScript it can update the
current result region while retaining the same request semantics.

## Answer 24

A pure unit test passes a `Set` and identifier to `toggleSaved` and verifies that
the returned set contains the identifier while the original remains unchanged.
A browser test activates a rendered Save button and verifies its text,
`aria-pressed`, visual class, and saved count. The tests cover different
boundaries and complement rather than replace each other.

## Answer 25

The checked control contributes `"yes"` because an explicit `value` replaces
the default checkbox value `"on"`. When unchecked, it contributes no entry at
all. Code should translate that absence into `false` deliberately rather than
mistaking it for an empty string.

## Answer 26

The browser checks a format that resembles an email address. It does not
contact the mail system or establish that the mailbox exists, that the user can
receive messages there, or that the address belongs to the person completing
the form. Verifying ownership requires an appropriate server-side process, such
as sending a confirmation link.

## Answer 27

Use `readOnly` for a text value that should remain focusable and be included in
ordinary form submission. A disabled control cannot be edited, is normally
skipped in keyboard navigation, and is omitted from form data. The server must
still decide whether the submitted value is authoritative.

## Answer 28

Replacing the whole list removes the focused button from the document. Keyboard
focus may fall back to the document body, so the next Tab can move to an
unexpected location. A clear repair is to remember the focused event ID before
rendering and focus the replacement button for that same event afterward, if
it remains visible. For a larger interface, update only the changed card or
use keyed reconciliation instead of rebuilding every node.

## Answer 29

The empty action resubmits to the current URL, but the static file server does
not interpret query parameters as filter instructions. The address changes;
the displayed event data does not. A production baseline needs a server route
that reads, validates, and applies the query, or a server-rendered initial page
that already contains the relevant results. Client-side filtering can then
enhance that functioning baseline.

## Answer 30

An input method editor may emit intermediate values while the user composes a
character or word. Filtering on each intermediate value can make results jump
before composition is complete. Listen for composition events and defer the
filter until composition ends, or inspect `isComposing` and skip intermediate
updates. Test with the writing systems and input methods students use.

## Answer 31

A reusable date-range component might dispatch a bubbling `date-range-change`
event with normalized start and end values in `detail`, allowing an ancestor to
respond without knowing the component's internal controls. Form submission
already has a native event, default action, validation behavior, and keyboard
semantics. Replacing it with a custom event would force the application to
recreate those contracts.

## Answer 32

First collect every required rectangle into ordinary data, then compute the
compact/not-compact decisions, and finally change classes in a second pass. This
removes the repeated read-after-write pattern that can force layout information
to be recomputed. The change is justified when a Performance recording shows
that layout work is material to a real interaction on representative content
and devices. A short list that already responds promptly does not need elaborate
optimization, and CSS container queries may remove the JavaScript measurement
altogether.

## Answer 33

```js
const list = document.querySelector("#event-list");
if (!list) throw new Error("Expected #event-list.");

const observer = new MutationObserver((records) => {
  for (const record of records) {
    for (const node of record.addedNodes) {
      if (node instanceof Element && node.matches(".event-card")) {
        console.log("Card added:", node.dataset.eventId);
      }
    }
  }
});

observer.observe(list, { childList: true });
// observer.disconnect() when this observing responsibility ends.
```

The root is the event list and the options request only direct child-list
changes. Add `subtree: true` only if descendant changes are part of the stated
contract. Disconnect when the view is destroyed, the experiment ends, or the
owner no longer needs notifications.

## Answer 34

A click or a documented custom event expresses an occurrence or intention and
travels through an event path. A mutation record describes a DOM change after
it happened and may be delivered in a batch. “Save this event” should be handled
from the native button activation or a domain-level custom event, because that
is where intention is known. Observing the later text or class mutation would
confuse a rendered consequence with the action that caused it.

## Answer 35

Light DOM is the ordinary page content, including children supplied to a
component. A shadow root owns an internal subtree and can place supplied light
content through slots. When a composed event crosses the shadow boundary, code
outside can see a retargeted target that protects internal structure.
`composedPath()` exposes the propagation path that the platform permits. An
outside listener should depend on the component's public event contract, not an
internal selector revealed by developer tools.

## Answer 36

An element can be removed and inserted again, so `connectedCallback()` can run
more than once. Adding the same logical behavior with a new anonymous listener
on every connection can produce duplicate calls. A safe design can guard
one-time setup, use an `AbortController` per connection and abort it in
`disconnectedCallback()`, or attach stable internal listeners once in the
constructor when the relevant nodes already exist. The choice must match the
resource lifetime.

## Answer 37

Use `click` for native-button activation, `input` for live filtering, `change`
for a committed selection, `submit` on the form for submission, and pointer
events for a pen gesture. These choices follow the meaning of the task. The
button and form choices retain keyboard and assistive-technology paths; pointer
events provide pressure, contact, and cancellation information without assuming
a mouse.

## Answer 38

`isTrusted` says that the user agent dispatched the event rather than the page
calling `dispatchEvent()`. It does not establish the user's identity,
authorization, current role, ownership of the record, or integrity of the
request sent over the network. A client can still construct a different HTTP
request. The server must authenticate the user and enforce authorization for
the specific record and operation.

## Answer 39

```html
<form id="event-search" action="/events" method="get"></form>
<label for="query">Search events</label>
<input id="query" name="query" form="event-search">
<button type="submit" form="event-search">Search</button>
```

Both controls name the form owner with `form="event-search"`, so they participate
in its submission despite not being descendants. This is justified when a real
layout or component boundary prevents nesting. Ordinary descendant markup is
easier to understand and should remain the default.

## Answer 40

The default URL-encoded form format represents ordinary name-value pairs compactly
in a request body. `multipart/form-data` separates entries into parts and can
carry file content and metadata. The `accept` attribute helps a file picker show
suitable choices, but extensions and reported media types can be misleading and
client rules can be bypassed. The server must enforce size, recognized content
type, authorization, storage location, and security scanning policy.

---

## Answer 41

Both attempts run validation in this form. **Preview** starts with a click
on its button, whereas `requestSubmit(check)` names the other submitter
without clicking it. The empty required input fires `invalid` and the
form observes it on the capture path. The event does not bubble. Validation
stops the attempt before dispatching `submit` or navigating. An external
input still belongs to the form for validation and submission, but its
event path does not pass through a form that is not its ancestor. Listen
on that control or on a containing ancestor such as the document in capture.

## Answer 42

The first two attempts both use `#check` and produce `party=2` and
`intent=check` when the handler passes the button to `FormData`. Only
the first has a click on that button. The last attempt has a null submitter
and contributes just `party=2`. `FormData` constructs an entry list for use
by code. It does not contact the server, and the demonstration listener also
cancels normal navigation.

## Answer 43

`stopPropagation()` can keep other nodes from receiving the event, but
it does not cancel navigation. With a valid value and no other cancellation,
the browser still follows the form's action. `form.submit()` takes a
different route. It skips validation and does not fire the submit event,
so that handler cannot cancel it. In this lab the blank value appears in
the destination's query. A 200 shows the server returned the static document
successfully. It says nothing about business validation.

## Answer 44

Check `document.readyState`. While it is `loading`, register a one-time readiness listener.
At either later state call the initializer directly, because the parser has finished. A
one-time readiness listener only guards that registration. If a view can mount again,
release the previous event listeners when unmounting it, or keep a flag or controller that
prevents a repeated mount from attaching a second group.

## Answer 45

After removing index 0, the original second card occupies index 0. Advancing to index 1
removes the original third card, and the original second card remains. Snapshot the
collection with `Array.from(collection)` and iterate over the array. Its membership does
not shift as the document changes. Repeatedly removing the first member until the live
collection is empty also avoids the index shift.

## Answer 46

The variable still refers to the earlier object, which is detached after replacement. Its
`isConnected` property reports that it is no longer connected to the document. Capture the
event identifier before replacing the list. Find the newly connected button for that event
and return focus there if the previous focus was on its action. If the card disappears, use
a visible control that supports continuing the task, such as the saved filter toggle. When
the filter already has focus, leave it there.

## Answer 47

For the ordinary click within this list, `target` is the span and `currentTarget` is the
list where the callback was registered. Calling `closest(".event-card__save")` on the span
locates the button. Confirm that the matched button belongs to the list. Clicking a heading
outside the button produces no matching Save button, so the saved identifiers remain as
they were.

## Answer 48

The query gives an empty string because its named text field contributed a value with no
characters. The two checked boxes contribute two interest entries, and `getAll("interest")`
gives both values in entry order. The disabled field contributes no entry, so `get()` for
that name returns `null` if no other control contributes it. Converting to an object with
`Object.fromEntries()` stores only the last value under the interest key.

## Answer 49

The browser checks constraints before dispatching `submit`. A nonempty custom validity
message from a previous attempt can block that step. Inspect `willValidate`,
`validity.customError`, and `validationMessage` on the control. Reevaluate the relationship
after changes to either dependent field and after programmatic updates. Set the custom
message to the empty string once the values pass the rule.

## Answer 50

Make a new abort controller when the component connects, and register its listeners with
that controller's signal. Start an observer for the intended subtree during the same setup.
On disconnect, abort the listeners and disconnect the observer. On reconnect, the new
controller and observer establish a fresh lifetime. Check the result by moving the
component and verifying that one activation causes one response.

## Answer 51

The old index identifies a position. After reordering, the button at that
index can represent another event, so the next keystroke could change the
wrong saved item. Record the original event identifier before replacement.
Find the new button under that identifier. The two nodes differ, while
both evidence fields name the same event.

## Answer 52

There is no remaining event button. The checkbox is still visible and lets
the user show saved events again. Expect an empty list, a message explaining
the empty result, and focus on **Show unsaved only**. The previous event
identifier belongs in the before field. The after field should name the
filter. Press Space and the saved cards should return with focus still on
the checkbox.

## Answer 53

Both evidence fields should name the filter. The active element after
replacement should still be the same checkbox object, and the old card
nodes should be detached. The checkbox was outside the replaced list,
so the renderer captured no card identifier and made no focus transfer.
Press Tab afterwards to check that navigation continues into the new list.

## Answer 54

The listener observes `"Web"` and `false` in both trials because the
reset event runs before the controls restore their defaults. When the
event proceeds, the after-call reading is `"Campus"` and `true`.
When a listener cancels the event, restoration is skipped and the
after-call reading remains `"Web"` and `false`. Record both moments
to distinguish the attempted action from the values it left behind.

## Answer 55

The renderer may have read the old values inside the `reset` listener
and redrawn the old list. It might also have waited for `input` or
`change` events that the reset itself does not send. In either case,
the controls and the data used for the view diverged. With an explicit
reset button, read the live controls after `form.reset()` returns
and render from those values. Compare the applied filters with the
after-call reading to confirm the correction.

## Answer 56

The reset restores the search to `"Concert"` and clears the checkbox.
The renderer then finds **Campus Concert** because the title matches
and the unchecked box permits full events. With the box checked, the
same search would produce an empty list in this workshop. The difference
comes from the changed default checkbox value even though the event
data stayed the same.

# 14. Retrieval quiz

1. What does DOM stand for? **Document Object Model.**
2. Does a DOM mutation normally edit the source file? **No; it changes the live
   in-memory document.**
3. What does `querySelector` return when no element matches? **`null`.**
4. Is the result of `querySelectorAll` live? **No; it is a static `NodeList`.**
5. Which property should display untrusted plain text? **`textContent`.**
6. What does `classList.toggle(name, condition)` do? **It adds the class when the
   condition is true and removes it when false.**
7. What is `dataset.eventId` backed by? **The `data-event-id` attribute.**
8. Why use a `<template>`? **It stores inert reusable structure that can be
   cloned and populated.**
9. What is application state? **The facts the interface must remember in order
   to determine its behavior and rendering.**
10. What is the event phase order? **Capture, target, bubble.**
11. What is `event.target`? **The deepest dispatch target.**
12. What is `event.currentTarget`? **The object whose listener is currently
    running.**
13. Does `preventDefault` stop bubbling? **No.**
14. What listener option removes a listener after one call? **`once: true`.**
15. What is event delegation? **Handling shared child behavior at a stable
    ancestor by using propagation and target matching.**
16. Which event represents form submission? **`submit` on the form.**
17. Why does a form control need a `name`? **The name identifies its submitted
    data entry.**
18. Which `FormData` method retrieves repeated values? **`getAll()`.**
19. What does `checkValidity()` return? **A Boolean result of constraint
    validation.**
20. How is a custom validity error cleared? **Call `setCustomValidity("")`.**
21. Why must a server validate again? **The client can be altered or bypassed.**
22. What is progressive enhancement? **Starting with a meaningful baseline and
    adding capabilities without unnecessarily destroying that baseline.**
23. Which developer-tools panel shows the live DOM? **Elements.**
24. What does an event-listener breakpoint provide? **Paused execution at event
    handling with the call stack and runtime values available for inspection.**
25. Does a checked checkbox always contribute the string `"on"`? **No; an
   explicit `value` attribute supplies its submitted value.**
26. Does `type="email"` verify mailbox ownership? **No; it checks only an
   email-like syntax.**
27. Does a disabled named input contribute to `FormData`? **Normally no.**
28. Why might rendering move focus unexpectedly? **Replacing a focused node
   removes that node from the document.**
29. Does a static file server apply a GET query as an application filter? **No;
   a server route must implement that behavior.**
30. Why consider composition events for live search? **An input method editor
   can produce temporary text while a character is being composed.**
31. What belongs in `CustomEvent.detail`? **Small, documented data that
   listeners need from the event.**
32. Why group geometry reads before DOM writes? **To avoid a repeated
   read-after-write pattern that can force synchronous layout work.**
33. When should a `MutationObserver` be disconnected? **When its observing
   responsibility or owning component lifetime ends.**
34. Does a mutation record express user intention? **No; it describes a DOM
   change after it occurred.**
35. Is shadow DOM a security boundary? **No; it is an encapsulation boundary.**
36. Which method reveals the permitted event path across component boundaries?
   **`event.composedPath()`.**
37. Which event normally represents native-button activation? **`click`.**
38. Can `event.isTrusted` replace server authorization? **No.**
39. Which attribute associates an external control with its form owner?
   **`form`.**
40. Which form encoding normally carries file uploads? **`multipart/form-data`.**
41. An element was selected in a static list and its text later changes. What does a
    reference from that list expose? **The same element with its updated text. The static
    list fixes membership at query time.**
42. Why save a delegated listener's `currentTarget` before awaiting further work? **It
    identifies the delivery object during dispatch and is cleared afterward.**
43. How do you clear a custom validity error once a cross-field rule passes? **Call
    `setCustomValidity("")` on the control.**
44. When does the cancelable `reset` event run relative to the reset of the fields?
    **Before the controls are reset, so the handler can still see the prior values.**
45. What identity survives recreation of a Campus Hub card? **Its application event
    identifier. The previous and replacement buttons are distinct DOM objects.**
46. When should the renderer read the active card's event identifier? **Before the
    replacement, while the active button still belongs to the document.**
47. Why can focus and saved state change independently? **Focus belongs to a browser
    node, while the saved set records which event identifiers the user saved.**
48. Does calling `form.reset()` necessarily empty a search field? **It restores
    the field's default. A nonempty default produces a nonempty search.**
49. Where should a caller read fields to draw results after a successful reset?
    **After the method returns, when the restored control values are available.**

---

# 15. Summary and glossary

The DOM is the browser's live object tree, not the HTML file itself. JavaScript
selects and safely changes that tree, while explicit application state makes
rendering repeatable. Events arrive along a propagation path; understanding
target and current target makes direct handling and delegation predictable.
Forms already provide names, values, submission, and constraint validation.
Professional JavaScript enhances those semantics, gives accessible feedback,
and preserves server validation as the final trust boundary. At larger scales,
read-decide-write batching prevents accidental layout churn, mutation observers
watch changes outside an application's own state path, and shadow DOM plus custom
elements establish explicit component contracts without replacing native
semantics.

Table 5.6 gathers the terms used throughout this session.

**Table 5.6 - Session 5 glossary**

| Term | Meaning |
|---|---|
| DOM | Live object representation of a loaded document |
| node | General object in the document tree |
| element | Node produced from an HTML element |
| state | Facts an application remembers to determine behavior and output |
| render | Make the interface represent current state |
| event | Object describing an occurrence dispatched by the browser or code |
| propagation | Event movement through capture, target, and usually bubble phases |
| delegation | Ancestor handling of matching descendant events |
| default action | Browser behavior associated with an event, such as form navigation |
| successful control | Form control whose name and value contribute to submitted data |
| constraint validation | Browser model for checking declared form requirements |
| progressive enhancement | Adding capabilities to a meaningful baseline experience |
| mutation observer | API that delivers batches describing changes in an observed DOM scope |
| light DOM | Ordinary document children supplied outside a shadow tree |
| shadow DOM | Encapsulated component subtree attached to a shadow host |
| event retargeting | Adjustment of an exposed event target across a component boundary |
| custom element | Registered HTML element with a hyphenated name and defined lifecycle |
| form owner | Form associated with a control by ancestry or the `form` attribute |

When you revisit this chapter, start with the boundary where the behavior first diverges
from your prediction. Check whether the node existed and matched, whether the intended
event reached the handler, whether the model changed, whether rendering preserved the
action and focus, and whether native validation allowed any expected submission. This
sequence links the ideas in the chapter to the evidence available on a running page.

## Instructor guide

Allow 12–14 contact hours plus independent laboratory time. Use the first meeting
for source-versus-DOM inspection and safe mutation, the second for state,
rendering, and propagation, and the third for forms, validation, accessibility,
and the integrated lab. Ask students to predict `target`, `currentTarget`, and
`FormData` entries before running code. Grade the laboratory from browser
behavior, model tests, keyboard evidence, and an explanation of the contracts—not
from a screenshot alone. Treat Section 10 as an advanced reference workshop:
profile the small application before discussing optimization, demonstrate one
mutation batch, and inspect a shadow-root event path without requiring every
student to build a component library.

Use a short readiness and selection check in the first meeting. During the second, let
pairs predict the next active element before they rebuild the card list. In the third, hand
each pair two submission traces with the same visible outcome and ask them to explain which
stages ran. For the advanced extension, choose a case such as a saved-only view, an
observer connected to an independently managed region, or a movable custom element. Ask
students to state the behavior that must survive the change and demonstrate it twice,
including a keyboard or lifecycle test as appropriate.

## Standards and further study

Standards define browser behavior. The readings below offer worked examples and practice. The technical review was completed on 14 December 2026.

- WHATWG, [DOM Living Standard](https://dom.spec.whatwg.org/). The authoritative
   model for document nodes, event dispatch, and related interfaces.
- WHATWG, [HTML Living Standard: Forms and form-control infrastructure](https://html.spec.whatwg.org/multipage/form-control-infrastructure.html).
   The detailed rules for form submission, successful controls, and constraint
   validation.
- WHATWG, [HTML Living Standard: Custom elements](https://html.spec.whatwg.org/multipage/custom-elements.html)
   and [Shadow trees](https://dom.spec.whatwg.org/#shadow-trees). The normative
   component lifecycle, tree boundary, event-path, and retargeting models.
- W3C, [Pointer Events](https://www.w3.org/TR/pointerevents3/). The unified
   pointer model for mouse, pen, and touch input, including cancellation.
- MDN, [Document Object Model events](https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model/Events)
   and [Event bubbling](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/Event_bubbling).
   Accessible explanations of registration, propagation, and delegation.
- MDN, [Using HTML form validation and the Constraint Validation API](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Constraint_validation)
   and [Client-side form validation](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Form_validation).
   Practical examples of native constraints, custom rules, and the server-side
   validation boundary.
- WHATWG, [The form element](https://html.spec.whatwg.org/multipage/forms.html#dom-form-requestsubmit)
   and MDN, [`SubmitEvent.submitter`](https://developer.mozilla.org/en-US/docs/Web/API/SubmitEvent/submitter).
   Compare programmatic submission with a particular submitter, submission
   without a button, and the legacy direct submission method.
- W3C Web Accessibility Initiative, [Form validation](https://www.w3.org/WAI/tutorials/forms/validation/)
   and [User notifications](https://www.w3.org/WAI/tutorials/forms/notifications/).
   Guidance for labels, error messages, and outcome announcements.
- Stanford CS142, [DOM and Events lecture collection](https://web.stanford.edu/class/cs142/lectures.html).
   A university sequence that separates the DOM model from event behavior before
   students build browser applications.
- University of Washington CSE 154, [JavaScript and the DOM](https://courses.cs.washington.edu/courses/cse154/20su/lectures/lec06-dom-events/index.html),
   [More events and DOM manipulation](https://courses.cs.washington.edu/courses/cse154/20sp/lectures/lec07-js-events-styles/index.html),
   and [POST, form submission, and validation](https://courses.cs.washington.edu/courses/cse154/20sp/lectures/lec15-post-form/index.html).
   Examples of lecture-and-laboratory sequencing across DOM, events, and forms.
- Marijn Haverbeke, [Eloquent JavaScript, fourth edition, The Document Object Model](https://eloquentjavascript.net/14_dom.html) and [Handling Events](https://eloquentjavascript.net/15_event.html). Read alongside Sections 1–5 for further examples that
   connect tree operations with event-driven programs.
- University of Helsinki, [Full Stack Open, Forms](https://fullstackopen.com/en/part2/forms/). Revisit after
   learning React to compare native form controls and application state with the controlled-input approach.
- MDN, [DOMContentLoaded](https://developer.mozilla.org/en-US/docs/Web/API/Document/DOMContentLoaded_event) and
   [requestSubmit()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/requestSubmit). Use the
   readiness examples and submission sequence to check your predictions.
- W3C Web Accessibility Initiative, [Understanding Status Messages](https://www.w3.org/WAI/WCAG22/Understanding/status-messages.html). Compare focus-preserving
   notifications with validation messages that require follow-up.
