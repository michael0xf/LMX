import test from "node:test";
import assert from "node:assert/strict";
import {createHash, webcrypto} from "node:crypto";
import {
  isRepositoryTextPath, parseRepositorySource, sourceReaderUrl, sourceGitHubUrl,
  loadSourceIndex, loadRepositorySource, SourceLoadError,
} from "../../html/source-links.mjs";

if (!globalThis.crypto) globalThis.crypto = webcrypto;
const SITE = "https://example.test/LMX/";
const HTML = SITE + "html/";
const REV = "43981fc237f54a0f3aba678fe2af357a6956b472";
const OTHER_REV = "283ec299b18a1d9bdbca93c6312b71721a8c80a3";
const HEADER = "third_party/lmx_c99_compact/include/lmx_stroud.h";
const BODY = "third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c";
const TEXT = "/* сохранённый исходник */\r\nint sample(void) { return 7; }\r\n";
const SHA = createHash("sha256").update(TEXT).digest("hex");
const local = path => SITE + path;
const raw = (path, revision = REV) => "https://raw.githubusercontent.com/michael0xf/LMX/" + revision + "/" + path;
const indexUrl = SITE + "html/source-files.json";
const index = (path = BODY, revision = REV) => ({format: "lmx.source-files.v1", repository: "michael0xf/LMX",
  files: {[path]: {sha256: SHA, revision}}});
const ref = (path = BODY, revision = null) => ({path, revision, hash: "#line-3579"});

function fakeFetch(routes) {
  const calls = [];
  const fetcher = async (value, options) => {
    const url = String(value);
    calls.push({url, options});
    const route = routes[url];
    assert.ok(route !== undefined, "Unexpected fetch: " + url);
    if (route instanceof Error) throw route;
    if (typeof route === "function") return route(url, options);
    const response = new Response(route.body ?? TEXT, {status: route.status ?? 200,
      headers: {"content-type": route.type ?? "text/plain", ...route.headers}});
    Object.defineProperty(response, "url", {value: route.url ?? url});
    return response;
  };
  fetcher.calls = calls;
  return fetcher;
}

test("GitHub header and large C-body links open the reader with the exact revision and line", () => {
  for (const [path, line] of [[HEADER, 52], [BODY, 3579]]) {
    const source = parseRepositorySource(`https://github.com/michael0xf/LMX/blob/${REV}/${path}#L${line}`);
    assert.equal(source.path, path);
    assert.equal(source.revision, REV);
    const url = sourceReaderUrl(source, {htmlUrl: HTML, language: "ru"});
    assert.equal(url.pathname, "/LMX/html/read.html");
    assert.equal(url.searchParams.get("doc"), path);
    assert.equal(url.searchParams.get("ref"), REV);
    assert.equal(url.searchParams.get("lang"), "ru");
    assert.equal(url.hash, "#line-" + line);
  }
});

test("own raw URLs preserve refs and GitHub line ranges start at the same physical line", () => {
  const source = parseRepositorySource(raw(HEADER) + "#L52-L60");
  assert.equal(source.hash, "#line-52");
  assert.equal(source.lineEnd, 60);
  assert.equal(source.revision, REV);
  const branch = parseRepositorySource("https://github.com/michael0xf/LMX/blob/main/README.md");
  assert.equal(branch.revision, "main");
  assert.equal(branch.path, "README.md");
});

test("local source references remain portable between project prefixes", () => {
  const source = parseRepositorySource("../third_party/sample.c#L9", {
    siteUrl: SITE, baseUrl: SITE + "docs/page.md", revision: REV,
  });
  assert.equal(source.path, "third_party/sample.c");
  const url = sourceReaderUrl(source, {htmlUrl: "https://mirror.test/project/html/"});
  assert.equal(url.pathname, "/project/html/read.html");
  assert.equal(url.searchParams.get("doc"), "third_party/sample.c");
  assert.equal(url.searchParams.get("ref"), REV);
  assert.equal(url.hash, "#line-9");
});

test("GitHub back-links round-trip the exact path, revision and current physical line", () => {
  for (const path of [HEADER, BODY, "examples/пример с пробелом.lm2", "src/example.c++"]) {
    const source = parseRepositorySource(raw(path.split("/").map(encodeURIComponent).join("/")) + "#L52-L60");
    const reader = sourceReaderUrl(source, {htmlUrl: HTML});
    const loaded = parseRepositorySource(local(reader.searchParams.get("doc")) + reader.hash,
      {siteUrl: SITE, revision: reader.searchParams.get("ref")});
    const back = sourceGitHubUrl(loaded);
    assert.equal(back.hostname, "github.com");
    assert.equal(back.hash, "#L52");
    assert.equal(parseRepositorySource(back).path, path);
    assert.equal(parseRepositorySource(back).revision, REV);
    assert.equal(sourceGitHubUrl(loaded, {line: 3579}).hash, "#L3579");
  }
});

test("GitHub back-links never invent a ref for local files and reject invalid lines", () => {
  for (const path of [BODY, "examples/sample.lmx", "examples/sample.lm1", "examples/sample.lm2", "examples/sample.lm3"])
    assert.equal(sourceGitHubUrl(ref(path)), null);
  const pinned = {...ref(BODY, REV), hash: ""};
  assert.equal(sourceGitHubUrl(pinned).hash, "");
  for (const line of [0, -1, 1.5, Number.MAX_SAFE_INTEGER + 1, "1#L2", "NaN", true])
    assert.throws(() => sourceGitHubUrl(pinned, {line}), /Invalid source line number/);
  assert.throws(() => sourceGitHubUrl({...pinned, path: "../secret.c"}), /Invalid repository source path/);
  assert.throws(() => sourceGitHubUrl({...pinned, revision: "main/other"}), /Invalid repository revision/);
});

test("foreign repositories, credentials, binary files and escaped path boundaries are not source routes", () => {
  const urls = [
    `https://github.com/other/LMX/blob/${REV}/${HEADER}`,
    `https://github.com/michael0xf/other/blob/${REV}/${HEADER}`,
    `https://github.com.evil.test/michael0xf/LMX/blob/${REV}/${HEADER}`,
    `https://user:password@github.com/michael0xf/LMX/blob/${REV}/${HEADER}`,
    `http://github.com/michael0xf/LMX/blob/${REV}/${HEADER}`,
    `https://github.com/michael0xf/LMX/tree/${REV}/third_party`,
    `https://github.com/michael0xf/LMX/blob/${REV}/image.png`,
    `https://github.com/michael0xf/LMX/blob/${REV}/third_party%2Fsample.c`,
    `https://github.com/michael0xf/LMX/blob/${REV}/third_party/%252e%252e/sample.c`,
    "https://example.test/LMX-other/source.c",
    "https://example.test/outside.c",
    "javascript:alert(1)",
  ];
  for (const url of urls) assert.equal(parseRepositorySource(url, {siteUrl: SITE}), null, url);
});

test("C header templates, C++ filename aliases and ordinary LMX files are supported", () => {
  for (const name of ["api.h.in", "api.h.generic", "driver.lm2.in", "body.C", "body.c++", "body.h++", "graph.lm2", "README.md", "LICENSE"])
    assert.equal(isRepositoryTextPath("src/" + name), true, name);
  for (const name of ["../secret.c", "/outside.c", "src//file.c", "src/../file.c", "src/file.exe"])
    assert.equal(isRepositoryTextPath(name), false, name);
});

test("indexed text tables, receipts, build helpers and vendor notices keep the common source route", () => {
  const names = ["index.tsv", "run-default.log", "FILES.sha256", "sources.list", "revision.patch",
    "cabal.project", "lmx-examples.cabal", "READ.ME", "config.guess", "config.sub", "configure", "compile", "missing", "DISCLAIMER", "WARNING",
    "LICENCE", "PATENTS", "Copyright", "COPYRIGHT", "NOTICES", "LICENSE-APACHE-2.0",
    "LIBHYDROGEN_LICENSE", "STROBE_LICENSE", "TCL_LICENSE_TERMS", "BSD-3-Clause", "BSD-LICENSE",
    "THIRD_PARTY_NOTICES", "BZIP2_LICENSE", "stb_image_resize_LICENSE", "stb_sprintf_LICENSE"];
  for (const name of names) {
    const path = "published/" + name;
    assert.equal(isRepositoryTextPath(path), true, path);
    const parsed = parseRepositorySource(raw(path) + "#L3");
    assert.equal(parsed.path, path);
    assert.equal(parsed.revision, REV);
    assert.equal(sourceGitHubUrl(parsed).hash, "#L3");
  }
});

test("extra text names do not admit arbitrary binaries or unsafe paths", () => {
  for (const path of ["image.png", "archive.zip", "library.so", "program.exe", "unknown-binary", "unrelated.project", "unrelated.me",
    "../config.guess", "published/../configure", "published/%2e%2e/index.tsv", "published\\COPYRIGHT"])
    assert.equal(isRepositoryTextPath(path), false, path);
});

test("an explicit ref fetches raw exact-ref text before considering current Pages bytes", async () => {
  const fetcher = fakeFetch({[raw(BODY)]: {body: TEXT}});
  const value = await loadRepositorySource(ref(BODY, REV), {siteUrl: SITE, fetch: fetcher});
  assert.equal(value.text, TEXT);
  assert.equal(value.origin, "github-raw");
  assert.equal(value.reference.revision, REV);
  assert.equal(sourceGitHubUrl(value.reference).pathname, `/michael0xf/LMX/blob/${REV}/${BODY}`);
  assert.equal(value.verified, false);
  assert.equal(value.verification, "requested-ref-url");
  assert.deepEqual(fetcher.calls.map(x => x.url), [raw(BODY)]);
  assert.equal(fetcher.calls[0].options.credentials, "omit");
  assert.equal(fetcher.calls[0].options.redirect, "error");
});

test("paired C99 and LMX examples explicitly select main and retain a Git button without an invented commit", async () => {
  for (const extension of ["c", "lm2"]) {
    const path = "docs/core_catalog/examples/sample." + extension;
    const reader = sourceReaderUrl({path, revision: "main", hash: "#line-1"}, {htmlUrl: HTML, language: "ru"});
    const source = parseRepositorySource(local(reader.searchParams.get("doc")) + reader.hash,
      {siteUrl: SITE, revision: reader.searchParams.get("ref")});
    const fetcher = fakeFetch({[raw(path, "main")]: {body: TEXT}});
    const loaded = await loadRepositorySource(source, {siteUrl: SITE, fetch: fetcher, sourceIndex: null});
    assert.equal(loaded.reference.revision, "main");
    assert.equal(loaded.verification, "requested-ref-url");
    assert.equal(sourceGitHubUrl(loaded.reference, {line: 3}).href,
      "https://github.com/michael0xf/LMX/blob/main/" + path + "#L3");
    assert.deepEqual(fetcher.calls.map(item => item.url), [raw(path, "main")]);
  }
});

test("a generated local link uses verified local bytes without an unnecessary raw request", async () => {
  const fetcher = fakeFetch({[local(BODY)]: {body: TEXT}});
  const value = await loadRepositorySource(ref(), {siteUrl: SITE, fetch: fetcher, sourceIndex: index()});
  assert.equal(value.text, TEXT);
  assert.equal(value.origin, "site");
  assert.equal(value.verified, true);
  assert.equal(value.reference.revision, REV);
  assert.equal(sourceGitHubUrl(value.reference).pathname, `/michael0xf/LMX/blob/${REV}/${BODY}`);
  assert.deepEqual(fetcher.calls.map(x => x.url), [local(BODY)]);
});

test("a real local 404 falls back to the manifest's immutable raw revision and verifies its hash", async () => {
  const fetcher = fakeFetch({[local(BODY)]: {status: 404}, [raw(BODY)]: {body: TEXT}});
  const value = await loadRepositorySource(ref(), {siteUrl: SITE, fetch: fetcher, sourceIndex: index()});
  assert.equal(value.origin, "github-raw");
  assert.equal(value.verified, true);
  assert.equal(value.text, TEXT);
  assert.equal(sourceGitHubUrl(value.reference).pathname, `/michael0xf/LMX/blob/${REV}/${BODY}`);
  assert.deepEqual(fetcher.calls.map(x => x.url), [local(BODY), raw(BODY)]);
});

test("HTTP200 stale source or an HTML error page is not accepted as the recorded C source", async () => {
  for (const bad of [{body: "newer incompatible source"}, {body: "<!doctype html><title>404</title>", type: "text/html"}]) {
    const fetcher = fakeFetch({[local(BODY)]: bad, [raw(BODY)]: {body: TEXT}});
    const value = await loadRepositorySource(ref(), {siteUrl: SITE, fetch: fetcher, sourceIndex: index()});
    assert.equal(value.origin, "github-raw");
    assert.equal(value.text, TEXT);
    assert.equal(value.verified, true);
  }
});

test("a failed pinned raw fetch can use Pages only when that same revision and SHA are proven", async () => {
  const record = index(BODY, OTHER_REV);
  record.files[BODY].revisions = [REV];
  const fetcher = fakeFetch({[raw(BODY)]: {status: 404}, [local(BODY)]: {body: TEXT}});
  const value = await loadRepositorySource(ref(BODY, REV), {siteUrl: SITE, fetch: fetcher, sourceIndex: record});
  assert.equal(value.origin, "site");
  assert.equal(value.reference.revision, REV);
  assert.equal(value.verified, true);
  assert.equal(sourceGitHubUrl(value.reference).pathname, `/michael0xf/LMX/blob/${REV}/${BODY}`);
});

test("published LMX files use their verified current Git revision for a GitHub back-link", async () => {
  const path = "docs/examples/source.lm2";
  const data = index(path, OTHER_REV);
  const fetcher = fakeFetch({[local(path)]: {body: TEXT}});
  const value = await loadRepositorySource(ref(path), {siteUrl: SITE, fetch: fetcher, sourceIndex: data});
  assert.equal(value.verified, true);
  assert.equal(sourceGitHubUrl(value.reference, {line: 7}).href,
    `https://github.com/michael0xf/LMX/blob/${OTHER_REV}/${path}#L7`);
});

test("Pages content from another revision cannot rescue a missing pinned source", async () => {
  const fetcher = fakeFetch({[raw(BODY)]: {status: 404}});
  await assert.rejects(loadRepositorySource(ref(BODY, REV), {siteUrl: SITE, fetch: fetcher, sourceIndex: index(BODY, OTHER_REV)}), error => {
    assert.ok(error instanceof SourceLoadError);
    assert.match(error.message, /HTTP 404/);
    assert.match(error.message, /requested revision/);
    return true;
  });
  assert.deepEqual(fetcher.calls.map(x => x.url), [raw(BODY)]);
});

test("a missing local file without a verified revision never guesses raw main", async () => {
  const fetcher = fakeFetch({[local(BODY)]: {status: 404}});
  await assert.rejects(loadRepositorySource(ref(), {siteUrl: SITE, fetch: fetcher, sourceIndex: null}), /No verified repository revision/);
  assert.deepEqual(fetcher.calls.map(x => x.url), [local(BODY)]);
});

test("raw hash mismatch and unexpected redirects produce a clear failure", async () => {
  for (const remote of [{body: "wrong source"}, {body: TEXT, url: "https://evil.test/source.c"}]) {
    const fetcher = fakeFetch({[local(BODY)]: {status: 404}, [raw(BODY)]: remote});
    await assert.rejects(loadRepositorySource(ref(), {siteUrl: SITE, fetch: fetcher, sourceIndex: index()}), error => {
      assert.ok(error instanceof SourceLoadError);
      assert.ok(error.message.includes(BODY));
      assert.equal(error.attempts.length, 2);
      return true;
    });
  }
});

test("the public source map is loaded lazily and cached per site and fetch implementation", async () => {
  const data = index();
  const fetcher = fakeFetch({[indexUrl]: {body: JSON.stringify(data), type: "application/json"}, [local(BODY)]: {body: TEXT}});
  const value = await loadRepositorySource(ref(), {siteUrl: SITE, fetch: fetcher});
  assert.equal(value.verified, true);
  assert.deepEqual(await loadSourceIndex({siteUrl: SITE, fetch: fetcher}), data);
  assert.equal(fetcher.calls.filter(x => x.url === indexUrl).length, 1);
});

test("a temporary source-index 404 is retried by the next request", async () => {
  let count = 0;
  const fetcher = fakeFetch({[indexUrl]: () => ++count === 1
    ? new Response("Not deployed yet", {status: 404})
    : new Response(JSON.stringify(index()), {headers: {"content-type": "application/json"}})});
  await assert.rejects(loadSourceIndex({siteUrl: SITE, fetch: fetcher}), /HTTP 404/);
  assert.deepEqual(await loadSourceIndex({siteUrl: SITE, fetch: fetcher}), index());
  assert.equal(count, 2);
});

test("an explicitly requested HTML source is returned as literal text data", async () => {
  const path = "html/example.html";
  const text = "<!doctype html><script>window.untrustedCode = true;</script>\n";
  const fetcher = fakeFetch({[raw(path)]: {body: text, type: "text/html"}});
  const value = await loadRepositorySource(ref(path, REV), {siteUrl: SITE, fetch: fetcher});
  assert.equal(value.text, text);
  assert.equal(value.reference.path, path);
  assert.equal(globalThis.untrustedCode, undefined);
});

test("foreign or branch-only source-map records cannot authorize a raw fallback", async () => {
  for (const data of [{...index(), repository: "other/project"}, index(BODY, "main")]) {
    const fetcher = fakeFetch({[local(BODY)]: {status: 404}});
    await assert.rejects(loadRepositorySource(ref(), {siteUrl: SITE, fetch: fetcher, sourceIndex: data}), /No verified repository revision/);
    assert.deepEqual(fetcher.calls.map(x => x.url), [local(BODY)]);
  }
});

test("aborted retrieval does not start a fallback request", async () => {
  const controller = new AbortController();
  const failure = new DOMException("Stopped", "AbortError");
  const fetcher = fakeFetch({[raw(BODY)]: () => {controller.abort(); throw failure;}});
  await assert.rejects(loadRepositorySource(ref(BODY, REV), {siteUrl: SITE, fetch: fetcher, sourceIndex: index(), signal: controller.signal}), {name: "AbortError"});
  assert.deepEqual(fetcher.calls.map(x => x.url), [raw(BODY)]);
});
