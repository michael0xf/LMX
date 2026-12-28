#!/usr/bin/env node
/** Actual-reader browser checks. Playwright is a test-only environment dependency. */
import assert from "node:assert/strict";
import { readFile, mkdir, writeFile } from "node:fs/promises";
import { createServer } from "node:http";
import { createRequire } from "node:module";
import { createHash } from "node:crypto";
import { resolve, extname, join, sep } from "node:path";
import { fileURLToPath } from "node:url";
import { performance } from "node:perf_hooks";

const project = fileURLToPath(new URL("../../", import.meta.url));
const require = createRequire(import.meta.url);
let playwright;
try { playwright = require("playwright"); }
catch (error) {
  if (!process.env.CODEX_PRIMARY_RUNTIME_NODE_MODULES) throw error;
  playwright = require(join(process.env.CODEX_PRIMARY_RUNTIME_NODE_MODULES, "playwright"));
}
const outputIndex = process.argv.indexOf("--output-dir");
const output = outputIndex < 0 ? null : resolve(process.argv[outputIndex + 1]);
const engineIndex = process.argv.indexOf("--browser");
const engine = engineIndex < 0 ? "chromium" : process.argv[engineIndex + 1];
const paletteOnly = process.argv.includes("--palette-only");
assert.ok(["chromium", "firefox"].includes(engine), "Supported test browsers: chromium, firefox");
if (output) await mkdir(output, { recursive: true });
const source = [
  "#include <stdint.h>",
  "#define SCALE(x) ((x) * 2) \\",
  "    /* macro continuation */ + 1",
  "/* Multiline C comment:",
  " * int return 42 <script> never becomes markup. */",
  "static int helper(int value) { return value; }",
  "int main(void) {",
  "    const char *restrict message = \"escaped \\\"text\\\" 😀 <script>window.pwned=1</script>\";",
  "    double fraction = 0x1.fp+2;",
  "    char character = '\\n';",
  "    wchar_t *wide = L\"wide string\";",
  "    return helper(SCALE(3));",
  "}",
  "#define BYTE_WRITTEN 0x00",
  "",
].join("\r\n");
const lmx = 'root:\n    x :int 42\n    text: "value"\n    run:\n        local(x + 1)\n        return: c.f(x) # note\n';
const other = 'first = "literal <script>"\n\n    second = 42\nlast = "😀"\n';
const cpp = '#include <functional>\nstruct Stop {};\nstruct Numbers {\n    int position = 0;\n    int next() {\n        if (position >= 3) throw Stop{};\n        return ++position;\n    }\n};\nint demo() { Numbers numbers; return numbers.next(); }\n';
const markdown = "# Viewer regression\n\n```C99\n" + source.replaceAll("\r\n", "\n")
  + "```\n\n```lm2\n" + lmx + "```\n\n```python\n" + other
  + "```\n\n```js\n" + other + "```\n\n```cpp\n" + cpp
  + "```\n\n```text\n" + other + "```\n";
const fixtures = new Map([["html/prism-test.md", markdown], ["html/foreign.txt", other]]);
const chunkComment = '/* ' + 'x'.repeat(1000) + ' */\r\n';
const chunkFunction = 'int needleFunction(void) { return 42; }\r\n';
const chunkedSource = chunkComment.repeat(1000) + chunkFunction + '// final\r\n';
fixtures.set('third_party/prism-reader-test/chunks.c', chunkedSource);
for (const suffix of ["C", "H", "h.in", "h.generic", "inc", "inl"]) {
  fixtures.set("third_party/prism-reader-test/palette." + suffix, source);
}
const mime = { ".html": "text/html", ".js": "text/javascript", ".mjs": "text/javascript", ".css": "text/css",
  ".json": "application/json", ".svg": "image/svg+xml", ".png": "image/png" };
const server = createServer(async (request, response) => {
  try {
    const pathname = decodeURIComponent(new URL(request.url, "http://localhost").pathname);
    if (!pathname.startsWith("/LMX/")) { response.writeHead(404).end(); return; }
    const relative = pathname.slice("/LMX/".length);
    const path = resolve(project, relative);
    if (!path.startsWith(project.endsWith(sep) ? project : project + sep)) { response.writeHead(403).end(); return; }
    const body = fixtures.has(relative) ? Buffer.from(fixtures.get(relative)) : await readFile(path);
    response.writeHead(200, { "Content-Type": (mime[extname(path)] || "text/plain") + "; charset=utf-8", "Cache-Control": "no-store" });
    response.end(body);
  } catch { response.writeHead(404).end(); }
});
await new Promise(resolve => server.listen(0, "127.0.0.1", resolve));
const origin = "http://127.0.0.1:" + server.address().port;
const reader = (doc, hash = "") => origin + "/LMX/html/read.html?" + new URLSearchParams({ doc, lang: "en" }) + hash;
const checks = [];
let browser;

async function loaded(page, doc, hash = "") {
  await page.goto(reader(doc, hash));
  await page.locator('.doc-page[aria-busy="false"]').waitFor();
  await page.locator(".doc-page pre").first().waitFor();
}

async function exactText(page, expected, selector = ".doc-page pre") {
  assert.equal(await page.locator(selector).first().textContent(), expected);
  assert.equal(await page.locator(selector + " .line-number").first().textContent(), "");
  assert.equal(await page.locator(selector + " script").count(), 0);
  assert.equal(await page.evaluate(() => window.pwned), undefined);
}

try {
  const launch = engine === "chromium"
    ? { headless: true, args: ["--no-sandbox", "--enable-precise-memory-info"] }
    : { headless: true, firefoxUserPrefs: { "dom.events.testing.asyncClipboard": true } };
  const executable = engine === "chromium" ? process.env.CHROMIUM_EXECUTABLE : process.env.FIREFOX_EXECUTABLE;
  if (executable) launch.executablePath = executable;
  browser = await playwright[engine].launch(launch);
  const context = await browser.newContext({ viewport: { width: 1280, height: 1080 },
    ...(engine === "chromium" ? { permissions: ["clipboard-read", "clipboard-write"] } : {}) });
  const page = await context.newPage();
  const errors = [];
  const requests = [];
  page.on("pageerror", error => errors.push(error.message));
  page.on("request", request => requests.push(request.url()));

  await loaded(page, "html/foreign.txt");
  await exactText(page, other);
  assert.equal(await page.locator("pre.terminal-source").count(), 1);
  assert.equal(requests.some(url => /c-highlight|prism-1\.30\.0/.test(url)), false);
  checks.push("Prism stays unloaded for a plain-text source file");
  await page.evaluate(() => {
    const range = document.createRange(); range.selectNodeContents(document.querySelector("pre"));
    const selection = getSelection(); selection.removeAllRanges(); selection.addRange(range);
  });
  await page.keyboard.press("Control+C");
  assert.equal(await page.evaluate(() => navigator.clipboard.readText()), other);
  await page.keyboard.press("Control+A");
  await page.keyboard.press("Control+C");
  assert.equal(await page.evaluate(() => navigator.clipboard.readText()), other);
  checks.push("Green raw-source fragment and page Select All copy preserve blank lines, indentation and final newline");

  await loaded(page, "third_party/prism-reader-test/palette.C", "#line-12");
  await exactText(page, source);
  assert.equal(await page.locator("pre.c-highlight").count(), 1);
  assert.equal(await page.locator("pre.terminal-source,pre.lmx-highlight").count(), 0);
  assert.equal(await page.locator("#line-12 .line-content").textContent(), "    return helper(SCALE(3));\r\n");
  assert.equal(await page.evaluate(() => Object.hasOwn(window, "Prism")), false);
  const colours = {
    ".line-content": "rgb(85, 255, 255)", ".c-token-punctuation": "rgb(255, 255, 255)",
    ".c-token-operator": "rgb(255, 85, 85)", ".c-token-constant": "rgb(170, 170, 255)",
    ".c-token-number": "rgb(255, 85, 255)", ".c-token-function": "rgb(255, 255, 85)",
    ".c-token-keyword": "rgb(85, 170, 255)", ".c-token-type": "rgb(85, 255, 85)",
    ".c-token-comment": "rgb(170, 170, 170)", ".c-token-preprocessor": "rgb(170, 85, 255)",
    ".c-token-string": "rgb(255, 170, 0)",
  };
  assert.equal(new Set(Object.values(colours)).size, Object.keys(colours).length, "All eleven recognized source roles have distinct colours");
  for (const [selector, expected] of Object.entries(colours)) {
    assert.equal(await page.locator("pre.c-highlight " + selector).first().evaluate(node => getComputedStyle(node).color), expected, selector);
  }
  checks.push("C source, line anchor, exact CRLF/final newline, safe DOM and all eleven distinct palette colours");

  await page.evaluate(() => {
    const range = document.createRange(); range.selectNodeContents(document.querySelector("pre"));
    const selection = getSelection(); selection.removeAllRanges(); selection.addRange(range);
  });
  await page.keyboard.press("Control+C");
  const clipboard = await page.evaluate(() => navigator.clipboard.readText());
  assert.equal(clipboard, source);
  checks.push("Browser copy keeps exact CRLF and final newline without gutters");
  await page.locator("[data-find-input]").fill("return helper");
  await page.locator("[data-find-input]").press("Enter");
  await page.waitForFunction(() => getSelection()?.toString() === "return helper");
  await page.keyboard.press("Control+C");
  assert.equal(await page.evaluate(() => navigator.clipboard.readText()), "return helper");
  checks.push("Reader search selects across keyword, whitespace and function spans");
  await page.locator("[data-find-input]").fill("input-only");
  await page.locator("[data-find-input]").press("Control+A");
  await page.keyboard.press("Control+C");
  assert.equal(await page.evaluate(() => navigator.clipboard.readText()), "input-only");
  checks.push("Partial source copying is exact; a focused search input keeps native copying");
  await page.emulateMedia({ media: "print" });
  for (const selector of Object.keys(colours)) {
    assert.equal(await page.locator("pre.c-highlight " + selector).first().evaluate(node => getComputedStyle(node).color), "rgb(0, 0, 0)");
  }
  await page.emulateMedia({ media: "screen" });
  checks.push("Printing renders C tokens in black");

  for (const suffix of ["H", "h.in", "h.generic", "inc", "inl"]) {
    await loaded(page, "third_party/prism-reader-test/palette." + suffix);
    await exactText(page, source);
    assert.equal(await page.locator("pre.c-highlight").count(), 1);
  }
  checks.push("Uppercase header, header templates and C inline fragments use C highlighting");

  await loaded(page, "html/prism-test.md");
  const blocks = page.locator(".doc-page pre");
  assert.equal(await blocks.count(), 6);
  await page.setViewportSize({width: 375, height: 760});
  const layout = await blocks.evaluateAll(nodes => nodes.map(pre => ({
    wrap: getComputedStyle(pre.querySelector(".line-content")).whiteSpace,
    overflow: pre.scrollWidth > pre.clientWidth
  })));
  assert.deepEqual(layout.map(item => item.wrap), ["pre", "pre", "pre", "pre", "pre", "pre-wrap"]);
  assert.ok(layout[0].overflow && !layout[5].overflow);
  assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= document.documentElement.clientWidth + 1));
  await page.locator("[data-find-input]").fill("window.pwned");
  await page.locator("[data-find-input]").press("Enter");
  await page.waitForFunction(() => getSelection()?.toString() === "window.pwned");
  assert.ok(await blocks.first().evaluate(pre => {
    const hit = getSelection().getRangeAt(0).getBoundingClientRect(), box = pre.getBoundingClientRect();
    return pre.scrollLeft > 0 && hit.left >= box.left - 1 && hit.right <= box.right + 1;
  }));
  await page.setViewportSize({width: 1280, height: 1080});
  checks.push("Only code scrolls horizontally on narrow screens and find reveals offscreen columns");
  assert.equal(await blocks.nth(0).textContent(), source.replaceAll("\r\n", "\n"));
  assert.equal(await blocks.nth(1).textContent(), lmx);
  assert.equal(await blocks.nth(1).getAttribute("class"), "lmx-highlight");
  const lmxColours = {
    ".line-content": colours[".line-content"], ".lmx-token-call": colours[".c-token-function"],
    ".lmx-token-head": colours[".c-token-type"], ".lmx-token-door": colours[".c-token-preprocessor"],
    ".lmx-token-number": colours[".c-token-number"], ".lmx-token-string": colours[".c-token-string"],
    ".lmx-token-comment": colours[".c-token-comment"], ".lmx-token-operator": colours[".c-token-operator"],
    ".lmx-token-punctuation": colours[".c-token-punctuation"],
  };
  assert.equal(new Set(Object.values(lmxColours)).size, Object.keys(lmxColours).length, "All nine LMX roles have distinct colours");
  for (const [selector, expected] of Object.entries(lmxColours)) {
    assert.equal(await blocks.nth(1).locator(selector).first().evaluate(node => getComputedStyle(node).color), expected, selector);
  }
  const lmxScreenshot = paletteOnly && output ? join(output, "lmx-ega-v47.png") : null;
  if (lmxScreenshot) {
    await blocks.nth(1).locator('.line-row').first().evaluate(node => { location.hash = '#' + node.id; });
    await page.evaluate(async () => {
      await document.fonts.ready;
      for (let index = 0; index < 3; index++) await new Promise(resolve => requestAnimationFrame(resolve));
    });
    await page.screenshot({ path: lmxScreenshot });
  }
  for (let i = 2; i < 4; i++) {
    assert.equal(await blocks.nth(i).textContent(), other);
    assert.equal(await blocks.nth(i).getAttribute("class"), "prism-highlight");
    assert.equal(await blocks.nth(i).locator(".line-content").first().evaluate(node => getComputedStyle(node).color), "rgb(85, 255, 255)");
    assert.equal(await blocks.nth(i).locator(".prism-token-number").first().evaluate(node => getComputedStyle(node).color), "rgb(255, 85, 255)");
    assert.equal(await blocks.nth(i).locator(".prism-token-string").first().evaluate(node => getComputedStyle(node).color), "rgb(255, 170, 0)");
    await blocks.nth(i).evaluate(pre => {
      document.activeElement.blur();
      const range = document.createRange(); range.selectNodeContents(pre);
      const selection = getSelection(); selection.removeAllRanges(); selection.addRange(range);
    });
    await page.keyboard.press("Control+C");
    assert.equal(await page.evaluate(() => navigator.clipboard.readText()), other);
  }
  assert.equal(await blocks.nth(4).textContent(), cpp);
  assert.equal(await blocks.nth(4).getAttribute("class"), "c-highlight");
  assert.equal(await blocks.nth(4).locator(".c-token-keyword").filter({hasText: /^throw$/}).count(), 1);
  assert.equal(await blocks.nth(4).locator(".c-token-type").filter({hasText: /^Stop$/}).count() > 0, true);
  assert.equal(await blocks.nth(5).textContent(), other);
  assert.equal(await blocks.nth(5).getAttribute("class"), "terminal-source");
  assert.equal(await blocks.nth(5).locator(".line-content").first().evaluate(node => getComputedStyle(node).color), "rgb(80, 255, 102)");
  await blocks.nth(5).evaluate(pre => {
    document.activeElement.blur();
    const range = document.createRange(); range.selectNodeContents(pre);
    const selection = getSelection(); selection.removeAllRanges(); selection.addRange(range);
  });
  await page.keyboard.press("Control+C");
  assert.equal(await page.evaluate(() => navigator.clipboard.readText()), other);
  await blocks.nth(1).evaluate(pre => {
    document.activeElement.blur();
    const range = document.createRange(); range.selectNodeContents(pre);
    const selection = getSelection(); selection.removeAllRanges(); selection.addRange(range);
  });
  await page.keyboard.press("Control+C");
  assert.equal(await page.evaluate(() => navigator.clipboard.readText()), lmx);
  const ignoredSelections = await page.evaluate(() => {
    const results = [];
    const selection = getSelection();
    function probe(range) {
      selection.removeAllRanges(); selection.addRange(range);
      const event = new ClipboardEvent("copy", { bubbles: true, cancelable: true, clipboardData: new DataTransfer() });
      document.body.dispatchEvent(event);
      return event.defaultPrevented;
    }
    document.activeElement.blur();
    let range = document.createRange(); range.selectNodeContents(document.querySelector(".doc-page h1"));
    results.push(probe(range));
    const pre = document.querySelectorAll(".doc-page pre");
    range = document.createRange(); range.setStart(pre[0], 0); range.setEnd(pre[1], pre[1].childNodes.length);
    results.push(probe(range));
    for (const kind of ["textarea", "editable"]) {
      const control = document.createElement(kind === "textarea" ? "textarea" : "div");
      if (kind === "editable") control.contentEditable = "true";
      control.textContent = "native control"; document.body.append(control); control.focus();
      range = document.createRange(); range.selectNodeContents(pre[0]);
      results.push(probe(range)); control.remove();
    }
    selection.removeAllRanges();
    return results;
  });
  assert.deepEqual(ignoredSelections, [false, false, false, false]);
  checks.push("C99, C++, Python and JavaScript share eleven EGA roles; LMX uses nine distinct associated EGA roles");
  checks.push("Prism and green text listings copy exact multiline text with blank and final lines");
  checks.push("LMX source copy stays exact; prose, multiple blocks, textarea and contenteditable retain native copy handling");

  for (const name of ["local.C", "local.H"]) {
    await page.goto(origin + "/LMX/html/read.html?lang=en");
    await page.locator('input[type="file"]').setInputFiles({ name, mimeType: "text/plain", buffer: Buffer.from(source) });
    await page.locator("pre.c-highlight .c-token-number").first().waitFor();
    assert.equal(await page.locator(".navigation-current-link").textContent(), name);
    await exactText(page, source);
  }
  checks.push("Local file picker detects .C/.H and preserves source text");

  if (!paletteOnly) {
    await loaded(page, 'third_party/prism-reader-test/chunks.c', '#line-1001');
    await exactText(page, chunkedSource);
    assert.equal(await page.locator('pre .source-chunk').count(), 2);
    const target = await page.locator('#line-1001').boundingBox();
    assert.ok(target.y >= 0 && target.y < 1080, 'A line after a deferred chunk must be visible');
    await page.evaluate(() => {
      document.activeElement.blur();
      const range = document.createRange();
      range.setStartBefore(document.getElementById('line-1000'));
      range.setEndAfter(document.getElementById('line-1001'));
      const selection = getSelection(); selection.removeAllRanges(); selection.addRange(range);
    });
    await page.keyboard.press('Control+C');
    assert.equal(await page.evaluate(() => navigator.clipboard.readText()), chunkComment + chunkFunction);
    await page.evaluate(() => {
      const range = document.createRange(); range.selectNodeContents(document.querySelector('pre'));
      const selection = getSelection(); selection.removeAllRanges(); selection.addRange(range);
    });
    await page.keyboard.press('Control+C');
    assert.equal(await page.evaluate(() => navigator.clipboard.readText()), chunkedSource);
    await page.locator('[data-find-input]').fill('return 42');
    await page.locator('[data-find-input]').press('Enter');
    await page.waitForFunction(() => getSelection()?.toString() === 'return 42');
    await page.waitForFunction(() => {
      const box = document.getElementById('line-1001').getBoundingClientRect();
      return box.top >= 0 && box.top < innerHeight;
    });
    await page.emulateMedia({media:'print'});
    assert.equal(await page.locator('.source-chunk').first().evaluate(node => getComputedStyle(node).contentVisibility), 'visible');
    await page.emulateMedia({media:'screen'});
    checks.push('Large C chunks retain exact full and cross-chunk copying, search, physical anchors and complete print layout');
  }

  for (const failure of ["load", "tokenize"]) {
    const failed = await browser.newContext();
    await failed.route(/\/c-highlight\.mjs(?:\?.*)?$/, route => failure === "load" ? route.abort() : route.fulfill({
      contentType: "text/javascript", body: 'export function highlightSource() { throw new Error("test tokenizer failure"); }',
    }));
    const fallback = await failed.newPage();
    await loaded(fallback, "third_party/prism-reader-test/palette.C");
    await exactText(fallback, source);
    assert.equal(await fallback.locator(".c-token").count(), 0);
    await failed.close();
  }
  checks.push("A failed lazy module load or tokenizer preserves all visible source text");

  let perf = null;
  if (!paletteOnly) {
    const largePath = "third_party/lmx_c99_compact/vendor/sqlite3/sqlite3.h";
    const large = await readFile(join(project, largePath), "utf8");
    const largePage = await context.newPage();
    await largePage.addInitScript(() => {
      window.readerPerformance = { ticks: 0, longestGapMs: 0, longTasks: [] };
      let previous = performance.now();
      setInterval(() => {
        const now = performance.now();
        readerPerformance.longestGapMs = Math.max(readerPerformance.longestGapMs, now - previous);
        readerPerformance.ticks++; previous = now;
      }, 16);
      if (PerformanceObserver.supportedEntryTypes.includes("longtask")) {
        new PerformanceObserver(list => {
          for (const entry of list.getEntries()) readerPerformance.longTasks.push(entry.duration);
        }).observe({ type: "longtask", buffered: true });
      }
    });
    const started = performance.now();
    await loaded(largePage, largePath);
    const elapsed = performance.now() - started;
    await exactText(largePage, large);
    const measurement = await largePage.evaluate(() => ({ ...readerPerformance,
      lines: document.querySelectorAll("pre .line-row").length,
      tokens: document.querySelectorAll("pre .c-token").length,
      heapUsedBytes: performance.memory?.usedJSHeapSize ?? null,
    }));
    assert.ok(measurement.ticks > 1, "Large-source rendering must yield to the browser");
    assert.ok(measurement.longestGapMs < 5000, "Large-source rendering blocked the browser for five seconds");
    let dom = null;
    if (engine === "chromium") {
      const cdp = await context.newCDPSession(largePage);
      dom = await cdp.send("Memory.getDOMCounters");
      await cdp.detach();
    }
    perf = { path: largePath, bytes: Buffer.byteLength(large), sha256: createHash("sha256").update(large).digest("hex"),
      elapsedMs: Math.round(elapsed), ...measurement, dom };
    await largePage.close();
    checks.push("Actual 695 KB SQLite header: full source retained, responsive batches and measured memory");
  }

  const screenshotSource = paletteOnly ? "third_party/lmx_c99_compact/vendor/flashdb/src/fdb_utils.c"
    : "third_party/lmx_c99_compact/examples/upstream/genann/example1.c";
  await loaded(page, screenshotSource, paletteOnly ? "#line-185" : "");
  await exactText(page, await readFile(join(project, screenshotSource), "utf8"));
  await page.evaluate(paletteOnly => { getSelection().removeAllRanges(); if (!paletteOnly) scrollTo(0, 0); }, paletteOnly);
  const screenshot = output ? join(output, paletteOnly ? "flashdb-v47.png" : "prism-c-reader.png") : null;
  if (screenshot) await page.screenshot({ path: screenshot });
  checks.push(paletteOnly ? "Actual FlashDB source retains text with separated operator and punctuation colours"
    : "Actual upstream Genann C example renders all requested token categories");
  assert.deepEqual(errors, []);
  assert.equal(requests.some(url => !url.startsWith(origin + "/")), false, "Reader must not fetch a CDN");
  const report = { result: "PASS", engine, browser: await browser.version(), checks, palette: colours,
    lmxPalette: lmxColours, paletteOnly, performance: perf, screenshot, screenshotSource,
    lmxScreenshot, lmxScreenshotSource: lmxScreenshot ? "html/prism-test.md (nine-role display fixture)" : null,
    sourceExecution: "NOT_RUN",
    clipboard: { rawDOMExact: true, sourceCopyIncludingCRLFAndFinalNewlineExact: true },
    network: "Local HTTP only; no CDN", pageErrors: errors };
  if (output) await writeFile(join(output, "browser-verification.json"), JSON.stringify(report, null, 2) + "\n");
  console.log(JSON.stringify(report, null, 2));
} finally {
  if (browser) await browser.close();
  await new Promise(resolve => server.close(resolve));
}
