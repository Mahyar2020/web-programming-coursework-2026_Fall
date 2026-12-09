import { parseEvents } from "./boundary";
import { count, increment } from "./counter";
import { assertNever, indexBy } from "./model";
import type { Category, EventRecord, LoadState } from "./types";

const isTurkish = document.documentElement.lang === "tr";

function requireText(id: string): HTMLElement {
  const element = document.querySelector<HTMLElement>(`#${id}`);
  if (!element) throw new Error(`Missing evidence element: #${id}`);
  return element;
}

increment();
increment();
requireText("live-binding").textContent = isTurkish
  ? `İki artırmadan sonra import edilen sayaç: ${count}`
  : `Imported count after two increments: ${count}`;

const configuration = {
  defaultCategory: "academic",
  pageSize: 3,
} as const satisfies { defaultCategory: Category; pageSize: number };
requireText("configuration").textContent = isTurkish
  ? `kategori=${configuration.defaultCategory}; sayfaBoyutu=${configuration.pageSize}`
  : `category=${configuration.defaultCategory}; pageSize=${configuration.pageSize}`;

const fixture: unknown = [
  {
    id: "evt-101",
    title: isTurkish ? "Erişilebilir Web Atölyesi" : "Accessible Web Studio",
    category: "academic",
    date: "2026-12-12",
    capacity: 36,
    registered: 28,
    description: isTurkish
      ? "Kapsayıcı arayüzler için uygulamalı atölye."
      : "A practical inclusive-interface workshop.",
  },
  {
    id: "evt-102",
    title: isTurkish ? "Topluluk API Kliniği" : "Community API Clinic",
    category: "community",
    date: "2026-12-15",
    capacity: 24,
    registered: 24,
    description: isTurkish
      ? "Tarayıcı isteğini hizmet sınırı boyunca izleyin."
      : "Trace a browser request across a service boundary.",
  },
];

const events = parseEvents(fixture);
const eventsById = indexBy(events, (event) => event.id);
requireText("generic-map").textContent =
  `Map<string, EventRecord>: evt-102 → ${eventsById.get("evt-102")?.title}`;

function describeState(state: LoadState): string {
  switch (state.kind) {
    case "loading":
      return isTurkish
        ? "Yükleniyor: istek hâlâ bekliyor."
        : "Loading: the request is still pending.";
    case "ready":
      return isTurkish
        ? `Hazır: ${state.events.length} doğrulanmış etkinlik.`
        : `Ready: ${state.events.length} validated events.`;
    case "empty":
      return isTurkish
        ? "Boş: doğrulama geçti, fakat etkinlik yok."
        : "Empty: validation passed, but no events exist.";
    case "error":
      return isTurkish ? `Hata: ${state.message}` : `Error: ${state.message}`;
    default:
      return assertNever(state);
  }
}

const state: LoadState = { kind: "ready", events };
requireText("load-state").textContent = describeState(state);
requireText("valid-boundary").textContent = isTurkish
  ? `${events.length} kayıt, gerekli bütün alanlar geçtikten sonra kabul edildi.`
  : `Accepted ${events.length} records only after every required field passed.`;

const invalidFixture: unknown = [{ id: "evt-broken", capacity: "many" }];
try {
  parseEvents(invalidFixture);
} catch (error: unknown) {
  requireText("invalid-boundary").textContent =
    error instanceof Error
      ? isTurkish
        ? "Reddedildi: Etkinlik yanıtı beklenen sözleşmeyle uyuşmuyor."
        : `Rejected: ${error.message}`
      : isTurkish
        ? "Reddedildi: bilinmeyen hata"
        : "Rejected: unknown error";
}

const firstEvent: EventRecord | undefined = events[0];
if (!firstEvent) throw new Error("The evidence fixture unexpectedly became empty.");
