export class RegistrationLedger {
  #capacity;
  #registered;

  constructor(capacity, registered = 0) {
    if (!Number.isSafeInteger(capacity) || capacity < 1) {
      throw new RangeError("Capacity must be a positive safe integer.");
    }
    if (!Number.isSafeInteger(registered) || registered < 0 || registered > capacity) {
      throw new RangeError("Registered must be a safe integer within capacity.");
    }
    this.#capacity = capacity;
    this.#registered = registered;
  }

  get remaining() {
    return this.#capacity - this.#registered;
  }

  reserve(count) {
    if (!Number.isSafeInteger(count) || count < 1) {
      throw new RangeError("Reservation count must be a positive safe integer.");
    }
    if (count > this.remaining) return false;
    this.#registered += count;
    return true;
  }

  toRecord() {
    return { capacity: this.#capacity, registered: this.#registered };
  }
}
