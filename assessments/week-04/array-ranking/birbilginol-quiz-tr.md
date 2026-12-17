# BirBilginOl Quiz

**Konu** Dizi sıralama ve karşılaştırıcılar

**Yönerge** Her soruda yalnızca bir seçenek doğrudur.

## Soru 1

Kod önce kaynak dizinin, sonra sıralanmış dizinin kimliklerini birleştiriyor. Konsol ne gösterir?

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

## Soru 2

Sıralı dizideki ilk kaydın `seats` alanı değiştiriliyor. Kaynak sıra, sıralı sıra ve `events[1].seats` değeri hangi seçenekte doğrudur?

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
