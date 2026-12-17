import { once } from "node:events";
import { resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { createStaticServer } from "../../scripts/serve-static.mjs";
import { buildDeploymentCases } from "./build.mjs";

const output = fileURLToPath(new URL("../../tmp/week-07-deployment/", import.meta.url));
await buildDeploymentCases(output);

const servers = [
  { port: 8088, directory: "root-build", label: "Built for /" },
  { port: 8089, directory: "prefix-build", label: "Built for /campus/" },
].map(entry => ({ ...entry, server: createStaticServer(resolve(output, entry.directory)) }));

try {
  for (const { server, port, label } of servers) {
    server.listen(port, "127.0.0.1");
    await once(server, "listening");
    console.log(`${label} → http://127.0.0.1:${port}/campus/`);
  }
  console.log("Add tr.html for Turkish. Press Ctrl+C to stop both servers.");
} catch (error) {
  for (const { server } of servers) server.close();
  throw error;
}
