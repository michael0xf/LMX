#!/usr/bin/env node
/** Real-document layout checks. The displayed C/C++/LMX programs are never executed. */
import assert from "node:assert/strict";
import { readFile, mkdir, writeFile } from "node:fs/promises";
import { createServer } from "node:http";
import { createRequire } from "node:module";
import { createHash } from "node:crypto";
import { resolve, extname, join, sep } from "node:path";
import { fileURLToPath } from "node:url";

const project = fileURLToPath(new URL("../../", import.meta.url));
const readerEntry = await readFile(join(project, "html/read.html"), "utf8");
const [, viewerRevision] = readerEntry.match(/reader\.js\?v=(\d+)/);
const viewerVersion = "v" + viewerRevision;
const require = createRequire(import.meta.url);
let playwright;
try { playwright = require("playwright"); }
catch (error) {
  if (!process.env.CODEX_PRIMARY_RUNTIME_NODE_MODULES) throw error;
  playwright = require(join(process.env.CODEX_PRIMARY_RUNTIME_NODE_MODULES, "playwright"));
}
function option(name, fallback) {
  const index = process.argv.indexOf(name);
  if (index < 0) return fallback;
  assert.ok(process.argv[index + 1] && !process.argv[index + 1].startsWith("--"), name + " needs a value");
  return process.argv[index + 1];
}
const engine = option("--browser", "chromium");
assert.ok(["chromium", "firefox"].includes(engine), "Supported test browsers: chromium, firefox");
const outputValue = option("--output-dir", null);
const output = outputValue && resolve(outputValue);
if (output) await mkdir(output, { recursive: true });
const miniaudioPath = "docs/core_catalog/bindings/help/media_miniaudio.ru.md";
const iteratorPath = "docs/spec/patterns/01_iterator_comparison.en.md";
const inputs = ["html/reader.js", "html/navigation.js", "html/viewer.css", "html/c-highlight.mjs",
  "html/fractal.js", "html/source-links.mjs", "html/navigation-trail.mjs", "html/navigation-context-codec.mjs", "html/markdown-details.mjs", "html/code-languages.mjs",
  "html/vendor/prism-1.30.0/prism-languages.mjs", "lmx-dev/js-parser/highlight.mjs", "lmx-dev/js-parser/lexer.mjs",
  miniaudioPath, iteratorPath];
const sha = bytes => createHash("sha256").update(bytes).digest("hex");
const inputHashes = Object.fromEntries(await Promise.all(inputs.map(async path => [path, sha(await readFile(join(project, path)))])));
const iteratorText = await readFile(join(project, iteratorPath), "utf8");
const cppSource = [...iteratorText.matchAll(/^```cpp\r?\n([\s\S]*?)^```\s*$/gm)]
  .map(match => match[1]).find(text => text.includes("struct Numbers") && text.includes("struct Stop"));
assert.ok(cppSource, "The real iterator document contains the Numbers/Stop C++ comparison");

const mime = { ".html": "text/html", ".js": "text/javascript", ".mjs": "text/javascript", ".css": "text/css",
  ".json": "application/json", ".svg": "image/svg+xml", ".png": "image/png" };
const server = createServer(async (request, response) => {
  try {
    const pathname = decodeURIComponent(new URL(request.url, "http://localhost").pathname);
    if (!pathname.startsWith("/LMX/")) { response.writeHead(404).end(); return; }
    const path = resolve(project, pathname.slice("/LMX/".length));
    if (!path.startsWith(project.endsWith(sep) ? project : project + sep)) { response.writeHead(403).end(); return; }
    const content = await readFile(path);
    response.writeHead(200, { "Content-Type": (mime[extname(path)] || "text/plain") + "; charset=utf-8", "Cache-Control": "no-store" });
    response.end(content);
  } catch { response.writeHead(404).end(); }
});
await new Promise(resolve => server.listen(0, "127.0.0.1", resolve));
const origin = "http://127.0.0.1:" + server.address().port;
const reader = (doc, language, hash = "") => origin + "/LMX/html/read.html?" + new URLSearchParams({ doc, lang: language }) + hash;
const checks = [], measurements = [], screenshots = [], errors = [], requests = [];
let browser, currentPage, browserVersion, failure = null;

async function frames(page, count = 3) {
  await page.evaluate(async count => {
    await document.fonts.ready;
    for (let index = 0; index < count; index++) await new Promise(resolve => requestAnimationFrame(resolve));
  }, count);
}

async function loaded(page, doc, language, hash = "") {
  await page.goto(reader(doc, language, hash), { waitUntil: "domcontentloaded" });
  await page.locator('.doc-page[aria-busy="false"]').waitFor({ timeout: 120000 });
  assert.equal(await page.locator(".file-load").count(), 0, "The real document must load, not the fallback file picker");
  await frames(page);
}

async function geometry(page, target = null) {
  return page.evaluate(selector => {
    const rect = node => {
      if (!node) return null;
      const box = node.getBoundingClientRect();
      return { top: box.top, bottom: box.bottom, left: box.left, right: box.right, width: box.width, height: box.height };
    };
    const input = document.querySelector("[data-find-input]");
    const all = document.querySelector("[data-search-all]");
    const selection = getSelection();
    const current = document.querySelector(".navigation-current-link");
    return {
      viewport: { width: innerWidth, height: innerHeight, clientWidth: document.documentElement.clientWidth },
      scroll: { x: scrollX, y: scrollY, width: document.documentElement.scrollWidth, bodyWidth: document.body.scrollWidth },
      header: rect(document.querySelector(".toolbar-row")),
      upperLinks: rect(document.querySelector(".toolbar-row > .site-footer")),
      footer: rect(document.querySelector(".site-footer-bottom")),
      panels: document.querySelectorAll("nav.site-footer").length,
      baseLinks: [...document.querySelectorAll(".site-footer-links > a")].map(link => ({ text: link.textContent, href: link.href })),
      language: document.documentElement.lang,
      separateCatalogLinks: document.querySelectorAll(".catalog-link").length,
      current: current ? { text: current.textContent, href: current.href,
        ariaCurrent: current.getAttribute("aria-current"),
        lastDocument: document.querySelector(".navigation-ancestors").lastElementChild === current } : null,
      bottomPadding: getComputedStyle(document.querySelector(".page-shell")).paddingBottom,
      footerReservation: getComputedStyle(document.documentElement).getPropertyValue("--reader-footer-height"),
      headerReservation: parseFloat(getComputedStyle(document.documentElement).getPropertyValue("--reader-header-height")),
      version: {
        text: document.querySelector(".viewer-version")?.textContent,
        last: document.querySelector(".site-footer-links")?.lastElementChild === document.querySelector(".viewer-version"),
      },
      previous: rect(document.querySelector("[data-prev-page]")), all: rect(all), input: rect(input),
      allImmediatelyBeforeInput: all.nextElementSibling === input,
      target: selector ? rect(document.querySelector(selector)) : null,
      selection: selection?.rangeCount ? { text: selection.toString(), rect: rect(selection.getRangeAt(0)) } : null,
    };
  }, target);
}

function visiblePanels(state, label) {
  assert.ok(state.header && state.upperLinks, label + ": upper controls and links exist");
  assert.equal(state.footer, null, label + ": there is no bottom panel");
  assert.equal(state.panels, 1, label + ": there is one navigation panel");
  assert.deepEqual(state.baseLinks.map(link => link.text), state.language === "ru"
    ? ["Назад", "Документы проекта LMX"] : ["Back", "Project documents LMX"], label + ": exactly two fixed links remain");
  assert.equal(new URL(state.baseLinks[1].href).pathname, "/LMX/html/index.html");
  assert.equal(state.separateCatalogLinks, 0, label + ": LMX is part of the project-documents link, not a separate catalog link");
  assert.ok(state.current?.text.trim(), label + ": the loaded current document has a titled link");
  assert.equal(state.current.ariaCurrent, "page");
  assert.equal(state.current.lastDocument, true, label + ": current follows every ancestor and precedes Git/version");
  assert.equal(parseFloat(state.bottomPadding), 0, label + ": no bottom-panel padding remains");
  assert.equal(state.footerReservation.trim(), "", label + ": no footer height is reserved");
  assert.equal(state.version.text, viewerVersion);
  assert.equal(state.version.last, true, label + ": the version is last in the shared inline links");
  assert.ok(Math.abs(state.header.top) <= 1, label + ": header stays at viewport top");
  assert.ok(Math.abs(state.headerReservation - state.header.height) <= 1, label + ": measured header height follows the actual layout");
  assert.ok(state.upperLinks.top >= state.header.top - 1 && state.upperLinks.bottom <= state.header.bottom + 1,
    label + ": upper links remain inside the fixed header");
  assert.ok(state.viewport.height - state.header.bottom > 150, label + ": useful document area remains visible");
  for (const [name, box] of Object.entries({ header: state.header, upperLinks: state.upperLinks, all: state.all, input: state.input })) {
    assert.ok(box.left >= -1 && box.right <= state.viewport.clientWidth + 1, label + ": " + name + " stays inside page width");
  }
  assert.ok(state.scroll.width <= state.viewport.clientWidth + 1, label + ": the page has no horizontal overflow");
  assert.ok(state.scroll.bodyWidth <= state.viewport.clientWidth + 1, label + ": body has no horizontal overflow");
  assert.ok(Math.abs(state.scroll.x) <= 1, label + ": the document has not scrolled sideways");
  assert.ok(state.allImmediatelyBeforeInput, label + ": all directly precedes the search input");
  assert.ok(state.all.right <= state.input.left + 1, label + ": all is visually before the search input");
  assert.ok(Math.abs((state.all.top + state.all.bottom) / 2 - (state.input.top + state.input.bottom) / 2) <= 2,
    label + ": all and input share a row");
  if (state.viewport.width <= 520) assert.ok(state.all.top >= state.previous.bottom - 1, label + ": mobile search occupies its own row");
}

function visibleTarget(state, label) {
  assert.ok(state.target, label + ": target exists");
  assert.ok(state.target.top >= state.header.bottom - 1, label + ": anchor is not behind the header");
  assert.ok(state.target.top < state.viewport.height - 8, label + ": anchor begins inside the viewport");
  if (state.target.height < state.viewport.height - state.header.bottom - 8) {
    assert.ok(state.target.bottom <= state.viewport.height + 1, label + ": a short target fits in the useful viewport");
  }
}

async function checkFixedDuringScroll(page, label) {
  const before = await geometry(page);
  await page.evaluate(() => scrollBy({ top: innerHeight * 2, behavior: "auto" }));
  await frames(page);
  const after = await geometry(page);
  assert.ok(after.scroll.y > before.scroll.y + 100, label + ": the document really scrolled");
  visiblePanels(before, label + " before scroll"); visiblePanels(after, label + " after scroll");
  assert.equal(after.current.href, before.current.href, label + ": the current link keeps its arrival position while scrolling");
  for (const name of ["header", "upperLinks"]) {
    assert.ok(Math.abs(after[name].top - before[name].top) <= 1, label + ": " + name + " stays fixed while the document moves");
    assert.ok(Math.abs(after[name].bottom - before[name].bottom) <= 1, label + ": " + name + " height remains stable");
  }
  measurements.push({ label, before, after });
}

async function anchor(page, id) {
  await page.evaluate(id => { location.hash = id; }, "#" + id);
  await page.waitForFunction(id => {
    const target = document.getElementById(id)?.getBoundingClientRect();
    const top = document.querySelector(".toolbar-row").getBoundingClientRect().bottom;
    return target && target.top >= top - 1 && target.top < innerHeight - 8;
  }, id, { timeout: 15000 });
  await frames(page);
}

try {
  const launch = engine === "chromium" ? { headless: true, args: ["--no-sandbox"] } : { headless: true };
  const executable = engine === "chromium" ? process.env.CHROMIUM_EXECUTABLE : process.env.FIREFOX_EXECUTABLE;
  if (executable) launch.executablePath = executable;
  browser = await playwright[engine].launch(launch);
  browserVersion = await browser.version();
  for (const viewport of [{ width: 1280, height: 900 }, { width: 375, height: 812 }]) {
    const label = viewport.width > 520 ? "desktop" : "mobile";
    const context = await browser.newContext({ viewport, deviceScaleFactor: 1 });
    const page = currentPage = await context.newPage();
    page.on("pageerror", error => errors.push({ viewport: label, message: error.message }));
    page.on("request", request => requests.push(request.url()));

    await loaded(page, miniaudioPath, "ru", "#page-119-line-1686");
    const tableState = await page.evaluate(() => ({
      tables: document.querySelectorAll(".doc-page table").length,
      stray: [...document.querySelectorAll(".doc-page p,.doc-page td")]
        .map(node => node.textContent.trim()).filter(text => /^\|[-|:\s]+\|$/.test(text) || /^:?-{3,}:?$/.test(text)),
      targetText: document.getElementById("line-1686")?.textContent,
    }));
    assert.ok(tableState.tables >= 900, "The complete real miniaudio reference contains its native tables");
    assert.deepEqual(tableState.stray, [], "ASCII borders must not appear as standalone paragraphs or data cells");
    const backendTable = page.locator(".doc-page table").filter({ hasText: "ma_backend_wasapi" }).first();
    assert.ok(await backendTable.count());
    assert.ok((await backendTable.textContent()).includes("ma_backend_alsa"), "Backend names share the actual table");
    const miniaudioAnchor = await geometry(page, "#line-1686");
    visiblePanels(miniaudioAnchor, label + " miniaudio"); visibleTarget(miniaudioAnchor, label + " user line anchor");
    measurements.push({ label: label + " miniaudio user anchor", ...tableState, geometry: miniaudioAnchor });
    checks.push(label + ": real miniaudio RU user anchor and tables; no printed ASCII borders");
    await checkFixedDuringScroll(page, label + " miniaudio panels");
    checks.push(label + ": one upper panel stays fixed without footer reservation; page width and mobile search row fit");

    await loaded(page, iteratorPath, "en");
    const cpp = page.locator("pre.c-highlight").filter({ hasText: "struct Numbers" }).filter({ hasText: "struct Stop" });
    assert.equal(await cpp.count(), 1, "The real C++ comparison uses the shared C-family renderer");
    assert.equal(await cpp.textContent(), cppSource, "Displayed C++ retains the entire exact comparison listing");
    assert.equal(await cpp.getAttribute("data-language"), "cpp");
    for (const name of ["Stop", "Numbers", "function"]) {
      assert.ok(await cpp.locator(".c-token-type").filter({ hasText: new RegExp("^" + name + "$") }).count(), name + " is visually a type");
    }
    const firstLine = await cpp.locator(".line-row").first().getAttribute("id");
    await anchor(page, firstLine);
    const codeAnchor = await geometry(page, "#" + firstLine);
    visiblePanels(codeAnchor, label + " C++"); visibleTarget(codeAnchor, label + " C++ line anchor");
    measurements.push({ label: label + " real C++", firstLine, geometry: codeAnchor });
    if (output) {
      const screenshot = join(output, "iterator-cpp-" + label + ".png");
      await page.screenshot({ path: screenshot }); screenshots.push(screenshot);
    }
    checks.push(label + ": actual Numbers/Stop/std::function C++ comparison retains its text, type spans and unobscured anchor");

    // The short match begins a wrapped declaration. Centering the whole row instead
    // of the selected Range would put it above the usable mobile viewport's center.
    for (const query of ["std::function<int()> iteration", "void iterate(std::function"]) {
      await page.locator("[data-find-input]").fill(query);
      await page.locator("[data-find-input]").press("Enter");
      await page.waitForFunction(query => getSelection()?.toString() === query, query);
      await frames(page);
      const selected = await geometry(page);
      visiblePanels(selected, label + " search");
      assert.equal(selected.selection?.text, query);
      assert.ok(selected.selection.rect.top >= selected.header.bottom, label + ": search selection is below the header");
      assert.ok(selected.selection.rect.bottom <= selected.viewport.height, label + ": search selection fits below the header");
      const availableCenter = (selected.header.bottom + selected.viewport.height) / 2;
      const selectedCenter = (selected.selection.rect.top + selected.selection.rect.bottom) / 2;
      assert.ok(Math.abs(selectedCenter - availableCenter) <= 10, label + ": search centers the selection in the useful viewport");
      measurements.push({ label: label + " centered search", query, geometry: selected, centerError: selectedCenter - availableCenter });
    }
    checks.push(label + ": cross-token C++ search selection is centered below the fixed header");
    const lastLine = await page.locator(".doc-page .line-row").last().getAttribute("id");
    await anchor(page, lastLine);
    const finalAnchor = await geometry(page, "#" + lastLine);
    visiblePanels(finalAnchor, label + " final row"); visibleTarget(finalAnchor, label + " final row");
    assert.ok(Math.abs(finalAnchor.target.top - finalAnchor.header.bottom - 4) <= 2,
      label + ": the existing end spacer still lets the last row align below the header");
    measurements.push({ label: label + " final row anchor", lastLine, geometry: finalAnchor });
    checks.push(label + ": the final row remains visible and can align below the header");
    await context.close(); currentPage = null;
  }
  assert.deepEqual(errors, [], "No browser runtime errors");
  assert.ok(requests.every(url => url.startsWith(origin + "/")), "These Markdown cases need no external network or source maps");
  for (const [path, expected] of Object.entries(inputHashes)) {
    assert.equal(sha(await readFile(join(project, path))), expected, "Test input changed during the browser run: " + path);
  }
} catch (error) {
  failure = { message: error.message, stack: error.stack };
  if (output && currentPage && !currentPage.isClosed()) {
    const screenshot = join(output, "layout-failure.png");
    try { await currentPage.screenshot({ path: screenshot, timeout: 15000 }); screenshots.push(screenshot); } catch {}
    try { measurements.push({ label: "failure geometry", geometry: await geometry(currentPage) }); } catch {}
  }
  process.exitCode = 1;
} finally {
  const report = { result: failure ? "FAIL" : "PASS", engine, browser: browserVersion, inputs: inputHashes,
    checks, measurements, screenshots, pageErrors: errors, failure, sourceExecution: "NOT_RUN", network: "Local HTTP only" };
  if (output) await writeFile(join(output, "layout-verification.json"), JSON.stringify(report, null, 2) + "\n");
  console.log(JSON.stringify({ result: report.result, engine, browser: browserVersion, checks, screenshots, failure }, null, 2));
  if (browser) await browser.close();
  await new Promise(resolve => server.close(resolve));
}
