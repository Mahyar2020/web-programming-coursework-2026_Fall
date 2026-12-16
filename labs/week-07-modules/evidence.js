const entries = [];

export function recordEvaluation(filename) {
  entries.push(filename);
}

export function evaluationLog() {
  return entries.slice();
}
