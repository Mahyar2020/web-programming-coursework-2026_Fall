// This path is intentionally absent for the fetch failure trial.
import { seatsRemaining } from "../missing-model.js";
import { recordEvaluation } from "../evidence.js";

recordEvaluation("missing-dependency.js");
export const available = seatsRemaining({ capacity: 12, registered: 7 });
