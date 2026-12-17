# BirDeha Quiz

**Konu** Küme işlemleri ve kayıt eşleştirme

**Yönerge** Her soruda yalnızca bir seçenek doğrudur.

## Soru 1

Aşağıdaki kod kümenin üye sayısını, küçük harfle yazılan kimliğin üyeliğini ve üyelerin sırasını gösteriyor. Konsol çıktısı nedir?

```js
const ids = new Set(["S-02", "S-01", "S-02", "S-03"]);
console.log(JSON.stringify([ids.size, ids.has("s-02"), [...ids]]));
```

- A) `[3,true,["S-02","S-01","S-03"]]`
- B) `[4,false,["S-02","S-01","S-02","S-03"]]`
- C) `[3,false,["S-01","S-02","S-03"]]`
- D) `[3,false,["S-02","S-01","S-03"]]`
- E) `[3,false,["S-01","S-03","S-02"]]`

## Soru 2

İlk sonuç kayıt olup eğitimi tamamlamayanları, ikinci sonuç eğitimi tamamlayıp kaydı olmayanları göstermelidir. Kod hangi iki diziyi yazar?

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
