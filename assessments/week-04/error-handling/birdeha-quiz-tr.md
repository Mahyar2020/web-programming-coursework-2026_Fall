# BirDeha Quiz

**Konu** Hata nedeni ve finally ile temizleme

**Yönerge** Her soruda yalnızca bir seçenek doğrudur.

## Soru 1

Önizleme katmanı kapasite hatasına bağlam ekliyor. Konsola hangi iki hata adı yazılır?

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

## Soru 2

`return` ve `finally` tamamlandıktan sonra konsola hangi dizi yazılır?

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
