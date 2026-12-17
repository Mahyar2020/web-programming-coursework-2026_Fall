# BirBilginOl Quiz

**Topic** Array sorting and comparators

**Instructions** Select one answer for each question.

## Question 1

The code joins the identifiers from the source array and then from the ranked array. What does the console show?

```js
const events = [
  { id: "B", seats: 4 },
  { id: "A", seats: 4 },
  { id: "C", seats: 5 },
];
const ranked = events.toSorted((a, b) =>
  b.seats - a.seats || a.id.localeCompare(b.id, "en")
);
const ids = list => list.map(event => event.id).join("");
console.log(JSON.stringify([ids(events), ids(ranked)]));
```

- A) `["BAC","CAB"]`
- B) `["CAB","CAB"]`
- C) `["BAC","CBA"]`
- D) `["BAC","ABC"]`
- E) `["CAB","BAC"]`

## Question 2

The `seats` field of the first ranked record is changed. Which option shows the source order, ranked order, and `events[1].seats`?

```js
const events = [{ id: "X", seats: 2 }, { id: "Y", seats: 9 }];
const ranked = events.toSorted((a, b) => b.seats - a.seats);
ranked[0].seats = 0;
const ids = list => list.map(event => event.id).join("");
console.log(JSON.stringify([ids(events), ids(ranked), events[1].seats]));
```

- A) `["YX","YX",9]`
- B) `["XY","YX",9]`
- C) `["XY","XY",0]`
- D) `["YX","YX",2]`
- E) `["XY","YX",0]`
