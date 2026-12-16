import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { fileURLToPath } from "node:url";

const source = readFileSync(new URL("sync-descriptions.console.js", import.meta.url), "utf8");
const markdown = readFileSync(new URL("product-descriptions.md", import.meta.url), "utf8");
const placeholder = '/* PRODUCTS_MARKDOWN */ ""';
if (source.split(placeholder).length !== 2) {
  throw new Error("Không xác định được vị trí chèn dữ liệu Products.");
}

const directory = new URL(".work/", import.meta.url);
mkdirSync(directory, { recursive: true });
const output = new URL("sync-products.ready.js", directory);
writeFileSync(output, source.replace(placeholder, () => JSON.stringify(markdown)));
console.log(fileURLToPath(output));
