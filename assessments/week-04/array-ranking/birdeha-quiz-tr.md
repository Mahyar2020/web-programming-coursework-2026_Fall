# BirDeha Quiz

**Konu** Dizi sıralama ve karşılaştırıcılar

**Yönerge** Her soruda yalnızca bir seçenek doğrudur.

## Soru 1

Karşılaştırıcı verilmeden ve sayısal karşılaştırıcıyla yapılan iki sıralamanın sonuçları hangi seçenekte doğru verilmiştir?

```js
const seats = [8, 12, 3];
const first = seats.toSorted();
const second = seats.toSorted((a, b) => b - a);
console.log(JSON.stringify([first, second]));
```

- A) `[[3,8,12],[12,8,3]]`
- B) `[[12,3,8],[12,8,3]]`
- C) `[[12,8,3],[3,8,12]]`
- D) `[[12,3,8],[3,8,12]]`
- E) `[[8,12,3],[12,8,3]]`

## Soru 2

Etkinlikler boş yer sayısına göre büyükten küçüğe sıralanıyor. Konsola hangi kimlik dizisi yazılır?

```js
const events = [
  { id: "L", seats: 2 },
  { id: "T", seats: 6 },
  { id: "K", seats: 2 },
  { id: "M", seats: 3 },
];
const ranked = events.toSorted((a, b) => b.seats - a.seats);
console.log(JSON.stringify(ranked.map(event => event.id)));
```

- A) `["T","M","K","L"]`
- B) `["L","K","M","T"]`
- C) `["T","L","K","M"]`
- D) `["T","M","L","K"]`
- E) `["L","T","K","M"]`
