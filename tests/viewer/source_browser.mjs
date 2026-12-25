#!/usr/bin/env node
/** Real source-link/navigation checks. Playwright is a test-only dependency. */
import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { execFileSync } from "node:child_process";
import { readFile, mkdir, writeFile } from "node:fs/promises";
import { createServer } from "node:http";
import { createRequire } from "node:module";
import { extname, join, resolve, sep } from "node:path";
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
const option = (name, fallback) => {
  const index = process.argv.indexOf(name);
  return index < 0 ? fallback : process.argv[index + 1];
};
const engine = option("--browser", "chromium");
assert.ok(["chromium", "firefox"].includes(engine), "Supported browsers: chromium, firefox");
const output = resolve(option("--output-dir", join(project, "build2/viewer-fixes-20261208")));
await mkdir(output, { recursive: true });
const reportPath = join(output, `source-browser-${engine}.json`);
const sha256 = value => createHash("sha256").update(value).digest("hex");
const PIN = "43981fc237f54a0f3aba678fe2af357a6956b472";
const HEADER = "third_party/lmx_c99_compact/include/lmx_stroud.h";
const BODY = "third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c";
const CARD = "html/operators/math-integrate.ru.md";
const METHOD = "capi_e69f21b031d76d1d";
const LEGACY_LM1 = "seed/base/src/l1src/own.h.lm1";
const LMX = [
  "docs/spec/patterns/LMX_Fn_Receivers/tests/regex/case_07b.lmx",
  "lmx-dev/redesign/haiku/operators-inventory/probes/24-sys-assert.lm2",
  "tests/doc_examples/src/ARROW_EXAMPLES.b18.lm3",
];
const assetPaths = ["html/read.html", "html/reader.js", "html/navigation.js", "html/viewer.css",
  "html/source-links.mjs", "html/navigation-trail.mjs", "html/navigation-context-codec.mjs", "html/markdown-details.mjs", "html/c-highlight.mjs", "html/code-languages.mjs",
  "html/vendor/prism-1.30.0/prism-languages.mjs", "lmx-dev/js-parser/highlight.mjs", "lmx-dev/js-parser/lexer.mjs",
  "html/source-files.json", CARD];
const inputHashes = Object.fromEntries(await Promise.all(assetPaths.map(async path =>
  [path, sha256(await readFile(join(project, path)))])));
const sourceIndex = JSON.parse(await readFile(join(project, "html/source-files.json"), "utf8"));
assert.equal(sourceIndex.format, "lmx.source-files.v1");
assert.equal(sourceIndex.repository, "michael0xf/LMX");
const head = execFileSync("git", ["rev-parse", "HEAD"], { cwd: project, encoding: "utf8" }).trim();
const immutable = (revision, path) => {
  assert.match(revision, /^[a-f0-9]{40}$/);
  return execFileSync("git", ["show", `${revision}:${path}`], { cwd: project, maxBuffer: 8 * 1024 * 1024 });
};
const rawUrl = (path, revision = sourceIndex.files[path].revision) => `https://raw.githubusercontent.com/michael0xf/LMX/${revision}/${path}`;
const rawFiles = new Map();
const proofs = [];
for (const path of [HEADER, BODY]) {
  const {revision, sha256: digest} = sourceIndex.files[path];
  const bytes = immutable(revision, path);
  assert.equal(sha256(bytes), digest);
  rawFiles.set(rawUrl(path), bytes);
  proofs.push({ path, revision, sha256: digest, bytes: bytes.length, gitBlobVerified: true });
}
const bodyRevision = sourceIndex.files[BODY].revision;
// The LM1 seed is available in the historical revision only.
const legacyBytes = immutable(PIN, LEGACY_LM1);
rawFiles.set(rawUrl(LEGACY_LM1, PIN), legacyBytes);
proofs.push({ path: LEGACY_LM1, revision: PIN, sha256: sha256(legacyBytes),
  bytes: legacyBytes.length, gitBlobVerified: true });
const lmxFiles = new Map();
for (const path of LMX) {
  const entry = sourceIndex.files[path];
  assert.ok(entry, `Published LMX fixture is absent from source-files.json: ${path}`);
  const bytes = immutable(entry.revision, path);
  assert.equal(sha256(bytes), entry.sha256);
  assert.equal(sha256(await readFile(join(project, path))), entry.sha256);
  lmxFiles.set(path, bytes);
  proofs.push({ path, revision: entry.revision, sha256: entry.sha256, bytes: bytes.length, gitBlobVerified: true });
}

const mime = { ".html": "text/html", ".js": "text/javascript", ".mjs": "text/javascript",
  ".css": "text/css", ".json": "application/json", ".svg": "image/svg+xml", ".png": "image/png" };
const server = createServer(async (request, response) => {
  try {
    const pathname = decodeURIComponent(new URL(request.url, "http://localhost").pathname);
    if (!pathname.startsWith("/LMX/")) { response.writeHead(404).end(); return; }
    const path = resolve(project, pathname.slice("/LMX/".length));
    if (!path.startsWith(project.endsWith(sep) ? project : project + sep)) { response.writeHead(403).end(); return; }
    const bytes = await readFile(path);
    response.writeHead(200, { "Content-Type": (mime[extname(path)] || "text/plain") + "; charset=utf-8",
      "Cache-Control": "no-store" });
    response.end(bytes);
  } catch { response.writeHead(404).end(); }
});
await new Promise(resolve => server.listen(0, "127.0.0.1", resolve));
const origin = "http://127.0.0.1:" + server.address().port;
const site = origin + "/LMX/";
const reader = (doc, line = null) => site + "html/read.html?" + new URLSearchParams({ doc, lang: "ru" })
  + (line ? "#line-" + line : "");
const checks = [], rawRequests = [], blockedExternalRequests = [], pageErrors = [];
const report = { result: "RUNNING", engine, base: head, inputHashes, sourceProofs: proofs,
  checks, rawRequests, blockedExternalRequests, pageErrors, sourceExecution: "NOT_RUN" };
let browser, page, forced404 = false, forced404Count = 0, published404Count = 0;
let failure;

async function ready() {
  await page.locator('.doc-page[aria-busy="false"]').waitFor();
  await page.locator(".doc-page pre").first().waitFor();
}

async function sourceContent(path, bytes, line = null) {
  await ready();
  const text = bytes.toString("utf8");
  assert.equal(await page.locator(".doc-page pre").textContent(), text, `Exact source text for ${path}`);
  assert.equal(await page.locator(".doc-page pre script").count(), 0);
  if (line) {
    const physical = text.split(/(?<=\n)/)[line - 1];
    assert.equal(await page.locator(`#line-${line} .line-content`).textContent(), physical);
    await page.waitForFunction(number => {
      const box = document.getElementById("line-" + number)?.getBoundingClientRect();
      const toolbar = document.querySelector(".toolbar-row").getBoundingClientRect();
      return box && box.top >= toolbar.bottom - 2 && box.top < innerHeight;
    }, line);
  }
}

async function gitRows(path, revision, line = null, click = false) {
  if (line) await page.waitForFunction(number => [...document.querySelectorAll(".github-source-link")]
    .every(link => new URL(link.href).hash === "#L" + number), line);
  const rows = await page.locator(".github-source-link").evaluateAll(links => links.map(link => {
    const row = link.closest(".github-source-row"), shared = link.closest(".site-footer-links"), nav = link.closest("nav");
    const version = shared?.querySelector(".viewer-version");
    const documents = shared?.querySelector(".navigation-ancestors"), current = shared?.querySelector(".navigation-current-link");
    const box = link.getBoundingClientRect(), versionBox = version?.getBoundingClientRect();
    const firstBox = shared?.querySelector("a")?.getBoundingClientRect();
    return { text: link.textContent.trim(), href: link.href, hidden: row.hidden,
      displayed: getComputedStyle(row).display !== "none", inline: getComputedStyle(row).display === "inline",
      upper: !!nav?.closest(".toolbar-row"), footerCount: document.querySelectorAll(".site-footer-bottom").length,
      versionText: version?.textContent, versionLast: shared?.lastElementChild === version,
      currentBeforeGit: !!current && documents?.lastElementChild === current && documents.nextElementSibling === row,
      gitBeforeVersion: row.nextElementSibling === version, separatorInside: !!row.querySelector(".separator"),
      sharesWideLine: innerWidth < 900 || (box.top < versionBox.bottom && box.bottom > versionBox.top
        && box.top < firstBox.bottom && box.bottom > firstBox.top && box.right <= versionBox.left),
      horizontalOverflow: document.documentElement.scrollWidth > document.documentElement.clientWidth + 1,
      top: box.top, bottom: box.bottom, versionTop: versionBox.top, versionBottom: versionBox.bottom };
  }));
  assert.equal(rows.length, 1, "The only Git link belongs to the upper navigation panel");
  for (const row of rows) {
    assert.equal(row.text, "Git");
    assert.equal(row.hidden, false);
    assert.equal(row.displayed, true);
    assert.equal(row.inline, true, "Git uses the same inline flow as the other navigation links");
    assert.equal(row.upper, true);
    assert.equal(row.footerCount, 0);
    assert.equal(row.versionText, viewerVersion);
    assert.equal(row.versionLast, true, "Version is last in the common navigation flow");
    assert.equal(row.currentBeforeGit, true, "The current document is the last document entry immediately before Git");
    assert.equal(row.gitBeforeVersion, true);
    assert.equal(row.separatorInside, true, "An unavailable Git link hides its separator with it");
    assert.equal(row.sharesWideLine, true, "Git and the last version stay with the other links when space permits");
    assert.equal(row.horizontalOverflow, false);
    const href = new URL(row.href);
    assert.equal(href.origin, "https://github.com");
    assert.equal(decodeURIComponent(href.pathname), `/michael0xf/LMX/blob/${revision}/${path}`);
    assert.match(href.hash, /^#L[1-9]\d*$/);
    if (line) assert.equal(href.hash, "#L" + line);
  }
  if (click) {
    await page.evaluate(() => {
      window.sourceGitClicks = [];
      document.addEventListener("click", event => {
        const link = event.target.closest(".github-source-link");
        if (!link) return;
        event.preventDefault();
        window.sourceGitClicks.push(link.href);
      });
    });
    const before = page.url();
    await page.locator(".github-source-link").nth(0).click();
    assert.equal(page.url(), before, "Git clicks are prevented by the test; no external navigation occurs");
    const clicked = await page.evaluate(() => window.sourceGitClicks);
    assert.equal(clicked.length, 1);
    if (line) assert.equal(new URL(clicked[0]).hash, "#L" + line);
  }
  return rows;
}

async function currentSourceLine() {
  return page.evaluate(() => {
    const toolbar = document.querySelector(".toolbar-row").getBoundingClientRect();
    const pre = document.querySelector(".doc-page pre").getBoundingClientRect();
    const x = Math.max(10, Math.min(innerWidth - 10, pre.left + 70));
    const row = document.elementFromPoint(x, toolbar.bottom + 10)?.closest(".line-row[data-line]");
    return row ? Number(row.dataset.line) : null;
  });
}

async function cardLink(label) {
  await page.goto(reader(CARD));
  await page.locator('.doc-page[aria-busy="false"]').waitFor();
  const fullHelp = page.locator(`.doc-page a[href*="method-${METHOD}"]`).first();
  const card = fullHelp.locator("xpath=ancestor::li[1]");
  const link = card.getByRole("link", { name: label, exact: true });
  await link.waitFor();
  assert.equal(await link.count(), 1);
  return link;
}

try {
  const launch = engine === "chromium" ? { headless: true, args: ["--no-sandbox"] } : { headless: true };
  const executable = engine === "chromium" ? process.env.CHROMIUM_EXECUTABLE : process.env.FIREFOX_EXECUTABLE;
  if (executable) launch.executablePath = resolve(project, executable);
  browser = await playwright[engine].launch(launch);
  report.browser = await browser.version();
  const context = await browser.newContext({ viewport: { width: 1280, height: 1000 } });
  await context.route("**/*", async route => {
    const url = route.request().url();
    if (rawFiles.has(url)) {
      const bytes = rawFiles.get(url);
      rawRequests.push({ url, sha256: sha256(bytes), bytes: bytes.length });
      await route.fulfill({ status: 200, body: bytes,
        headers: { "Content-Type": "text/plain; charset=utf-8", "Access-Control-Allow-Origin": "*" } });
    } else if (forced404 && url === "https://michael0xf.github.io/LMX/" + BODY) {
      published404Count++;
      await route.fulfill({ status: 404, body: "Missing published copy",
        headers: { "Access-Control-Allow-Origin": "*" } });
    } else if (url.startsWith(origin + "/")) {
      if (forced404 && url === site + BODY) {
        forced404Count++;
        await route.fulfill({ status: 404, body: "Forced missing local implementation", contentType: "text/plain" });
      } else await route.continue();
    } else {
      blockedExternalRequests.push(url);
      await route.abort();
    }
  });
  page = await context.newPage();
  page.setDefaultTimeout(30000);
  page.on("pageerror", error => pageErrors.push(error.message));

  for (const [path, line, label] of [[HEADER, 52, "lmx_stroud.h:52"], [BODY, 3579, "stroud_rule.c:3579"]]) {
    const link = await cardLink(label);
    const href = new URL(await link.getAttribute("href"));
    assert.equal(href.origin, origin);
    assert.equal(href.pathname, "/LMX/html/read.html");
    assert.equal(href.searchParams.get("doc"), path);
    assert.equal(href.searchParams.get("ref"), null);
    assert.equal(href.hash, "#line-" + line);
    const before = rawRequests.length;
    await link.click();
    await sourceContent(path, rawFiles.get(rawUrl(path)), line);
    assert.equal(new URL(page.url()).searchParams.get("ref"), null);
    assert.equal(rawRequests.length, before, "Ordinary source cards prefer the published local copy");
    const {revision} = sourceIndex.files[path];
    const rows = await gitRows(path, revision, line);
    checks.push({ name: "Real Source card opens the published file at its physical line",
      method: METHOD, label, path, revision, line, initialLinkUrl: href.href, loadedUrl: page.url(), gitRows: rows });
  }

  const historical = new URL(reader(LEGACY_LM1, 1));
  historical.searchParams.set("ref", PIN);
  const before = rawRequests.length;
  await page.goto(historical.href);
  await sourceContent(LEGACY_LM1, legacyBytes, 1);
  assert.equal(new URL(page.url()).searchParams.get("ref"), PIN);
  assert.deepEqual(rawRequests.slice(before).map(item => item.url), [rawUrl(LEGACY_LM1, PIN)]);
  checks.push({ name: "An explicit revision opens the historical LM1 seed",
    path: LEGACY_LM1, revision: PIN, gitRows: await gitRows(LEGACY_LM1, PIN, 1) });

  const implementation = await cardLink("stroud_rule.c:3543 (cn_geg_00_1)");
  const implementationUrl = new URL(await implementation.getAttribute("href"));
  assert.equal(implementationUrl.searchParams.get("ref"), null);
  assert.equal(implementationUrl.hash, "#line-3543");
  forced404 = true;
  const beforeFallback = rawRequests.length;
  await implementation.click();
  await sourceContent(BODY, rawFiles.get(rawUrl(BODY)), 3543);
  assert.equal(forced404Count, 1);
  assert.equal(published404Count, 1);
  assert.deepEqual(rawRequests.slice(beforeFallback).map(item => item.url), [rawUrl(BODY)]);
  const fallbackRows = await gitRows(BODY, bodyRevision, 3543, true);
  checks.push({ name: "After local and published 404s the reader retrieves exact Git bytes with CORS",
    method: METHOD, line: 3543, local404: forced404Count, rawUrl: rawUrl(BODY),
    sourceSha256: sha256(rawFiles.get(rawUrl(BODY))), gitRows: fallbackRows });
  forced404 = false;

  await page.evaluate(() => { location.hash = "line-3620"; });
  await sourceContent(BODY, rawFiles.get(rawUrl(BODY)), 3620);
  await gitRows(BODY, bodyRevision, 3620);
  checks.push({ name: "The inline Git link follows a physical line anchor", line: 3620 });

  await page.evaluate(() => {
    const row = document.getElementById("line-4000").getBoundingClientRect();
    const toolbar = document.querySelector(".toolbar-row").getBoundingClientRect();
    scrollTo({ top: scrollY + row.top - Math.ceil(toolbar.height) - 4, behavior: "instant" });
  });
  await gitRows(BODY, bodyRevision, 4000);
  assert.equal(await currentSourceLine(), 4000);
  checks.push({ name: "The inline Git link follows the current physical source position after scrolling", line: 4000 });

  const query = rawFiles.get(rawUrl(BODY)).toString("utf8").split("\n")[3542].trim();
  assert.equal(rawFiles.get(rawUrl(BODY)).toString("utf8").split(query).length - 1, 1);
  await page.locator("[data-find-input]").fill(query);
  await page.locator("[data-find-input]").press("Enter");
  await page.waitForFunction(text => getSelection()?.toString() === text, query);
  const selectedLine = await page.evaluate(() => {
    const node = getSelection().anchorNode;
    return Number((node.nodeType === Node.ELEMENT_NODE ? node : node.parentElement).closest(".line-row").dataset.line);
  });
  assert.equal(selectedLine, 3543);
  await page.waitForFunction(() => {
    const toolbar = document.querySelector(".toolbar-row").getBoundingClientRect();
    const pre = document.querySelector(".doc-page pre").getBoundingClientRect();
    const row = document.elementFromPoint(Math.min(innerWidth - 10, pre.left + 70), toolbar.bottom + 10)?.closest(".line-row[data-line]");
    return row && [...document.querySelectorAll(".github-source-link")].every(link => new URL(link.href).hash === "#L" + row.dataset.line);
  });
  const afterSearch = await currentSourceLine();
  await gitRows(BODY, bodyRevision, afterSearch);
  checks.push({ name: "Search selects the exact function and the inline Git link tracks the resulting source position",
    selectedLine, currentVisibleLine: afterSearch, query });
  const screenshot = join(output, `source-browser-${engine}.png`);
  await page.screenshot({ path: screenshot });
  report.screenshot = screenshot;
  await page.setViewportSize({ width: 375, height: 812 });
  await page.evaluate(() => { location.hash = "line-3620"; });
  await sourceContent(BODY, rawFiles.get(rawUrl(BODY)), 3620);
  const mobileRows = await gitRows(BODY, bodyRevision, 3620);
  const mobileScreenshot = join(output, `source-browser-${engine}-mobile.png`);
  await page.screenshot({ path: mobileScreenshot });
  report.mobileScreenshot = mobileScreenshot;
  checks.push({ name: "Mobile has one upper inline Git link and the final version without a bottom panel or sideways overflow",
    viewport: { width: 375, height: 812 }, line: 3620, gitRows: mobileRows });
  await page.setViewportSize({ width: 1280, height: 1000 });

  for (const path of LMX) {
    await page.goto(reader(path, 1));
    await sourceContent(path, lmxFiles.get(path));
    const entry = sourceIndex.files[path];
    const rows = await gitRows(path, entry.revision, 1);
    checks.push({ name: "Published LMX source exposes only its proven Git revision", path,
      revision: entry.revision, sha256: entry.sha256, gitRows: rows });
  }

  await page.goto(site + "html/read.html?lang=ru");
  const unknown = "root:\n    local :int 17\n";
  await page.locator('input[type="file"]').setInputFiles({ name: "source-browser-unknown.lm2",
    mimeType: "text/plain", buffer: Buffer.from(unknown) });
  await sourceContent("local:source-browser-unknown.lm2", Buffer.from(unknown));
  const unknownRows = await page.locator(".github-source-row").evaluateAll(rows => rows.map(row =>
    ({ hidden: row.hidden, display: getComputedStyle(row).display, href: row.querySelector("a").getAttribute("href") })));
  assert.deepEqual(unknownRows, [{ hidden: true, display: "none", href: null }]);
  assert.equal(await page.locator(".site-footer-bottom").count(), 0);
  assert.equal(await page.locator(".site-footer-links > :last-child").textContent(), viewerVersion);
  assert.equal(await page.locator(".doc-page").getAttribute("data-github-source-url"), null);
  checks.push({ name: "An unknown local file has no invented GitHub link", rows: unknownRows });

  assert.deepEqual(blockedExternalRequests, [], "No GitHub UI navigation or unrecorded external network request");
  assert.deepEqual(pageErrors, []);
  for (const [path, expected] of Object.entries(inputHashes))
    assert.equal(sha256(await readFile(join(project, path))), expected, `Input changed during browser run: ${path}`);
  report.result = "PASS";
  report.network = "Local HTTP and intercepted canonical raw URLs backed by immutable Git blobs; no external traffic";
} catch (error) {
  failure = error;
  report.result = "FAIL";
  report.error = { name: error.name, message: error.message, stack: error.stack, pageUrl: page?.url() };
  if (page) {
    try { await page.screenshot({ path: join(output, `source-browser-${engine}-failure.png`) }); } catch {}
  }
} finally {
  if (browser) await browser.close();
  await new Promise(resolve => server.close(resolve));
  await writeFile(reportPath, JSON.stringify(report, null, 2) + "\n");
}
console.log(JSON.stringify({ result: report.result, engine, checks: checks.length, report: reportPath,
  rawRequests: rawRequests.length, error: report.error?.message }, null, 2));
if (failure) throw failure;
