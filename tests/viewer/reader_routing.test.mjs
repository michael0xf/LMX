import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { runInNewContext } from "node:vm";
import * as sourceLinks from "../../html/source-links.mjs";

const reader = readFileSync(new URL("../../html/reader.js", import.meta.url), "utf8");
function between(start, stop) {
  const begin = reader.indexOf(start);
  const end = reader.indexOf(stop, begin + start.length);
  assert.ok(begin >= 0 && end > begin, start);
  return reader.slice(begin, end);
}
function routing(query = "") {
  const htmlDir = new URL("https://example.test/LMX/html/");
  const site = new URL("../", htmlDir);
  const introductionUrl = new URL("introduction.html?lang=ru", htmlDir);
  const api = runInNewContext(
    between("  function legacyCatalogDestination(url)", "\n  function backDestination")
    + between("  function documentUrl(doc)", "\n  function operatorPath")
    + between("  function sourceLanguage(name)", "\n  const searchDescriptions")
    + between("  function linkUrl(href, source)", "\n  let sourceLinks")
    + "\n({documentUrl,sourceLanguage,linkUrl});",
    { URL, htmlDir, site, introductionUrl, address: new URL("read.html" + query, htmlDir), sourceLinks,
      sourceExtensions: new Set(["c", "h", "cpp", "cxx", "cc", "c++", "h++", "lm2"]),
      entries: {}, canonicalSources: {}, lang: "ru",
      patternPath: () => null, operatorPath: () => null, methodHelpPath: () => null });
  return { ...api, htmlDir, site };
}

test("repository search paths use the site root and explicit legacy viewer paths keep working", () => {
  const api = routing();
  for (const path of ["README.md", "tools/example.py", "seed/source.c", "docs/spec/README.md", "third_party/a/header.h"]) {
    assert.equal(api.documentUrl(path).href, new URL(path, api.site).href, path);
  }
  for (const path of ["../docs/spec/README.md", "operators/math-integrate.ru.md", "LMX_grammar.en.md"]) {
    assert.equal(api.documentUrl(path).href, new URL(path, api.htmlDir).href, path);
  }
  const pinned = routing("?ref=" + "a".repeat(40));
  assert.equal(pinned.documentUrl("LMX_grammar.en.md").href, new URL("LMX_grammar.en.md", api.site).href);
});

test("the retired catalog routes to introduction without retaining a separate viewer entry", () => {
  const alias = runInNewContext(between("  const requestedKey =", "  const canonicalSources =")
    + "\n({key,entries});", { page: "reader", requested: "catalog" });
  assert.equal(alias.key, "introduction");
  assert.equal(alias.entries.catalog, undefined);
  assert.equal(alias.entries.introduction[0], "html/introduction.html");
  const api = routing();
  for (const [source, language] of [["catalog.html?lang=en#language", "en"], ["catalog.ru.md#language", "ru"]]) {
    const output = new URL(api.linkUrl(source, api.htmlDir));
    assert.equal(output.pathname, "/LMX/html/introduction.html");
    assert.equal(output.searchParams.get("lang"), language);
    assert.equal(output.hash, "#language");
  }
  const external = "https://outside.test/catalog.html";
  assert.equal(api.linkUrl(external, api.htmlDir), external);
  const pinned = new URL(api.linkUrl("https://github.com/michael0xf/LMX/blob/" + "a".repeat(40)
    + "/html/catalog.en.md#L3", api.htmlDir));
  assert.equal(pinned.searchParams.get("doc"), "html/catalog.en.md");
  assert.equal(pinned.searchParams.get("ref"), "a".repeat(40));
});

test("C/C++ raw extensions and header templates keep their precise language labels", () => {
  const api = routing();
  for (const suffix of ["c", "C", "cpp", "c++", "cxx", "cc", "hpp", "h++", "hxx"]) {
    assert.equal(api.sourceLanguage("/repository/file." + suffix), suffix.toLowerCase());
  }
  assert.equal(api.sourceLanguage("file.h.in"), "h");
  assert.equal(api.sourceLanguage("file.h.generic"), "h");
  assert.equal(api.sourceLanguage("file.in"), "in");
});

test("own GitHub large-source links enter the reader with the exact ref and start line", () => {
  const api = routing();
  const ref = "43981fc237f54a0f3aba678fe2af357a6956b472";
  for (const path of ["third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h", "third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c", "docs/core_catalog/bindings/math.lm2"]) {
    for (const prefix of [`https://github.com/michael0xf/LMX/blob/${ref}/`, `https://raw.githubusercontent.com/michael0xf/LMX/${ref}/`]) {
      const output = new URL(api.linkUrl(prefix + path + "#L80-L92", api.htmlDir));
      assert.equal(output.pathname, "/LMX/html/read.html");
      assert.equal(output.searchParams.get("doc"), path);
      assert.equal(output.searchParams.get("ref"), ref);
      assert.equal(output.searchParams.get("lang"), "ru");
      assert.equal(output.hash, "#line-80");
    }
  }
});

test("relative source links use the reader but HTML navigation and external repositories do not", () => {
  const api = routing();
  const source = new URL("docs/core_catalog/bindings/help/base_stroud_rule.ru.md", api.site);
  const relative = "../../../../third_party/lmx_c99_compact/include/lmx_stroud.h#L54";
  const output = new URL(api.linkUrl(relative, source));
  assert.equal(output.searchParams.get("doc"), "third_party/lmx_c99_compact/include/lmx_stroud.h");
  assert.equal(output.hash, "#line-54");
  assert.equal(output.searchParams.has("ref"), false);
  for (const href of [
    "https://github.com/another/project/blob/main/source.c#L4",
    "https://github.com/michael0xf/LMX/blob/main/image.png",
    "https://example.test/LMX/html/read.html?doc=grammar&lang=ru",
    "https://example.test/LMX/index.html",
  ]) assert.equal(api.linkUrl(href, source), href);
});

test("both Commander editions open the full-size figures at their published URLs", () => {
  const api = routing();
  for (const lang of ["en", "ru"]) {
    const source = new URL("html/commander." + lang + ".md", api.site);
    for (const name of ["lmx-commander.png", "lmx-commander-vertical.png"]) {
      const path = "docs/com.mtk.map/lmx_commander/" + name;
      assert.equal(api.linkUrl("../" + path, source), new URL(path, api.site).href);
    }
  }
});
