import { recordEvaluation } from "../evidence.js";
import { seatsRemaining } from "../model.js";

recordEvaluation("runtime-error.js");
export const available = seatsRemaining({ capacity: 12, registered: 13 });
