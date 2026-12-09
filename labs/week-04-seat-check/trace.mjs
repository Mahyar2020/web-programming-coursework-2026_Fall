import { available, examples } from "./cases.js";
import { previewSeats } from "./seat-check.js";

for (const raw of examples) {
  const result = previewSeats(raw, available);
  console.log(`${JSON.stringify(raw)} -> ${JSON.stringify(result)}`);
}
