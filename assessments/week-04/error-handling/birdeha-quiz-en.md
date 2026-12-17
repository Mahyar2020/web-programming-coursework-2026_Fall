# BirDeha Quiz

**Topic** Error causes and cleanup with finally

**Instructions** Select one answer for each question.

## Question 1

The preview layer adds context to a capacity error. Which two error names are printed?

```js
try {
  throw new RangeError("Capacity must be positive.");
} catch (cause) {
  const error = new Error("Preview failed.", { cause });
  console.log(JSON.stringify([error.name, error.cause.name]));
}
```

- A) `["RangeError","Error"]`
- B) `["RangeError","RangeError"]`
- C) `["Error","RangeError"]`
- D) `["Error","Error"]`
- E) `["Error",null]`

## Question 2

Which array is printed after the `return` and the `finally` block have completed?

```js
const trace = [];

function preview() {
  trace.push("start");
  try {
    return "ready";
  } finally {
    trace.push("cleanup");
  }
}

trace.push(preview());
console.log(JSON.stringify(trace));
```

- A) `["start","cleanup","ready"]`
- B) `["start","ready","cleanup"]`
- C) `["start","ready"]`
- D) `["cleanup","start","ready"]`
- E) `["start","cleanup"]`
