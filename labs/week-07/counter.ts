export let count = 0;

export function increment(): void {
  // TODO 9: Explain why importers observe this updated binding.
  // A named ECMAScript import reads the exporter's live binding, not a copy.
  // This module can update count and importers can read it, but cannot assign to it.
  count += 1;
}
