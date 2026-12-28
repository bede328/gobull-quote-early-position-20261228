// Copy the quote-post record to /output after validating its shape.
// Node 22, standard library only, no network.
import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "POST.json");
const raw = readFileSync(source, "utf8");
const record = JSON.parse(raw);

if (typeof record.url !== "string") {
  throw new Error("POST.json must carry a string url field");
}
const match = record.url.match(/^https:\/\/x\.com\/([A-Za-z0-9_]+)\/status\/(\d+)$/);
if (!match) {
  throw new Error(`unexpected post url: ${record.url}`);
}
if (match[1] !== "Rikka175") {
  throw new Error(`post must belong to Rikka175, got ${match[1]}`);
}

mkdirSync("/output", { recursive: true });
copyFileSync(source, "/output/POST.json");

// Read the copy back so a truncated write fails loudly instead of scoring 0.
const written = JSON.parse(readFileSync("/output/POST.json", "utf8"));
if (written.url !== record.url) {
  throw new Error("output copy does not match POST.json");
}
console.log(`copied quote post ${match[2]} by @${match[1]} to /output/POST.json`);
