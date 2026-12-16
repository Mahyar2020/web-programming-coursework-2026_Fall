import { recordEvaluation } from "../evidence.js";
import { seatsRemaining } from "../model.js";

recordEvaluation("preview.js");
export const available = seatsRemaining({ capacity: 12, registered: 7 });
