# BirBilginOl Quiz

**Konu** JavaScript kapanışlarında kimlik ve nesne referansı  
**Yönerge** Her soruda yalnızca bir seçenek doğrudur.

## Soru 1

İlk geri çağırım `"robotics"` kimliği için oluşturuluyor. Dizi ters çevrilip son öğe silindikten sonra `result` hangi değeri alır?

```js
const events = [{ id: "robotics" }, { id: "web" }, { id: "music" }];
const callbacks = events.map(({ id }) => () => ({
  key: id,
  event: events.find(event => event.id === id),
}));

events.reverse();
events.pop();
const result = callbacks[0]();
```

- A) `{ key: "robotics", event: { id: "robotics" } }`
- B) `{ key: "robotics", event: undefined }`
- C) `{ key: "music", event: { id: "music" } }`
- D) `{ key: "music", event: undefined }`
- E) `undefined`

## Soru 2

`readTitle` oluşturulduktan sonra dıştaki `events` değişkenine yeni bir dizi atanıyor. Konsol ne gösterir?

```js
function makeTitleReader(list, id) {
  return () => list.find(event => event.id === id)?.title;
}

let events = [{ id: "web", title: "Web Clinic" }];
const readTitle = makeTitleReader(events, "web");

events = [{ id: "web", title: "Web Studio" }];
events[0].title = "Web Lab";
console.log(readTitle());
```

- A) `Web Studio`
- B) `Web Lab`
- C) `undefined`
- D) `Web Clinic`
- E) Konsola değer yazılmadan `TypeError` oluşur.
