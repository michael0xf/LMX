import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { createRequire } from "node:module";
import { runInNewContext } from "node:vm";
import * as sourceLinks from "../../html/source-links.mjs";
import { canonicalViewerReference } from "../../html/navigation-trail.mjs";
import { encodeTrailTuples, decodeTrailTuples } from "../../html/navigation-context-codec.mjs";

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
  const indexUrl = new URL("index.html?lang=ru", htmlDir);
  const api = runInNewContext(
    between("  function legacyCatalogDestination(url)", "\n  function backDestination")
    + between("  function documentUrl(doc)", "\n  function operatorPath")
    + between("  function sourceLanguage(name)", "\n  const searchDescriptions")
    + between("  function linkUrl(href, source)", "\n  let sourceLinks")
    + "\n({documentUrl,sourceLanguage,linkUrl});",
    { URL, htmlDir, site, indexUrl, address: new URL("read.html" + query, htmlDir), sourceLinks,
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

test("the retired introduction and catalog routes share the project index", () => {
  for (const requested of ["index", "catalog", "introduction", "intro"]) {
    const alias = runInNewContext(between("  const requestedKey =", "  const canonicalSources =")
      + "\n({key,entries});", { page: "reader", requested });
    assert.equal(alias.key, "index");
    assert.equal(alias.entries.catalog, undefined);
    assert.equal(alias.entries.introduction, undefined);
    assert.equal(alias.entries.index[0], "html/index.html");
  }
  const api = routing();
  for (const [source, language] of [["catalog.html?lang=en#language", "en"], ["catalog.ru.md#language", "ru"],
    ["introduction.html?lang=en#language", "en"], ["introduction.ru.md#language", "ru"]]) {
    const output = new URL(api.linkUrl(source, api.htmlDir));
    assert.equal(output.pathname, "/LMX/html/index.html");
    assert.equal(output.searchParams.get("lang"), language);
    assert.equal(output.hash, "#language");
  }
  for (const old of ["introduction.ru.md", "html/introduction.ru.md", "catalog.ru.md"]) {
    assert.equal(api.documentUrl(old).href, new URL("index.ru.md", api.htmlDir).href);
    const pinned = routing("?ref=abc123");
    assert.equal(pinned.documentUrl(old).href, new URL(old, api.site).href);
  }
  assert.equal(api.documentUrl("./introduction.ru.md#project-documents").href,
    new URL("index.ru.md#project-documents", api.htmlDir).href);
  const external = "https://outside.test/catalog.html";
  assert.equal(api.linkUrl(external, api.htmlDir), external);
  const pinned = new URL(api.linkUrl("https://github.com/michael0xf/LMX/blob/" + "a".repeat(40)
    + "/html/catalog.en.md#L3", api.htmlDir));
  assert.equal(pinned.searchParams.get("doc"), "html/catalog.en.md");
  assert.equal(pinned.searchParams.get("ref"), "a".repeat(40));
});

function documentRenderer() {
  const markdownit = createRequire(import.meta.url)("../../html/vendor/markdown-it.min.js");
  const md = runInNewContext(between("  function installBorderedTables(", "\n  function patternPath(") + "\nmd",
    { window: { markdownit } });
  return (name, lang) => md.render(readFileSync(
    new URL(`../../html/${name}.${lang}.md`, import.meta.url), "utf8"));
}

const toolPages = ["calculator", "player", "keyboard", "notes", "archives", "processes"];

test("old LMX Tools bookmarks open the corresponding guide and keep their trail", () => {
  const migrate = runInNewContext(between("  function migrateToolLink(", '  if (page === "reader" && migrateToolLink')
    + "\nmigrateToolLink");
  const { htmlDir } = routing();
  for (const key of toolPages) {
    for (const suffix of ["#" + key, "#md-" + key, "&arrival=v2:tools.ru;=" + key + "#page-1-line-51"]) {
      const url = new URL("read.html?doc=tools&lang=ru&trail=v2:intro.ru;p1l1" + suffix, htmlDir);
      assert.ok(migrate(url));
      assert.equal(url.searchParams.get("doc"), key);
      assert.equal(url.searchParams.get("lang"), "ru");
      assert.equal(url.searchParams.get("trail"), "v2:intro.ru;p1l1");
      assert.equal(url.hash, "");
      assert.ok(!url.searchParams.has("arrival"));
    }
  }
  for (const link of ["tools#applications", "tools&ref=abc#keyboard", "commander#keyboard"]) {
    assert.equal(migrate(new URL("read.html?doc=" + link, htmlDir)), false);
  }
});

test("both editions render a stable project list and the language page links back to its anchor", () => {
  const { htmlDir } = routing();
  const render = documentRenderer();
  const links = list => Array.from(list.matchAll(/<li><a href="([^"]+)"/g),
    ([, href]) => new URL(href.replaceAll("&amp;", "&"), htmlDir));
  const route = link => link.searchParams.get("doc") || link.pathname.split("/").pop();
  for (const lang of ["ru", "en"]) {
    const index = render("index", lang);
    assert.match(index, /<p><span id="md-project-documents"><\/span><strong>[^<]+<\/strong><\/p>\s*<ol>/);
    // Discard nested lists from the inside out. The download modes now
    // contain separate lists of graphical builds and terminal builds.
    let sections = index.split('id="md-project-documents"')[1].split("</ol>")[0];
    const innerList = /<ul>(?:(?!<\/?ul>)[\s\S])*<\/ul>/g;
    while (sections.match(innerList)) sections = sections.replace(innerList, "");
    const items = sections.match(/<li>[\s\S]*?<\/li>/g);
    assert.equal(items.length, 16);
    assert.deepEqual(links(items.slice(-3).join("")).map(route), [
      `html/reading/index.${lang}.md`, "html/textbook/textbook.ru.md", "michael0xf.html"
    ]);
    assert.ok(sections.includes('<li><span id="md-downloads">'));
    const compactLink = `<span id="md-compact"></span><a href="read.html?doc=language&amp;lang=${lang}#compact">`;
    assert.ok(sections.includes(compactLink));
    assert.doesNotMatch(index, /lmx-downloads\/LMX-(?:Compact|Embedded)-/);
    const builds = index.split('id="md-downloads"')[1].split(compactLink)[0];
    assert.doesNotMatch(builds, /\/actions\/workflows\//);
    // Each mode links directly to a release. Both WASI modes ship in one ZIP.
    const previews = Array.from(builds.matchAll(
      /href="https:\/\/github\.com\/michael0xf\/LMX\/releases\/download\/lmx-downloads\/LMX-Preview-\d+-r\d+-([a-z0-9_-]+)\.zip">([^<]+)<\/a>/g
    ), ([, file, label]) => [file, label.split(" · ").at(-1)]);
    const gui = lang === "ru" ? "графика" : "graphics";
    const tty = lang === "ru" ? "терминал" : "terminal";
    assert.deepEqual(previews, [
      ["linux-riscv64-musl-graphics", gui],
      ["mir-linux-x86_64-graphics", gui], ["wasm-wasi-node-full198", gui],
      ["mir-linux-x86_64-terminal", tty], ["wasm-wasi-node-full198", tty]
    ]);
    const programs = new Set();
    const list = index.split(compactLink)[1].split("<ul>")[1].split("</ul>")[0];
    for (const [, href] of list.matchAll(/href="(read\.html\?doc=[^"]+)"/g)) {
      const target = new URL(href.replaceAll("&amp;", "&"), htmlDir);
      assert.equal(target.searchParams.get("lang"), lang);
      const doc = route(target);
      const page = render(doc, lang);
      if (target.hash) assert.ok(page.includes('id="md-' + target.hash.slice(1) + '"'), href);
      programs.add(doc + target.hash);
    }
    for (const target of ["commander", "db-navigator", "microservice", "notes", "commander#wwm",
      "chat", "agents", "agents#mcp", "language#interpreter", "paint", "ssh", "math", "player", "keyboard",
      "calculator", "archives", "processes", "tools#applications"]) {
      assert.ok(programs.has(target), target);
    }
    const contents = links(sections);
    assert.equal(contents.length, 13);
    assert.deepEqual(contents.slice(0, 4).map(route), ["language", "commander", "agents", "microservice"]);
    assert.equal(contents.filter(link => route(link) === "commander").length, 1);
    const apps = ["paint", "db-navigator", "ssh", "math", "ide", "chat"];
    assert.deepEqual(contents.slice(4, 10).map(route), ["tools", ...apps.slice(1)]);
    assert.ok(!contents.some(link => route(link) === "paint"));
    const tools = render("tools", lang);
    const commander = render("commander", lang);
    const introductions = sections.split('id="md-downloads"')[0];
    for (const key of ["#selection", "#records", "#service", "#experiments", "#sessions", "#proposals"]) {
      assert.ok(introductions.includes("&amp;lang=" + lang + key + '"'), key);
    }
    const catalog = tools.split('id="md-applications"')[1].split("</ul>")[0];
    for (const key of ["#shared-replace", "#wwm", "#size", "#canvas", "#lens", "#save", "#pages"]) {
      assert.ok(catalog.includes(key + '"'), key);
    }
    const notes = render("notes", lang).split("<h2>")[0];
    assert.ok(notes.includes("#shared-replace") && notes.includes("#wwm"));
    const feature = lang === "ru" ? "удалённой массовой правкой" : "remote bulk editing";
    assert.ok(catalog.includes(feature) && notes.includes(feature));
    assert.ok(notes.includes("Ctrl+Z") && catalog.includes("Ctrl+Z"));
    for (const app of [...apps, ...toolPages]) {
      const link = 'href="read.html?doc=' + app + '&amp;lang=' + lang + '"';
      assert.ok(tools.includes(link), link);
      assert.ok(commander.includes(link), link);
    }
    assert.ok(commander.includes('href="read.html?doc=tools&amp;lang=' + lang + '#applications"'));
    for (const app of toolPages) {
      assert.ok(catalog.includes('href="read.html?doc=' + app + '&amp;lang=' + lang + '"'), app);
      const title = render(app, lang).match(/<h1>([^<]+)<\/h1>/)[1];
      const trail = [["html/read.html?doc=" + app + "&lang=" + lang, "line-9", title]];
      const encoded = encodeTrailTuples(trail);
      assert.equal(encoded, "v2:" + app + "." + lang + ";l9");
      assert.deepEqual(decodeTrailTuples(encoded), trail);
    }
    assert.ok(!contents.some(link => route(link) === "c-api"));
    const page = render("language", lang);
    const [before, compact, ...copies] = page.split('id="md-compact"');
    assert.ok(compact && !copies.length && before.includes('id="md-adapters"'));
    assert.doesNotMatch(before, /lmx-downloads\/LMX-(?:Compact|Embedded)-/);
    assert.match(compact, /href="#embedded"/);
    assert.match(compact, /lmx-downloads\/LMX-Embedded-/);
    assert.match(compact, /<p><span id="md-access"><\/span>[^<]+<\/p>\s*<p><span id="md-author"><\/span><a href="https:\/\/michael0xf\.github\.io\/lastcontact\/michael0xf\.html">[^<]+<\/a><\/p>\s*$/);
    const contentsList = page.split("<ol>")[1].split("</ol>")[0];
    const language = links(contentsList.replace(/<ul>[\s\S]*?<\/ul>/g, ""));
    assert.equal(language.pop().hash, "#embedded");
    assert.deepEqual(language.map(route), ["grammar", "semantics", "guide",
      `operators/types.${lang}.md`, "examples.html", "operators.html", "patterns.html", "LMX", "index.html"]);
    const apiLink = `href="read.html?doc=c-api&amp;lang=${lang}"`;
    assert.equal(page.split(apiLink).length - 1, 1);
    if (lang === "ru") {
      const paragraph = before.split('id="md-modules"')[1].split("</p>")[0];
      assert.ok(paragraph.includes(`<a ${apiLink}>`), "C API in the modularity paragraph");
      assert.ok(paragraph.includes('href="read.html?doc=c-api&amp;lang=ru#lmx_loader_apply"'));
      assert.match(paragraph, /установит или удалит/);
      for (const id of ["adapter-tests", "compact-window", "compact-terminal", "compact-sdk"]) {
        assert.ok(page.includes(`id="md-${id}"`) && page.includes(`href="#${id}"`), id);
      }
    } else {
      const embedded = page.split('id="md-embedded"')[1].split('id="md-adapters"')[0];
      assert.ok(embedded.includes(`<a ${apiLink}>`), lang + " Embedded API link");
    }
    assert.equal(language.at(-1).hash, "#project-documents");
    // the repository link (item 8) leads outside the site and carries no lang
    for (const link of [...contents.slice(0, 10), ...language.filter(item => item.hostname !== "github.com")]) assert.equal(link.searchParams.get("lang"), lang);
  }
});

test("both C API guides introduce optional modules before the native API and tables", () => {
  const render = documentRenderer();
  for (const lang of ["ru", "en"]) {
    const page = render("c-api", lang);
    const anchor = name => page.indexOf(`id="md-${name}"`);
    let previous = -1;
    for (const id of ["optional", "sqlite", "methods", "lmx_bind", "lmx_invoke", "service",
      "usage", "availability", "messages", "direct", "fields", "tables", "python-client",
      "abi", "lmx_do", "loader-api", "mix", "catalog", "python"]) {
      const position = anchor(id);
      assert.ok(position > previous, lang + " #" + id);
      previous = position;
    }
    const intro = page.slice(anchor("messages"), anchor("direct"));
    for (const word of ["lmx_message", "tools/list", "tools/call", "actors.c"]) {
      assert.ok(intro.includes(word), lang + " " + word);
    }
    assert.ok(page.slice(anchor("optional"), anchor("usage")).includes("AgentAccess"), lang);
    const tables = page.slice(anchor("tables"), anchor("python-client"));
    for (const fragment of ["columns:", "rows:", "lmx_at", "table.open", "table.sum", "lmx_write"]) {
      assert.ok(tables.includes(fragment), `${lang} #tables ${fragment}`);
    }
    // The platform notes demonstrate resolving SQLite from the WASI Full build.
    // Keep optional modules out of the core API, including filenames and link targets.
    const usage = page.slice(anchor("usage"), anchor("mix"));
    const availability = page.slice(anchor("availability"), anchor("messages"));
    const wasi = availability.match(/<strong>WASI [\s\S]*?<code>sqlite\.memory<\/code>/)?.[0];
    assert.ok(wasi?.includes("<code>abi/full/link.json</code>"), lang + " WASI module index");
    assert.ok(wasi.includes("liblmx_sqlite3.a") && wasi.includes("sqlite3_libversion_number"), lang);
    assert.doesNotMatch(usage, /mp3|csv|\btoy\b/i, lang);
    assert.doesNotMatch(usage.replace(wasi, ""), /json|sqlite/i, lang);
  }
});

test("each C API function has a link, a target and its header signature in both editions", () => {
  const render = documentRenderer();
  const header = readFileSync(new URL("../../html/c-api/lmx.h", import.meta.url), "utf8");
  const entries = Array.from(header.matchAll(/^LMX_API ([^;]+?LMX_CALL (lmx_\w+)\([^;]*\));/gm));
  assert.equal(entries.length, 32);
  for (const lang of ["ru", "en"]) {
    const page = render("c-api", lang);
    const index = page.split('id="md-abi"')[1].split("</table>")[0];
    for (const [, declaration, name] of entries) {
      const signature = declaration.replace("LMX_CALL ", "").replace(/\s+/g, " ");
      assert.ok(index.includes('href="#' + name + '"'), lang + " link to " + name);
      // Module methods are documented above the ABI table, other functions below it.
      const sections = page.split('id="md-' + name + '"');
      assert.equal(sections.length, 2, lang + " anchor for " + name);
      const detail = sections[1].split('<span id="md-')[0];
      assert.ok(detail.includes("<code>" + signature + "</code>"), lang + " " + signature);
    }
  }
});

test("C API bookmarks, search paths and short links share one bilingual navigation entry", () => {
  const { htmlDir, documentUrl } = routing();
  const { entries } = runInNewContext(between("  const requestedKey =", "  const canonicalSources =")
    + "\n({entries});", { page: "reader", requested: "c-api" });
  const [readerPath, source, en, ru] = entries["c-api"];
  assert.equal(readerPath, "html/read.html");
  assert.equal(source, "html/c-api");
  for (const [lang, title] of [["en", en], ["ru", ru]]) {
    const file = `c-api.${lang}.md`;
    assert.equal(documentUrl(file).href, new URL(file, htmlDir).href);
    assert.equal(readFileSync(new URL("../../html/" + file, import.meta.url), "utf8").split(/\r?\n/, 1)[0], "# " + title);
    const ref = `html/read.html?doc=c-api&lang=${lang}`;
    for (const doc of ["c-api", file, "html/" + file]) {
      const url = new URL(`read.html?doc=${doc}&lang=${lang}`, htmlDir);
      assert.deepEqual(canonicalViewerReference(url, { htmlDir }), { ref, identity: "entry:c-api", fixedRoot: false });
    }
    const trail = [[ref, "line-9", title]];
    const encoded = encodeTrailTuples(trail);
    assert.equal(encoded, `v2:c-api.${lang};l9`);
    assert.deepEqual(decodeTrailTuples(encoded), trail);
  }
});

test("C/C++ raw extensions and header templates keep their precise language labels", () => {
  const api = routing();
  for (const suffix of ["c", "C", "cpp", "c++", "cxx", "cc", "hpp", "h++", "hxx"]) {
    assert.equal(api.sourceLanguage("/repository/file." + suffix), suffix.toLowerCase());
  }
  assert.equal(api.sourceLanguage("file.h.in"), "h");
  assert.equal(api.sourceLanguage("file.h.generic"), "h");
  assert.equal(api.sourceLanguage("file.lm2.in"), "lm2");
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

test("Commander and LMX Tools open full-size figures in both languages", () => {
  const api = routing();
  for (const lang of ["en", "ru"]) {
    for (const page of ["commander", "tools", "math", "ide", "db-navigator", ...toolPages]) {
      const source = new URL('html/' + page + '.' + lang + '.md', api.site);
      const article = readFileSync(new URL("../../html/" + page + "." + lang + ".md", import.meta.url), "utf8");
      const pictures = [...article.matchAll(/\[!\[[^\]]*\]\(\.\.\/([^)]*\.png)\)\]\(\.\.\/\1\)/g)];
      const names = pictures.map(match => match[1].split("/").pop());
      if (page === "commander") {
        assert.equal(names[0], "lmx-commander-start.png");
        assert.ok(names.includes("lmx-commander-files.png"));
        assert.deepEqual(names.slice(-3), ["lmx-commander.png", "lmx-commander-nested.png", "lmx-commander-vertical.png"]);
        assert.ok(pictures.at(-3).index > article.indexOf('<a id="document">'));
      }
      if (page === "tools") assert.deepEqual(names, ["lmx-commander-tools.png", "lmx-commander-apps.png", "lmx-commander-roles.png"]);
      assert.ok(names.length, page);
      if (toolPages.includes(page)) {
        const figure = page === "processes" ? "child" : page;
        assert.ok(names.includes("lmx-commander-" + figure + ".png"));
      }
      if (page === "keyboard") {
        assert.ok(new Set(names).size >= 17);
        for (const layout of ["keyboard-pt", "keyboard-fn", "terminal-full", "terminal-flip"]) {
          assert.ok(names.includes("lmx-commander-" + layout + ".png"));
        }
      }
      for (const [, path] of pictures) {
        const file = readFileSync(new URL("../../" + path, import.meta.url));
        assert.equal(file.readUInt32BE(0), 0x89504e47);
        if (page === "keyboard") assert.ok(file.readUInt32BE(16) >= 540 && file.readUInt32BE(20) >= 720);
        assert.equal(api.linkUrl("../" + path, source), new URL(path, api.site).href);
        const versioned = "../" + path + "?v=810b36e1b54c4c62";
        assert.equal(api.linkUrl(versioned, source), new URL(versioned, source).href);
      }
    }
  }
});
