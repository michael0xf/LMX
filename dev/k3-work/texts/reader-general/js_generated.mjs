// js_generated.mjs PAIRS.json [all]: each text without brackets and with all the brackets that the table prescribes, read by lmx-dev/js-parser; the two trees have to be the same but for the brackets
import { readFileSync } from "node:fs";
import { lex, parseExpression } from "../../../../lmx-dev/js-parser/index.mjs";
const flat = e => {
  if (!e || !e.kind) return e;
  if (e.kind === "group" && e.args.length === 1) return flat(e.args[0]);
  if (e.kind === "computed_step" && e.args.length === 1) return flat(e.args[0]);
  if (e.kind === "path") { const a = e.args.map(flat); /* a lexical path is kept flat, as `\\f\\g` is written */ if (a[0]?.[0] === "lexical_scope" && a[1]?.[0] === "path") return ["path", a[0], ...a[1].slice(1), ...a.slice(2)]; return a[0]?.[0] === "path" ? ["path", ...a[0].slice(1), ...a.slice(1)] : ["path", ...a]; }
  return [e.kind, e.value, ...e.args.map(flat)];
};
const read = t => { try { return JSON.stringify(flat(parseExpression(lex(t)))); } catch (x) { return "REFUSED " + x.message; } };
const kinds = new Map(); let bad = 0, both = 0;
const C = JSON.parse(readFileSync(process.argv[2], "utf8"));
for (const [plain, full] of C) {
  const a = read(plain), b = read(full);
  if (a === b) { if (a.startsWith("REFUSED")) both += 1; continue; }
  bad += 1; const k = a.startsWith("REFUSED") ? a : b.startsWith("REFUSED") ? "full: " + b : "read otherwise";
  if (!kinds.has(k)) kinds.set(k, []); kinds.get(k).push([plain, full, a, b]);
}
console.log(C.length, "texts,", bad, "differ,", both, "refused in both forms");
for (const [k, l] of kinds) { console.log(l.length, k); for (const x of (process.argv[3] ? l.filter(x => !x[0].startsWith("\\")) : l).slice(0, 12)) console.log("   ", x[0], " | ", x[1], k === "read otherwise" ? "\n      " + x[2] + "\n      " + x[3] : ""); }
