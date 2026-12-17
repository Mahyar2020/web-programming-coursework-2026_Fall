# BirBilginOl Quiz

**Konu** Hata nedeni ve finally ile temizleme

**Yönerge** Her soruda yalnızca bir seçenek doğrudur.

## Soru 1

İlk çağrı geçersiz kapasiteyi, ikinci çağrı eksik etkinliği deniyor. İki çağrıdan sonra `trace` hangi diziyi içerir?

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

## Soru 2

`try` içinde bir hata fırlatılıyor. Temizleme yapılırken `finally` içinde ikinci bir hata oluşuyor. Dıştaki `catch` ne yazar?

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
