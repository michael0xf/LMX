import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { createRequire } from "node:module";
import { runInNewContext } from "node:vm";
import { installDetailsBlocks } from "../../html/markdown-details.mjs";

const require = createRequire(import.meta.url);
const markdownit = require("../../html/vendor/markdown-it.min.js");
function parser() {
  const md = markdownit({ html: false });
  installDetailsBlocks(md);
  return md;
}

test("the real libtess2 reference renders both disclosures without changing their text", () => {
  const source = readFileSync(new URL("../../docs/core_catalog/bindings/help/text_hash_extra_libtess2.ru.md", import.meta.url), "utf8");
  const md = parser();
  const html = md.render(source);
  assert.equal((html.match(/<details>/g) || []).length, 2);
  assert.equal((html.match(/<summary>Подробности из документации библиотеки<\/summary>/g) || []).length, 2);
  assert.equal((html.match(/<\/details>/g) || []).length, 2);
  assert.doesNotMatch(html, /&lt;\/?(?:details|summary)&gt;/);
  assert.ok(html.includes("tessNewTess()"));
  assert.ok(html.includes("tessTesselate()"));
  installDetailsBlocks(md);
  assert.equal(md.render(source), html, "Installing the extension twice does not duplicate rules");
});

test("summary and body retain normal Markdown, link safety, source maps and exact code", () => {
  const source = [
    "<details>", "<summary>Read **details** and [source](lib.c)</summary>", "",
    "## Method", "", "[Manual](manual.md#section)", "",
    "| Name | Value |", "| --- | --- |", "| length | 3 |", "",
    "```c", "printf(\"<details>\");", "", "```", "",
    "<script>alert(1)</script>", "[unsafe](javascript:alert(1))", "</details>", "Outside.",
  ].join("\n");
  const md = parser();
  const html = md.render(source);
  assert.match(html, /<summary>Read <strong>details<\/strong> and <a href="lib.c">source<\/a><\/summary>/);
  assert.match(html, /<h2>Method<\/h2>/);
  assert.match(html, /<a href="manual.md#section">Manual<\/a>/);
  assert.match(html, /<td>length<\/td>/);
  assert.match(html, /&lt;script&gt;alert\(1\)&lt;\/script&gt;/);
  assert.doesNotMatch(html, /<script|href="javascript:/);
  assert.match(html, /<\/details>\n<p>Outside\.<\/p>/);
  const tokens = md.parse(source, {});
  assert.deepEqual(tokens.find(token => token.type === "details_open").map, [0, 19]);
  assert.deepEqual(tokens.find(token => token.type === "summary_open").map, [1, 2]);
  const code = tokens.find(token => token.type === "fence");
  assert.equal(code.content, "printf(\"<details>\");\n\n");
  assert.deepEqual(code.map, [11, 15]);
  assert.ok(tokens.some(token => token.type === "inline" && token.content === "Method"));
});

test("nested disclosures, lists and quotes close at their own block boundary", () => {
  const md = parser();
  const nested = md.render("<details>\n<summary>Outer</summary>\n<details>\n<summary>Inner</summary>\n- first\n- second\n</details>\nOuter body\n</details>\nAfter");
  assert.match(nested, /<li>second<\/li>\n<\/ul>\n<\/details>\n<p>Outer body<\/p>\n<\/details>\n<p>After<\/p>/);
  const list = md.render("- Item\n\n  <details>\n  <summary>Folded</summary>\n  Body\n  </details>\n\n- After");
  assert.match(list, /<details>\n<summary>Folded<\/summary>\n<p>Body<\/p>\n<\/details>\n<\/li>/);
  const quote = md.render("> <details>\n> <summary>Folded</summary>\n> Body\n> </details>\nAfter");
  assert.match(quote, /<blockquote>\n<details>/);
  assert.match(quote, /<\/details>\n<\/blockquote>\n<p>After<\/p>/);
  const quotedClose = md.render("<details>\n<summary>Folded</summary>\n> </details>\n\nBody\n</details>");
  assert.match(quotedClose, /<blockquote>\n<p>&lt;\/details&gt;<\/p>\n<\/blockquote>\n<p>Body<\/p>\n<\/details>/);
});

test("code fences and indented code preserve literal disclosure tags", () => {
  const md = parser();
  const plain = markdownit({ html: false });
  for (const source of [
    "```html\n<details>\n<summary>Literal</summary>\nBody\n</details>\n```",
    "    <details>\n    <summary>Literal</summary>\n    Body\n    </details>",
    "Use `<details>` with `<summary>`, then `</details>`.",
  ]) assert.equal(md.render(source), plain.render(source));
  const html = md.render("<details>\n<summary>Folded</summary>\n~~~html\n</details>\n<details>\n~~~\n\n    </details>\n\nAfter code\n</details>");
  assert.equal((html.match(/<details>/g) || []).length, 1);
  assert.equal((html.match(/<\/details>/g) || []).length, 1);
  assert.match(html, /<code class="language-html">&lt;\/details&gt;\n&lt;details&gt;\n<\/code>/);
  assert.match(html, /<pre><code>&lt;\/details&gt;\n<\/code><\/pre>/);
  assert.match(html, /<p>After code<\/p>\n<\/details>/);
});

test("multiline summaries allow inline Markdown while unsupported HTML remains escaped", () => {
  const md = parser();
  assert.equal(md.render("<details>\n\n<summary>\nOne **title**\n</summary>\nBody\n</details>"),
    "<details>\n<summary>One <strong>title</strong></summary>\n<p>Body</p>\n</details>\n");
  const plain = markdownit({ html: false });
  for (const source of [
    "<details open>\n<summary>Title</summary>\nBody\n</details>",
    "<details onclick=\"alert(1)\">\n<summary>Title</summary>\nBody\n</details>",
    "<details>\n<summary onclick=\"alert(1)\">Title</summary>\nBody\n</details>",
    "<details>\n<summary>Title</summary> trailing\nBody\n</details>",
    "<details>\n<summary>Unclosed</summary>\nBody",
    "<details>\nNo summary\n</details>",
    "<summary>Standalone</summary>", "</details>",
    "<div>Other raw HTML</div>",
  ]) assert.equal(md.render(source), plain.render(source), source);
});

const navigation = readFileSync(new URL("../../html/navigation.js", import.meta.url), "utf8");
function between(first, next) {
  const start = navigation.indexOf(first);
  const end = navigation.indexOf(next, start + first.length);
  assert.ok(start >= 0 && end > start);
  return navigation.slice(start, end);
}
function navigationApi(globals = {}) {
  return runInNewContext(
    between("  const rawSourceRows =", "  const lineNumberForNode =")
    + between("  const currentLineNumber =", "  const syncHashToCurrentPage =")
    + between("  const selectRange =", "  const hideSearchNotice =")
    + between("  const rangeTop =", "  const findFromViewport =")
    + between("  const scrollToPageIndex =", "  const maxScrollTop =")
    + between("  const scrollToHashTarget =", "  const openHashPage =")
    + "\n({ closedDetailsForNode, revealDetailsForNode, currentLineNumber, closestLineRow, rangeTop, selectRange, scrollToPageIndex, scrollToHashTarget });",
    { window: { scrollY: 0 }, toolbarOffset: () => 40, ...globals },
  );
}
function element(tagName, parentElement = null, props = {}) {
  const node = { tagName, parentElement, children: [], ...props,
    contains(other) { for (; other; other = other.parentElement) if (other === this) return true; return false; },
    closest(selector) {
      for (let current = this; current; current = current.parentElement)
        if (selector === "details" ? current.tagName === "DETAILS" : selector === ".doc-page" && current.dataset?.docPage) return current;
      return null;
    },
  };
  parentElement?.children.push(node);
  return node;
}
function disclosure(parent = null, top = 30) {
  const details = element("DETAILS", parent, { open: false });
  const summary = element("SUMMARY", details, { getBoundingClientRect: () => ({ top }) });
  const content = element("P", details);
  return { details, summary, content };
}

test("hidden body rows do not overwrite the current position but remain direct jump targets", () => {
  const page = element("SECTION", null, { dataset: { rawSource: "false", docPage: true } });
  const first = element("P", page, { dataset: { line: "1" }, getBoundingClientRect: () => ({ top: 0 }) });
  const fold = disclosure(page);
  fold.summary.dataset = { line: "2" };
  fold.content.dataset = { line: "3" };
  fold.content.getBoundingClientRect = () => ({ top: 0 });
  const after = element("P", page, { dataset: { line: "4" }, getBoundingClientRect: () => ({ top: 120 }) });
  page.querySelectorAll = () => [first, fold.summary, fold.content, after];
  const api = navigationApi();
  assert.equal(api.currentLineNumber(page), 2);
  assert.equal(api.closedDetailsForNode(fold.summary), null);
  assert.equal(api.closestLineRow(page, 3), fold.content);
  assert.equal(fold.details.open, false);
});

test("nested search uses the visible summary position and opens only ancestors hiding its target", () => {
  const outer = disclosure(null, 100);
  const inner = disclosure(outer.content, 80);
  const text = { parentElement: inner.content };
  const range = { startContainer: text, endContainer: text, getBoundingClientRect: () => ({ top: 77 }) };
  const api = navigationApi({ makeRange: () => range });
  assert.equal(api.rangeTop({}), 100);
  assert.equal(outer.details.open, false, "Looking for matches does not expand every disclosure");
  api.revealDetailsForNode(inner.summary);
  assert.equal(outer.details.open, true);
  assert.equal(inner.details.open, false, "An inner summary does not need its own body open");
  assert.equal(api.rangeTop({}), 80);
  api.revealDetailsForNode(text);
  assert.equal(inner.details.open, true);
  assert.equal(api.rangeTop({}), 77);
});

test("selecting a search result reveals the body before selection and scrolling", () => {
  const fold = disclosure();
  const text = { parentElement: fold.content };
  const range = { startContainer: text, endContainer: text };
  let selected = null, centered = 0;
  const api = navigationApi({
    window: { getSelection: () => ({ removeAllRanges() {}, addRange(value) {
      assert.equal(fold.details.open, true); selected = value;
    } }), requestAnimationFrame: callback => callback() },
    centerTarget: value => { assert.equal(fold.details.open, true); assert.equal(value, range); centered++; },
  });
  api.selectRange(range);
  assert.equal(selected, range);
  assert.equal(centered, 2);
});

test("numeric and named anchors reveal hidden ancestors before their position is measured", () => {
  const page = element("SECTION", null, { dataset: { rawSource: "false", docPage: true } });
  const fold = disclosure(page);
  fold.summary.dataset = { line: "1" };
  fold.content.dataset = { line: "2" };
  page.querySelectorAll = () => [fold.summary, fold.content];
  let measured = 0, scrolled = 0, hashLine = null;
  const api = navigationApi({
    pages: [page], location: { hash: "#inside" }, locationFromHash: () => null,
    document: { getElementById: id => id === "md-inside" ? fold.content : null },
    pageTop: node => { assert.equal(fold.details.open, true); assert.equal(node, fold.content); measured++; return 200; },
    scrollToTop: top => { assert.equal(top, 200); scrolled++; },
    replacePageHash: (target, line) => { assert.equal(target, page); hashLine = line; }, resetSearch() {},
  });
  api.scrollToPageIndex(0, "auto", false, 2);
  assert.equal(hashLine, 2);
  fold.details.open = false;
  api.scrollToHashTarget();
  assert.equal(measured, 2);
  assert.equal(scrolled, 2);
});

test("disclosure toggles and scrolls share the existing debounced position synchronization", () => {
  const timers = new Map(), listeners = new Map();
  let nextTimer = 0, synced = 0;
  runInNewContext("let scrollHashTimer = 0;\n"
    + between("  const scheduleHashSync =", "  const scrollToHashTarget ="), {
    window: {
      clearTimeout: timer => timers.delete(timer),
      setTimeout: (callback, delay) => { assert.equal(delay, 120); timers.set(++nextTimer, callback); return nextTimer; },
      addEventListener: (type, callback) => listeners.set(type, callback),
    },
    root: { addEventListener(type, callback, capture) {
      assert.equal(type, "toggle");
      assert.equal(capture, true, "Native toggle must be captured because it does not bubble");
      listeners.set(type, callback);
    } },
    syncHashToCurrentPage: () => synced++,
  });
  listeners.get("toggle")({ target: { tagName: "DIV" } });
  assert.equal(timers.size, 0, "Other toggle controls do not affect the reading position");
  listeners.get("toggle")({ target: { tagName: "DETAILS" } });
  assert.equal(timers.size, 1);
  listeners.get("scroll")();
  listeners.get("toggle")({ target: { tagName: "DETAILS" } });
  assert.equal(timers.size, 1, "Consecutive scroll and toggle events replace the same pending update");
  assert.equal(nextTimer, 3);
  for (const callback of timers.values()) callback();
  assert.equal(synced, 1);
});
