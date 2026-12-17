import { resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { build } from "vite";

const root = fileURLToPath(new URL(".", import.meta.url));

export async function buildDeploymentCases(outputDirectory) {
  const cases = [
    { directory: "root-build", base: "/" },
    { directory: "prefix-build", base: "/campus/" },
  ];
  for (const { directory, base } of cases) {
    await build({
      root,
      base,
      configFile: false,
      build: {
        outDir: resolve(outputDirectory, directory, "campus"),
        emptyOutDir: true,
        rollupOptions: {
          input: { english: resolve(root, "index.html"), turkish: resolve(root, "tr.html") },
        },
      },
    });
  }
}
