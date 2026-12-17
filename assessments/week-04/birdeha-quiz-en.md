# BirDeha Quiz

**Topic** JavaScript callbacks and loop bindings  
**Instructions** Select one answer for each question.

## Question 1

Which array does the following code print?

```js
function buildActions() {
  const actions = [];
  for (var index = 0; index < 3; index += 1) {
    actions.push(() => index * 2);
  }
  return actions;
}

const actions = buildActions();
console.log(JSON.stringify(actions.map(action => action())));
```

- A) `[0,2,4]`
- B) `[4,4,4]`
- C) `[6,6,6]`
- D) `[3,3,3]`
- E) `[2,4,6]`

## Question 2

The event array is reversed in place after the loop creates the callbacks. Which array does the code print?

```js
const events = ["robotics", "web", "music"];
const callbacks = [];

for (let index = 0; index < events.length; index += 1) {
  callbacks.push(() => events[index]);
}

events.reverse();
console.log(JSON.stringify([callbacks[0](), callbacks[2]()]));
```

- A) `["robotics","music"]`
- B) `["music","music"]`
- C) `["web","web"]`
- D) `["robotics","robotics"]`
- E) `["music","robotics"]`
