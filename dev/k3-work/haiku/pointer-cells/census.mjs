// census.mjs (haiku, 24 December 2026): the pointer places whose declaration would change under the rule of ROOT-CALL-WRITE point 1 (every pointer
// place, any level, whose initializer is 0 or the address of a Structure, becomes one record with an address). Read from the SOURCES with the
// highlighting parser (lmx-dev/js-parser, the same grammar), by indentation: a group header is a capitalized name with a colon alone on its
// line, a method header a lowercase name with a colon alone; a declaration `name :@Type init` inside a group is DATA, inside a method CODE.
// Nothing is judged beyond the rule; the initializer classes are: none, zero (0, 0U, 0UL, 0L), address (@( ... )), other.
// The address is also tested against the groups of the sources read (a path whose first segment names a group of the same set): `inside`.
// Usage: node census.mjs <out.tsv> <file> [file...]   (files are read as they are; the output is one row per pointer declaration and a tally)
import { readFileSync, writeFileSync } from "node:fs";
import { basename } from "node:path";
import { parseSource } from "../../../../lmx-dev/js-parser/index.mjs";

const [, , outPath, ...files] = process.argv;
if (!outPath || !files.length) {
  console.error("usage: node census.mjs <out.tsv> <file> [file...]");
  process.exit(2);
}

function stripComment(raw) {
  // a comment starts at # outside a string
  let inString = false, quote = "";
  for (let i = 0; i < raw.length; i += 1) {
    const ch = raw[i];
    if (inString) {
      if (ch === "\\") { i += 1; continue; }
      if (ch === quote) inString = false;
    } else if (ch === "\"" || ch === "'") {
      inString = true; quote = ch;
    } else if (ch === "#") {
      return raw.slice(0, i);
    }
  }
  return raw;
}

const GROUP = /^([A-Z][A-Za-z0-9_]*):$/u;
const METHOD = /^([a-z_][A-Za-z0-9_]*):$/u;
const DECL = /^([a-z_][A-Za-z0-9_]*)\s*:\s*(@[^\s]*)(?:\s+(.*))?$/u;
const ZERO = /^0[UuLl]*$/u;

function classify(init) {
  if (init === undefined || init === "") return "none";
  if (ZERO.test(init)) return "zero";
  if (/^@\(/u.test(init)) return "address";
  return "other";
}

// the groups named in the sources read (their names, to test whether an address names a group of the same set)
const sources = files.map((file) => {
  const text = readFileSync(file, "utf8");
  return { file, text, roots: parseSource(text, basename(file)) };
});
const groupNames = new Set();
function collectGroups(statements) {
  for (const s of statements) {
    const raw = stripComment(s.raw || "").trim();
    const m = raw.match(GROUP);
    if (m) groupNames.add(m[1]);
    if (s.children && s.children.length) collectGroups(s.children);
  }
}
for (const src of sources) collectGroups(src.roots);

const rows = [];
const errors = [];
function walk(file, statements, context) {
  for (const s of statements) {
    const raw = stripComment(s.raw || "").trim();
    if (!raw) {
      if (s.children && s.children.length) walk(file, s.children, context);
      continue;
    }
    let next = context;
    const g = raw.match(GROUP), mth = raw.match(METHOD), d = raw.match(DECL);
    if (g) {
      next = [...context, { kind: "group", name: g[1] }];
    } else if (mth) {
      next = [...context, { kind: "method", name: mth[1] }];
    } else if (d) {
      const top = context.at(-1);
      const where = !top ? "DATA" : top.kind === "group" ? "DATA" : "CODE";
      const init = d[3] === undefined ? "" : d[3].trim();
      const cls = classify(init);
      let inside = "";
      if (cls === "address") {
        const path = init.match(/^@\(\s*([^)\s]+)/u);
        const first = path ? path[1].split(/[\\.]/u)[0] : "";
        inside = groupNames.has(first) ? "yes" : "no";
      }
      rows.push({
        file: basename(file), line: s.line, where,
        groups: context.filter((c) => c.kind === "group").map((c) => c.name).join("\\"),
        method: context.filter((c) => c.kind === "method").map((c) => c.name).join("\\"),
        name: d[1], type: d[2], cls, inside, init: init.slice(0, 80),
      });
    }
    if (s.children && s.children.length) walk(file, s.children, next);
  }
}

for (const src of sources) {
  try {
    walk(src.file, src.roots, []);
  } catch (error) {
    errors.push(`${basename(src.file)}: ${error.message}`);
  }
}

const header = ["file", "line", "where", "groups", "method", "name", "type", "initializer", "address_names_a_group", "init_text"];
const lines = [header.join("\t")];
for (const r of rows) {
  lines.push([r.file, r.line, r.where, r.groups, r.method, r.name, r.type, r.cls, r.inside, r.init].join("\t"));
}
writeFileSync(outPath, lines.join("\n") + "\n", "utf8");

// the tally: pointer declarations by where and by initializer class; the rule's count is zero plus address (address naming a group of the set)
const tally = {};
for (const r of rows) {
  const key = `${r.where} ${r.cls}`;
  tally[key] = (tally[key] || 0) + 1;
}
const ruleCount = rows.filter((r) => r.cls === "zero" || (r.cls === "address" && r.inside === "yes"));
const tallyLines = [
  `files: ${sources.length}; pointer declarations: ${rows.length}; errors: ${errors.length}`,
  ...Object.keys(tally).sort().map((k) => `  ${k}: ${tally[k]}`),
  `rule count (zero, or address naming a group of the set): DATA ${ruleCount.filter((r) => r.where === "DATA").length}, CODE ${ruleCount.filter((r) => r.where === "CODE").length}`,
  ...errors.map((e) => `  ERROR ${e}`),
];
console.log(tallyLines.join("\n"));
