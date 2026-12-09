import { readFile, stat } from "node:fs/promises";
import { spawnSync } from "node:child_process";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";

const marker = 'data-check="campus-hub-orientation"';

export async function inspectPages(port = 8079) {
  const base = `http://127.0.0.1:${port}/`;
  const results = [];
  for (const route of ["/", "/tr.html", "/missing-orientation.html"]) {
    const response = await fetch(new URL(route, base), {
      signal: AbortSignal.timeout(3000),
      redirect: "error",
    });
    const body = await response.text();
    const type = response.headers.get("content-type") ?? "";
    const matches = route === "/missing-orientation.html"
      ? response.status === 404
      : response.status === 200 && /^text\/html\b/i.test(type) && body.includes(marker);
    results.push({ route, status: response.status, type, matches });
  }
  return results;
}

async function check(http) {
  const required = ["package.json", "package-lock.json", ".nvmrc", "labs/orientation/index.html"];
  for (const file of required) {
    if (!(await stat(file).catch(() => null))?.isFile()) {
      console.error(`ROOT FAIL | ${file} is missing. Open the project folder and try again.`);
      return 1;
    }
  }
  const manifest = JSON.parse(await readFile("package.json", "utf8"));
  const pinned = (await readFile(".nvmrc", "utf8")).trim();
  const expectedMajor = Number.parseInt(pinned.replace(/^v/, ""), 10);
  const currentMajor = Number.parseInt(process.versions.node, 10);
  const supported = Number.isInteger(expectedMajor) && currentMajor === expectedMajor;
  const insideGit = spawnSync("git", ["rev-parse", "--is-inside-work-tree"], {
    encoding: "utf8",
    windowsHide: true,
  });

  console.log("ROOT OK | package.json, package-lock.json, .nvmrc and orientation files found.");
  console.log(`RUNTIME ${supported ? "OK" : "CHECK"} | Node ${process.version}; project needs ${manifest.engines.node}; .nvmrc records ${pinned}.`);
  console.log(insideGit.stdout?.trim() === "true"
    ? "GIT OK | Inside a Git work tree. Remote access was not tested."
    : "GIT CHECK | No Git work tree found, or Git is unavailable in this terminal.");

  if (!http) {
    console.log("HTTP SKIP | Start the orientation server, then rerun with --http.");
    return 0;
  }
  try {
    const results = await inspectPages();
    for (const { route, status, type, matches } of results) {
      console.log(`HTTP ${matches ? "OK" : "FAIL"} | GET ${route} -> ${status} ${type}`);
    }
    return results.every((row) => row.matches) ? 0 : 1;
  } catch {
    console.error("HTTP FAIL | No usable response from 127.0.0.1:8079. Check the server terminal.");
    return 1;
  }
}

if (process.argv[1] && import.meta.url === pathToFileURL(resolve(process.argv[1])).href) {
  const args = process.argv.slice(2);
  if (args.length > 1 || (args.length === 1 && args[0] !== "--http")) {
    console.error("Usage: node scripts/check-workstation.mjs [--http]");
    process.exitCode = 2;
  } else {
    process.exitCode = await check(args.includes("--http"));
  }
}
