# BirDeha Quiz

**Topic** Set operations and roster reconciliation

**Instructions** Select one answer for each question.

## Question 1

The code prints the set size, membership of the lowercase identifier, and member order. What is the output?

```js
const ids = new Set(["S-02", "S-01", "S-02", "S-03"]);
console.log(JSON.stringify([ids.size, ids.has("s-02"), [...ids]]));
```

- A) `[3,true,["S-02","S-01","S-03"]]`
- B) `[4,false,["S-02","S-01","S-02","S-03"]]`
- C) `[3,false,["S-01","S-02","S-03"]]`
- D) `[3,false,["S-02","S-01","S-03"]]`
- E) `[3,false,["S-01","S-03","S-02"]]`

## Question 2

The first result lists registered members who have yet to complete training. The second lists members who completed training without registering. Which two arrays does the code print?

```js
const registered = new Set(["A", "C", "D"]);
const completed = new Set(["D", "C", "B"]);
console.log(JSON.stringify([
  [...registered.difference(completed)],
  [...completed.difference(registered)],
]));
```

- A) `[["B"],["A"]]`
- B) `[["C","D"],["C","D"]]`
- C) `[["A"],["B"]]`
- D) `[["A","B"],["A","B"]]`
- E) `[["A","C"],["D","B"]]`
