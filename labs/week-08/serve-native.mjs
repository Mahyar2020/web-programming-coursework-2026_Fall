import { listen } from "./listen.mjs";
import { createNativeServer } from "./native.mjs";

listen(createNativeServer(), 8090);
