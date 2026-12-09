import { resolve } from "node:path";
import { defineConfig } from "vite";

export default defineConfig({
  build: {
    rollupOptions: {
      input: {
        concepts: resolve(import.meta.dirname, "concepts.html"),
        conceptsTr: resolve(import.meta.dirname, "concepts-tr.html"),
        main: resolve(import.meta.dirname, "index.html"),
      },
    },
  },
});
