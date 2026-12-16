export function compareReplacements(text, search, replacement) {
  const offsets = [];
  if (search === "") return { first: text, all: text, literal: text, offsets };

  const first = text.replace(search, replacement);
  const all = text.replaceAll(search, replacement);
  const literal = text.replaceAll(search, (_match, offset) => {
    offsets.push(offset);
    return replacement;
  });
  return { first, all, literal, offsets };
}

export function formatRoomLabels(note) {
  return note.replace(
    /\b([A-Z]{2})-([0-9])([0-9]{2})\b/g,
    (_match, building, floor, room) => `${building} / ${floor} / ${room}`
  );
}
