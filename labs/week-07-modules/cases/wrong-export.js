// The actual public name is seatsRemaining.
import { remainingSeats } from "../model.js";
import { recordEvaluation } from "../evidence.js";

recordEvaluation("wrong-export.js");
export const available = remainingSeats({ capacity: 12, registered: 7 });
