# BirBilginOl Quiz

**Topic** Set operations and roster reconciliation

**Instructions** Select one answer for each question.

## Question 1

The first output uses the intersection's iteration order. The second lists its members in registration order. Which output is correct?

```js
const registered = new Set(["S-07", "S-01", "S-03", "S-04"]);
const completed = new Set(["S-03", "S-07"]);
const eligible = registered.intersection(completed);
console.log(JSON.stringify([
  [...eligible],
  [...registered].filter(id => eligible.has(id)),
]));
```

- A) `[["S-07","S-03"],["S-07","S-03"]]`
- B) `[["S-03","S-07"],["S-03","S-07"]]`
- C) `[["S-07","S-03"],["S-03","S-07"]]`
- D) `[["S-03"],["S-07"]]`
- E) `[["S-03","S-07"],["S-07","S-03"]]`

## Question 2

An array contains two distinct record objects with the same identifier and a second reference to the first object. What does the code print?

```js
const first = { id: "S-02" };
const second = { id: "S-02" };
const rows = [first, second, first];
console.log(JSON.stringify([
  new Set(rows).size,
  new Set(rows.map(row => row.id)).size,
]));
```

- A) `[3,1]`
- B) `[2,1]`
- C) `[1,1]`
- D) `[2,2]`
- E) `[3,3]`
