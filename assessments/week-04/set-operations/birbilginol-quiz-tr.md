# BirBilginOl Quiz

**Konu** Küme işlemleri ve kayıt eşleştirme

**Yönerge** Her soruda yalnızca bir seçenek doğrudur.

## Soru 1

İlk çıktı kesişimin kendi sırasını, ikinci çıktı aynı üyeleri kayıt sırasıyla gösteriyor. Doğru çıktı hangisidir?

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

## Soru 2

Aynı kimliği taşıyan iki ayrı kayıt nesnesi ve ilk nesneye bir kez daha verilen referans bir dizide tutuluyor. Kod ne yazar?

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
