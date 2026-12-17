# BirBilginOl Quiz

**Topic** Error causes and cleanup with finally

**Instructions** Select one answer for each question.

## Question 1

The first call checks an invalid capacity, and the second checks a missing event. What does `trace` contain after both calls?

```js
const trace = [];

function prepare(event) {
  try {
    if (event === null) throw new TypeError("Missing event.");
    if (event.capacity < 1) throw new RangeError("Invalid capacity.");
    return "Ready";
  } catch (error) {
    if (error instanceof RangeError) return "Review capacity";
    throw error;
  } finally {
    trace.push("cleanup");
  }
}

trace.push(prepare({ capacity: 0 }));
try {
  trace.push(prepare(null));
} catch (error) {
  trace.push(error.name);
}
console.log(JSON.stringify(trace));
```

- A) `["Review capacity","cleanup","TypeError"]`
- B) `["cleanup","Review capacity","cleanup","Review capacity"]`
- C) `["cleanup","RangeError","cleanup","TypeError"]`
- D) `["cleanup","Review capacity","cleanup","TypeError"]`
- E) `["cleanup","Review capacity","TypeError","cleanup"]`

## Question 2

The `try` block throws an error, and cleanup throws a second error in `finally`. What does the outer `catch` print?

```js
try {
  try {
    throw new RangeError("Invalid capacity");
  } finally {
    throw new Error("Cleanup failed");
  }
} catch (error) {
  console.log(JSON.stringify([
    error.name,
    error.message,
    error.cause === undefined,
  ]));
}
```

- A) `["RangeError","Invalid capacity",true]`
- B) `["Error","Cleanup failed",true]`
- C) `["Error","Cleanup failed",false]`
- D) `["RangeError","Cleanup failed",true]`
- E) `["RangeError","Invalid capacity",false]`
