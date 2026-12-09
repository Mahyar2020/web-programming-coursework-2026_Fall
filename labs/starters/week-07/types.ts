export const categories = ["academic", "community", "career"] as const;

export type Category = (typeof categories)[number];

export interface EventRecord {
  readonly id: string;
  title: string;
  category: Category;
  date: string;
  capacity: number;
  registered: number;
  description: string;
}

export type LoadState =
  | { kind: "loading" }
  | { kind: "ready"; events: readonly EventRecord[] }
  | { kind: "empty" }
  | { kind: "error"; message: string };
