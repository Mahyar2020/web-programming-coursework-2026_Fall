import { seatsRemaining } from "../model.js";

seatsRemaining({ capacity: 12, registered: "7" });

/** @type {unknown} */
const received = { capacity: 12, registered: 7 };
seatsRemaining(received);
