// check_links.mjs TREE: every link of the four pages (html/index.*.md, html/language.*.md) against what the reader opens.
// read.html?doc=D: the book ids open docs/spec/LMX_*.<lang>.md; their anchors are looked up in the html source
// html/LMX_*.<lang>.md too (reader.js opens html/<entry> and canonicalSources, line 533); page ids open html/<id>.<lang>.md;
// operators/... opens html/operators/...; other paths are from the repository root. Other links resolve from html/.
import { readFileSync, existsSync } from "node:fs";
import { join, normalize } from "node:path";
const ROOT = process.argv[2];
const pages = ["html/index.ru.md", "html/index.en.md", "html/language.ru.md", "html/language.en.md"];
const BOOK = { semantics: "docs/spec/LMX_semantics", grammar: "docs/spec/LMX_grammar", guide: "docs/spec/LMX_semantics_guide" };
const HTML_SRC = { semantics: "html/LMX_semantics", grammar: "html/LMX_grammar", guide: "html/LMX_semantics_guide" };
const PAGE = { language: "html/language", agents: "html/agents", microservice: "html/microservice", commander: "html/commander" };
const slug = s => s.toLowerCase().replace(/<[^>]+>/g, "").replace(/[^\p{L}\p{N}\s-]/gu, "").trim().replace(/\s+/g, "-");
const idsOf = file => {
  if (!existsSync(join(ROOT, file))) return null;
  const text = readFileSync(join(ROOT, file), "utf8");
  const ids = new Set([...text.matchAll(/id="([^"]+)"/g)].map(m => m[1]));
  for (const m of text.matchAll(/^#{1,6}\s+(.*)$/gm)) ids.add(slug(m[1]));
  return ids;
};
const exists = f => existsSync(join(ROOT, f));
const lang_of = page => (page.endsWith(".ru.md") ? "ru" : "en");
const out = [], external = [];
for (const page of pages) {
  const text = readFileSync(join(ROOT, page), "utf8");
  for (const m of text.matchAll(/\[([^\]]*)\]\(([^)\s]+)\)/g)) {
    const href = m[2];
    const hashAt = href.indexOf("#");
    const path = hashAt < 0 ? href : href.slice(0, hashAt);
    const frag = hashAt < 0 ? "" : href.slice(hashAt + 1);
    if (/^https?:\/\//.test(href)) { external.push(`EXT  ${page.padEnd(20)} ${href}`); continue; }
    let target, kind, sources = [], lang = lang_of(page);
    if (path.startsWith("read.html?")) {
      kind = "reader";
      const q = new URLSearchParams(path.slice("read.html?".length));
      const doc = q.get("doc"); lang = q.get("lang") || lang;
      if (BOOK[doc]) target = `${BOOK[doc]}.${lang}.md`;
      else if (PAGE[doc]) target = `${PAGE[doc]}.${lang}.md`;
      else if (doc.startsWith("operators/")) target = `html/${doc}`;
      else target = doc;
      if (HTML_SRC[doc]) sources.push(`${HTML_SRC[doc]}.${lang}.md`);
    } else if (/^(patterns|examples|operators|index)\.html$/.test(path.split("?")[0])) {
      kind = "page";
      const bare = path.split("?")[0];
      lang = new URLSearchParams(path.split("?")[1] || "").get("lang") || lang;
      target = `html/${bare}`;
      if (bare === "index.html") sources.push(`html/index.${lang}.md`);
    } else {
      kind = "body";
      target = normalize(join("html", path)).split("\\").join("/");
      const canon = /^LMX_(semantics|grammar|semantics_guide)\.(ru|en)\.md$/.exec(path);
      if (!exists(target) && canon) target = `docs/spec/${path}`;
    }
    let ok = exists(target);
    let why = "";
    if (ok && frag) {
      sources = [target, ...sources];
      const found = sources.some(f => { const ids = idsOf(f); return ids && ids.has(frag); });
      if (!found) { ok = false; why = `anchor #${frag} not found in ${sources.filter(f => idsOf(f)).join(" or ") || target}`; }
    }
    out.push(`${ok ? "OK  " : "FAIL"} ${page.padEnd(20)} ${kind.padEnd(6)} ${href}  -> ${target}${why ? "  (" + why + ")" : ""}`);
  }
}
console.log(out.join("\n"));
console.log(`internal: ${out.length} links, failing: ${out.filter(r => r.startsWith("FAIL")).length}`);
console.log(`external (checked separately): ${external.length}`);
console.log(external.join("\n"));
