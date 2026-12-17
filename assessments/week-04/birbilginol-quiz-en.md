# BirBilginOl Quiz

**Topic** Identity and object references in JavaScript closures  
**Instructions** Select one answer for each question.

## Question 1

The first callback is created for the identifier `"robotics"`. What value does `result` hold after the array is reversed and its last element is removed?

```js
const events = [{ id: "robotics" }, { id: "web" }, { id: "music" }];
const callbacks = events.map(({ id }) => () => ({
  key: id,
  event: events.find(event => event.id === id),
}));

events.reverse();
events.pop();
const result = callbacks[0]();
```

- A) `{ key: "robotics", event: { id: "robotics" } }`
- B) `{ key: "robotics", event: undefined }`
- C) `{ key: "music", event: { id: "music" } }`
- D) `{ key: "music", event: undefined }`
- E) `undefined`

## Question 2

After `readTitle` is created, the outer variable `events` is assigned a new array. What does the console show?

```js
function makeTitleReader(list, id) {
  return () => list.find(event => event.id === id)?.title;
}

let events = [{ id: "web", title: "Web Clinic" }];
const readTitle = makeTitleReader(events, "web");

events = [{ id: "web", title: "Web Studio" }];
events[0].title = "Web Lab";
console.log(readTitle());
```

- A) `Web Studio`
- B) `Web Lab`
- C) `undefined`
- D) `Web Clinic`
- E) A `TypeError` occurs before a value is printed.
