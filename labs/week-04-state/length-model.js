const segmenter = new Intl.Segmenter(undefined, { granularity: "grapheme" });
const encoder = new TextEncoder();

export function measureTitle(text, limit) {
  if (!Number.isSafeInteger(limit) || limit < 0) {
    throw new RangeError("The preview limit must be a nonnegative safe integer.");
  }
  const clusters = Array.from(segmenter.segment(text), part => part.segment);
  return {
    bytes: encoder.encode(text).length,
    codeUnits: text.length,
    codePoints: [...text].length,
    clusters,
    preview: clusters.slice(0, limit).join(""),
    codeUnitCut: text.slice(0, limit),
  };
}
