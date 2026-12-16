export let remaining = 2;

export function reserveSeat() {
  if (remaining === 0) return false;
  remaining -= 1;
  return true;
}
