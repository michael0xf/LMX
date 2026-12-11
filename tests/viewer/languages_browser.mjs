#!/usr/bin/env node
/** Actual comparative source displays and clipboard checks; no example is executed. */
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFile, mkdir, writeFile } from "node:fs/promises";
import { createServer } from "node:http";
import { createRequire } from "node:module";
import { extname, join, resolve, sep } from "node:path";
import { fileURLToPath } from "node:url";
import { comparisonCases, aliasCases, rawLanguageCases, primaryComparison, loadComparisonCase } from "./language_cases.mjs";

const project = fileURLToPath(new URL("../../", import.meta.url));
const require = createRequire(import.meta.url);
const markdown = require("../../html/vendor/markdown-it.min.js")();
let playwright;
try { playwright = require("playwright"); }
catch (error) {
  if (!process.env.CODEX_PRIMARY_RUNTIME_NODE_MODULES) throw error;
  playwright = require(join(process.env.CODEX_PRIMARY_RUNTIME_NODE_MODULES, "playwright"));
}
const option = (name, fallback) => {
  const index = process.argv.indexOf(name);
  return index < 0 ? fallback : process.argv[index + 1];
};
const engine = option("--browser", "chromium");
assert.ok(["chromium", "firefox"].includes(engine));
const output = resolve(option("--output-dir", join(project, "build2/viewer-fixes-20261208")));
await mkdir(output, { recursive: true });
const sha256 = value => createHash("sha256").update(value).digest("hex");
const cases = [...comparisonCases, ...aliasCases].map(loadComparisonCase);
const primaryText = await readFile(join(project, primaryComparison), "utf8");
const primaryFences = markdown.parse(primaryText, {}).filter(token => token.type === "fence");
const primaryCases = comparisonCases.filter(item => item.path === primaryComparison).map(loadComparisonCase);
assert.equal(primaryCases.length, 7, "The actual Iterator comparison covers seven foreign languages");
const unknown = "raw <script>window.__foreignSourceExecuted=2</script>\n\n    unknown = 42\n";
const inertJavascript = 'const inert = "<script>window.__foreignSourceExecuted=3</script><img src=x onerror=alert(1)>";\nwindow.__foreignSourceExecuted = 1;\n';
const cNames = "int throw = 1;\nint template = 2;\n";
const cppKeywords = "template<class T>\nT again(T value) {\n    throw value;\n}\n";
const fence = (label, text) => `\n\n\`\`\`\`${label}\n${text.endsWith("\n") ? text : text + "\n"}\`\`\`\`\n`;
const fixture = "# Actual comparative language blocks\n" + cases.map(item =>
  `\n## ${item.label}: ${item.path}:${item.openingLine}\n` + fence(item.label, item.text)).join("")
  + "\n## Separate C and C++ grammars\n" + fence("c", cNames) + fence("cpp", cppKeywords)
  + "\n## Inert source safety probe\n" + fence("javascript", inertJavascript)
  + "\n## Plain and unknown fallback\n" + fence("text", unknown) + fence("unknown-display-language", unknown);
const fixturePath = "html/languages-browser-actual-blocks.md";
const assets = ["html/read.html", "html/reader.js", "html/navigation.js", "html/viewer.css",
  "html/c-highlight.mjs", "html/code-languages.mjs", "html/source-links.mjs",
  "html/fractal.js", "html/navigation-trail.mjs", "html/navigation-context-codec.mjs", "html/markdown-details.mjs",
  "lmx-dev/js-parser/highlight.mjs", "lmx-dev/js-parser/lexer.mjs",
  "html/vendor/prism-1.30.0/prism-languages.mjs", "html/vendor/markdown-it.min.js",
  "tests/viewer/language_cases.mjs", "tests/viewer/languages_browser.mjs"];
const sourcePaths = [...new Set([...cases.map(item => item.path), ...rawLanguageCases.map(item => item.path)])];
const inputHashes = Object.fromEntries(await Promise.all([...assets, ...sourcePaths].map(async path =>
  [path, sha256(await readFile(join(project, path)))])));
const palette = {
  name: "rgb(85, 255, 255)", punctuation: "rgb(255, 255, 255)", operator: "rgb(255, 85, 85)",
  constant: "rgb(170, 170, 255)",
  number: "rgb(255, 85, 255)", function: "rgb(255, 255, 85)", keyword: "rgb(85, 170, 255)",
  type: "rgb(85, 255, 85)", comment: "rgb(170, 170, 170)", preprocessor: "rgb(170, 85, 255)",
  string: "rgb(255, 170, 0)",
};
assert.equal(new Set(Object.values(palette)).size, Object.keys(palette).length, "All recognized Prism roles have unique colours");
const lmxPalette = { name: palette.name, head: palette.type, call: palette.function, door: palette.preprocessor,
  number: palette.number, string: palette.string, comment: palette.comment, operator: palette.operator, punctuation: palette.punctuation };
assert.equal(new Set(Object.values(lmxPalette)).size, Object.keys(lmxPalette).length, "All recognized LMX roles have unique colours");
// These probes come from explicit syntax in the actual examples. No inference
// from capitalization, identifier suffixes or unknown value types is tested.
const probes = {
  bash: [["&&", "operator"]],
  c: [["static", "keyword"], ["nk_rect", "type"], ["20", "number"], ['"About"', "string"]],
  cpp: [["struct", "keyword"], ["int", "type"], ["next", "function"], ["3", "number"]],
  csharp: [["class", "keyword"], ["int", "type"], ["Next", "function"], ["3", "number"]],
  ebnf: [['"["', "string"]],
  erlang: [["receive", "keyword"], ["gather", "function"], ["0", "number"]],
  go: [["func", "keyword"], ["int", "type"], ["next", "function"], ["3", "number"]],
  haskell: [["module", "keyword"], ["data", "keyword"], ["5", "number"]],
  java: [["class", "keyword"], ["int", "type"], ["next", "function"], ["3", "number"]],
  javascript: [["function", "keyword"], ["frames", "function"], ['"InvalidStep"', "string"], ["0", "number"]],
  json: [["2", "number"]],
  julia: [["function", "keyword"], ["example", "function"], ['"count"', "string"], ["0", "number"]],
  lisp: [["defun", "keyword"], ["42", "number"]],
  perl: [["sub", "keyword"], ['"SequenceType\\n"', "string"], ["0", "number"]],
  python: [["class", "keyword"], ["__init__", "function"], ["3", "number"]],
  rust: [["fn", "keyword"], ["i32", "type"], ["next", "function"], ["3", "number"]],
  scala: [["object", "keyword"], ["Int", "type"], ["severity", "function"], ['"resource"', "string"]],
  typescript: [["class", "keyword"], ["number", "type"], ["iterate", "function"], ["0", "number"]],
};

const mime = { ".html": "text/html", ".js": "text/javascript", ".mjs": "text/javascript", ".css": "text/css",
  ".json": "application/json", ".svg": "image/svg+xml", ".png": "image/png" };
const server = createServer(async (request, response) => {
  try {
    const pathname = decodeURIComponent(new URL(request.url, "http://localhost").pathname);
    if (!pathname.startsWith("/LMX/")) { response.writeHead(404).end(); return; }
    const relative = pathname.slice("/LMX/".length), path = resolve(project, relative);
    if (!path.startsWith(project.endsWith(sep) ? project : project + sep)) { response.writeHead(403).end(); return; }
    const bytes = relative === fixturePath ? Buffer.from(fixture) : await readFile(path);
    response.writeHead(200, { "Content-Type": (mime[extname(path)] || "text/plain") + "; charset=utf-8", "Cache-Control": "no-store" });
    response.end(bytes);
  } catch { response.writeHead(404).end(); }
});
await new Promise(resolve => server.listen(0, "127.0.0.1", resolve));
const origin = "http://127.0.0.1:" + server.address().port;
const reader = doc => origin + "/LMX/html/read.html?" + new URLSearchParams({ doc, lang: "en" });
const checks = [], pageErrors = [], externalRequests = [], renderedCases = [];
const report = { result: "RUNNING", engine, inputHashes, palette, lmxPalette, sourceExecution: "NOT_RUN",
  actualLanguageCount: comparisonCases.length, actualAliasCaseCount: aliasCases.length,
  extractedFixtureSha256: sha256(fixture), checks, renderedCases, pageErrors, externalRequests };
let browser, page, failure;

async function open(doc) {
  await page.goto(reader(doc));
  await page.locator('.doc-page[aria-busy="false"]').waitFor();
  await page.locator(".doc-page pre").first().waitFor();
}

async function copy(pre, text) {
  await pre.evaluate(node => {
    document.activeElement?.blur();
    const range = document.createRange(); range.selectNodeContents(node);
    const selection = getSelection(); selection.removeAllRanges(); selection.addRange(range);
  });
  await page.keyboard.press("Control+C");
  assert.equal(await page.evaluate(() => navigator.clipboard.readText()), text, "Clipboard preserves the full original multiline source");
}

async function display(pre, item, { clipboard = false, semanticProbes = true, substantive = true } = {}) {
  assert.equal(await pre.textContent(), item.text, `${item.label || item.language}: exact text including blank/final lines`);
  assert.equal(await pre.locator("script,img,iframe,object,embed").count(), 0, "Source markup remains literal data");
  const cFamily = item.language === "c" || item.language === "cpp";
  assert.equal(await pre.evaluate((node, family) => node.classList.contains(family ? "c-highlight" : "prism-highlight"), cFamily), true);
  assert.equal(await pre.evaluate(node => node.classList.contains("terminal-source")), false);
  const prefix = cFamily ? "c" : "prism";
  const spans = await pre.locator(`.${prefix}-token`).evaluateAll((nodes, prefix) => nodes.map(node => ({
    text: node.textContent, kind: [...node.classList].find(name => name.startsWith(prefix + "-token-"))?.slice(prefix.length + 7),
    color: getComputedStyle(node).color,
  })), prefix);
  const kinds = [...new Set(spans.map(span => span.kind))].sort();
  if (substantive) assert.ok(kinds.some(kind => kind !== "name"), `Only plain names rendered for ${item.language}`);
  else if (!spans.length) assert.equal(await pre.locator(".line-content").first().evaluate(node => getComputedStyle(node).color), palette.name,
    "A command-name-only alias example needs no invented semantic spans");
  for (const span of spans) {
    assert.ok(Object.hasOwn(palette, span.kind), `Unmapped display role ${span.kind}`);
    assert.equal(span.color, palette[span.kind], `${item.language}/${span.kind} uses the shared EGA palette`);
  }
  if (semanticProbes) for (const [text, kind] of probes[item.language] || [])
    assert.ok(spans.some(span => span.kind === kind && span.text.trim() === text), `${item.language}: ${JSON.stringify(text)} must be ${kind}`);
  if (clipboard) await copy(pre, item.text);
  return { language: item.language, label: item.label, path: item.path, openingLine: item.openingLine,
    sourceSha256: sha256(item.text), chars: item.text.length, semanticRoles: kinds,
    exactText: true, clipboardExact: clipboard, semanticProbes: semanticProbes ? probes[item.language] || [] : [] };
}

try {
  const launch = engine === "chromium" ? { headless: true, args: ["--no-sandbox"] }
    : { headless: true, firefoxUserPrefs: { "dom.events.testing.asyncClipboard": true } };
  const executable = engine === "chromium" ? process.env.CHROMIUM_EXECUTABLE : process.env.FIREFOX_EXECUTABLE;
  if (executable) launch.executablePath = resolve(project, executable);
  browser = await playwright[engine].launch(launch);
  report.browser = await browser.version();
  const context = await browser.newContext({ viewport: { width: 1280, height: 1000 },
    ...(engine === "chromium" ? { permissions: ["clipboard-read", "clipboard-write"] } : {}) });
  await context.route("**/*", async route => {
    if (route.request().url().startsWith(origin + "/")) await route.continue();
    else { externalRequests.push(route.request().url()); await route.abort(); }
  });
  page = await context.newPage();
  page.setDefaultTimeout(30000);
  page.on("pageerror", error => pageErrors.push(error.message));
  await page.addInitScript(() => { window.__foreignSourceExecuted = 0; });

  await open(primaryComparison);
  let blocks = page.locator(".doc-page pre");
  assert.equal(await blocks.count(), primaryFences.length);
  for (const item of primaryCases) renderedCases.push(await display(blocks.nth(item.fenceIndex), item));
  assert.equal(await blocks.nth(0).textContent(), primaryFences[0].content);
  assert.equal(await blocks.nth(0).getAttribute("class"), "lmx-highlight");
  const lmxRoles = await blocks.nth(0).locator('.lmx-token').evaluateAll(nodes => nodes.map(node => ({
    kind: [...node.classList].find(name => name.startsWith('lmx-token-')).slice('lmx-token-'.length),
    color: getComputedStyle(node).color,
  })));
  for (const role of lmxRoles) assert.equal(role.color, lmxPalette[role.kind], 'LMX/' + role.kind);
  assert.equal(await blocks.nth(0).locator('.line-content').first().evaluate(node => getComputedStyle(node).color), lmxPalette.name);
  checks.push("Actual Iterator EN page: seven foreign grammars and LMX share associated, distinct EGA roles; exact LMX source retained");

  await open(fixturePath);
  blocks = page.locator(".doc-page pre");
  assert.equal(await blocks.count(), cases.length + 5);
  for (let index = 0; index < cases.length; index++) {
    const alias = index >= comparisonCases.length;
    renderedCases.push(await display(blocks.nth(index), cases[index], { clipboard: true,
      semanticProbes: !alias, substantive: !alias }));
  }
  checks.push("All 18 actual languages and two actual aliases preserve exact multiline text, full copying and shared semantic colors");

  const cIndex = cases.length, cppIndex = cases.length + 1;
  await display(blocks.nth(cIndex), { language: "c", text: cNames }, { semanticProbes: false });
  await display(blocks.nth(cppIndex), { language: "cpp", text: cppKeywords }, { semanticProbes: false });
  for (const spelling of ["throw", "template"]) {
    const names = await blocks.nth(cIndex).evaluate((pre, spelling) => {
      const found = [], nodes = document.createTreeWalker(pre, NodeFilter.SHOW_TEXT);
      while (nodes.nextNode()) if (nodes.currentNode.data.includes(spelling)) {
        const parent = nodes.currentNode.parentElement;
        found.push({ token: parent.closest(".c-token")?.className || null, color: getComputedStyle(parent).color });
      }
      return found;
    }, spelling);
    assert.ok(names.some(item => item.token === null && item.color === palette.name), `${spelling} uses the ordinary C identifier colour`);
    assert.equal(await blocks.nth(cIndex).locator(".c-token-keyword").filter({ hasText: new RegExp("^" + spelling + "$") }).count(), 0);
    assert.equal(await blocks.nth(cppIndex).locator(".c-token-keyword").filter({ hasText: new RegExp("^" + spelling + "$") }).count(), 1);
  }
  assert.ok(await blocks.nth(cppIndex).locator(".c-token-type").filter({ hasText: /^T$/ }).count() > 0);
  checks.push("C and C++ remain separate: throw/template are C names but C++ keywords; C++ template type uses the shared type colour");

  await display(blocks.nth(cases.length + 2), { language: "javascript", text: inertJavascript },
    { clipboard: true, semanticProbes: false });
  assert.equal(await page.evaluate(() => window.__foreignSourceExecuted), 0);
  assert.equal(await page.locator(".doc-page script,.doc-page img").count(), 0);
  checks.push("JavaScript statements and embedded script/img text are displayed without execution or DOM injection");
  for (const index of [cases.length + 3, cases.length + 4]) {
    const pre = blocks.nth(index);
    assert.equal(await pre.textContent(), unknown);
    assert.equal(await pre.getAttribute("class"), "terminal-source");
    assert.equal(await pre.locator(".line-content").first().evaluate(node => getComputedStyle(node).color), "rgb(80, 255, 102)");
    await copy(pre, unknown);
  }
  checks.push("Plain text and unknown labels retain exact green fallback and copying");

  for (const item of rawLanguageCases) {
    await open(item.path);
    const text = await readFile(join(project, item.path), "utf8");
    renderedCases.push(await display(page.locator(".doc-page pre"), { ...item, label: extname(item.path), text },
      { clipboard: true, semanticProbes: false }));
  }
  checks.push("Actual .py/.cs/.mjs/.jl source files route to their grammars and copy exactly without execution");
  assert.equal(await page.evaluate(() => window.__foreignSourceExecuted), 0);
  assert.deepEqual(pageErrors, []);
  assert.deepEqual(externalRequests, [], "No CDN, language runtime or other external request");
  for (const [path, expected] of Object.entries(inputHashes))
    assert.equal(sha256(await readFile(join(project, path))), expected, "Input changed during browser run: " + path);
  report.result = "PASS";
  report.network = "Local HTTP only; no external requests";
} catch (error) {
  failure = error;
  report.result = "FAIL";
  report.error = { name: error.name, message: error.message, stack: error.stack, pageUrl: page?.url() };
  if (page) { try { await page.screenshot({ path: join(output, `languages-browser-${engine}-failure.png`) }); } catch {} }
} finally {
  if (browser) await browser.close();
  await new Promise(resolve => server.close(resolve));
  await writeFile(join(output, `languages-browser-${engine}.json`), JSON.stringify(report, null, 2) + "\n");
}
console.log(JSON.stringify({ result: report.result, engine, checks: checks.length, renderedCases: renderedCases.length,
  report: join(output, `languages-browser-${engine}.json`), error: report.error?.message }, null, 2));
if (failure) throw failure;
