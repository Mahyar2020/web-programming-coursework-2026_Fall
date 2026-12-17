import { createServer } from "node:http";
import { createApp } from "./app.mjs";
import { listen } from "./listen.mjs";

listen(createServer(createApp()), 8091);
