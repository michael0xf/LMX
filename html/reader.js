/*! LMX | (c) 2026 Mikhail Kravchenko | https://michael0xf.github.io/LMX/ | MIT License */
/* LMX document reader: Markdown documents and literal text/source files. */
(() => {
  "use strict";
  // Treat /LMX (no trailing slash) as a directory. Otherwise `new URL("html/", …)`
  // resolves to github.io/html/ and every module/document fetch becomes a NetworkError.
  function pageDirectoryUrl(href = location.href) {
    const url = new URL(href);
    const leaf = url.pathname.split("/").pop() || "";
    if (!url.pathname.endsWith("/") && !/\.[a-z0-9]{1,12}$/i.test(leaf)) url.pathname += "/";
    return url;
  }
  const htmlDir = new URL(document.body.dataset.htmlDir || "./", pageDirectoryUrl());
  if (!htmlDir.pathname.endsWith("/")) htmlDir.pathname += "/";
  const site = new URL("../", htmlDir);
  const patternsDir = new URL("docs/spec/patterns/", site);
  const methodHelpDir = new URL("docs/core_catalog/bindings/help/", site);
  const operatorsDir = new URL("operators/", htmlDir);
  const sourceExtensions = new Set([
    "lmx", "lm2", "lm3", "lm1", "c", "h", "inc", "inl", "cc", "cpp", "c++", "cxx", "hh", "hpp", "h++", "hxx",
    "cs", "erl", "hrl", "go", "hs", "lhs", "java", "js", "mjs", "cjs", "jsx", "json",
    "jl", "lisp", "cl", "lsp", "pl", "pm", "py", "py3", "rs", "scala", "sc",
    "sh", "bash", "zsh", "sql", "ts", "mts", "cts", "tsx", "ebnf", "bnf",
    "dart", "kt", "lua", "php", "ps1", "rb", "swift", "vb", "zig"
  ]);
  let patternDocuments = new Set();
  const address = new URL(location.href);
  const page = document.body.dataset.page;
  // Keep existing reader bookmarks usable. A pinned path belongs to its own revision.
  function migrateToolLink(url) {
    if (url.searchParams.has("ref") || url.searchParams.get("doc") !== "tools") return false;
    let section = url.hash.slice(1).replace(/^md-/, "");
    if (!section || /^page-\d+(-line-\d+)?$/.test(section)) {
      const saved = /^v2:[^;]*;=(?:md-)?(\w+)$/.exec(url.searchParams.get("arrival") || "");
      if (saved) section = saved[1];
    }
    if (!["calculator", "player", "keyboard", "notes", "archives", "processes"].includes(section)) return false;
    url.searchParams.set("doc", section);
    url.searchParams.delete("arrival");
    url.hash = "";
    return true;
  }
  if (page === "reader" && migrateToolLink(address)) history.replaceState(history.state, "", address);
  const originalDoc = address.searchParams.get("doc") || "";
  const requested = address.searchParams.has("ref") ? originalDoc :
    originalDoc.replace(/^(?:\.\.\/)?docs\/spec\/patterns\/examples\//, "docs/spec/comparision/");
  const requestedKey = page === "reader" ? requested : page;
  const key = ["catalog", "introduction", "intro"].includes(requestedKey) ? "index" : requestedKey;
  const entries = {
    index: ["html/index.html", "html/index", "Project documents LMX", "Документы проекта LMX"],
    language: ["html/read.html", "html/language", "The LMX language", "Язык LMX"],
    "c-api": ["html/read.html", "html/c-api", "Embeddable library API", "API встраиваемой библиотеки"],
    agents: ["html/read.html", "html/agents", "API for agents", "API для агентов"],
    microservice: ["html/read.html", "html/microservice", "Building a microservice", "Создание микросервиса"],
    tools: ["html/read.html", "html/tools", "LMX Tools", "LMX Tools"],
    calculator: ["html/read.html", "html/calculator", "Calculator", "Калькулятор"],
    player: ["html/read.html", "html/player", "MP3 player", "MP3-плеер"],
    keyboard: ["html/read.html", "html/keyboard", "Klava", "Клава"],
    notes: ["html/read.html", "html/notes", "Notepad with remote bulk editing", "Блокнот с удалённой массовой правкой"],
    archives: ["html/read.html", "html/archives", "ZIP archives", "Архивы ZIP"],
    processes: ["html/read.html", "html/processes", "Processes and terminals", "Процессы и терминалы"],
    "paint": ["html/read.html", "html/paint", "LMX Paint", "LMX Paint"],
    "db-navigator": ["html/read.html", "html/db-navigator", "Database navigator", "Навигатор по базам данных"],
    "ssh": ["html/read.html", "html/ssh", "SSH terminal", "Терминал SSH"],
    "ide": ["html/read.html", "html/ide", "LMX IDE", "LMX IDE"],
    "math": ["html/read.html", "html/math", "LMX Math", "LMX Math"],
    "chat": ["html/read.html", "html/chat", "Agent chat", "Чат с агентом"],
    patterns: ["html/patterns.html", "html/patterns", "Design pattern comparisons", "Сравнительные примеры шаблонов проектирования"],
    examples: ["html/examples.html", "html/examples", "Source code examples", "Примеры исходного кода"],
    operators: ["html/operators.html", "html/operators", "Language operators", "Операторы языка"],
    semantics: ["html/read.html", "html/LMX_semantics", "Semantics", "Семантика"],
    grammar: ["html/read.html", "html/LMX_grammar", "Grammar", "Грамматика"],
    commander: ["html/read.html", "html/commander", "LMX Commander", "LMX Commander"],
    guide: ["html/read.html", "html/LMX_semantics_guide", "Semantics through examples", "Семантика на примерах"]
  };
  const canonicalSources = {
    semantics: "docs/spec/LMX_semantics",
    grammar: "docs/spec/LMX_grammar",
    guide: "docs/spec/LMX_semantics_guide"
  };
  const known = Object.hasOwn(entries, key);
  let preference;
  try { preference = localStorage.getItem("lmx-language"); } catch {}
  const lang = (address.searchParams.get("lang") || preference) === "ru" ? "ru" : "en";
  const t = (en, ru) => lang === "ru" ? ru : en;
  document.documentElement.lang = lang;
  if (address.searchParams.has("lang")) {
    try { localStorage.setItem("lmx-language", lang); } catch {}
  }

  function entryUrl(name, language) {
    const url = new URL(entries[name][0], site);
    if (entries[name][0] === "html/read.html") url.searchParams.set("doc", name);
    url.searchParams.set("lang", language);
    return url;
  }

  const indexUrl = entryUrl("index", lang);
  const title = known ? t(entries[key][2], entries[key][3]) : t("Document reader", "Просмотр документа");
  const navigationLinks = `<span class="site-footer-links"><a class="back-link">${t("Back", "Назад")}</a><span class="separator">·</span><a class="project-documents-link">${t("Project documents LMX", "Документы проекта LMX")}</a><span class="navigation-ancestors"></span><span class="github-source-row" hidden><span class="separator">·</span><a class="github-source-link">Git</a></span><span class="viewer-version">v69</span></span>`;
  document.title = title + " · LMX";
  document.body.insertAdjacentHTML("beforeend", `
    <canvas class="fractal-background" data-fractal-background aria-hidden="true"></canvas>
    <div class="page-shell">
      <div class="toolbar-row"><form class="find-bar" data-find-form>
        <span class="language-switch"></span>
        <button type="button" data-prev-page>⎗</button>
        <button type="button" data-half-page-up>↑▭</button>
        <button type="button" data-find-up>↑🔍</button>
        <button type="button" data-search-all>all</button>
        <input data-find-input type="search" autocomplete="off" spellcheck="false">
        <button type="submit" data-find-down>🔎↓</button>
        <button type="button" data-half-page-down>▭↓</button>
        <button type="button" data-next-page>⎘</button>
      </form>
        <nav class="site-footer">${navigationLinks}</nav>
      </div>
      <div class="document-scroll">
        <main data-pages-root><section class="doc-page" id="page-1" data-page="1" data-navigation-addressable="false" aria-busy="true"></section></main>
        <time class="document-modified" hidden></time>
      </div>
    </div>`);
  for (const link of document.querySelectorAll(".project-documents-link")) {
    link.href = indexUrl.href + "#project-documents";
    link.title = t(entries.index[2], entries.index[3]);
  }
  let navigationTrail, navigationTrailRequest;
  function navigationTrailNotice(error) {
    const ancestors = document.querySelector(".navigation-ancestors");
    const message = document.createElement("span");
    message.className = "navigation-trail-error";
    message.setAttribute("role", "status");
    message.textContent = t(" · Navigation history is unavailable", " · История переходов недоступна");
    ancestors.replaceChildren(message);
    console.warn("Navigation history could not be restored", error);
  }

  function renderNavigationAncestors(initializeCurrent = false) {
    if (!navigationTrail) return;
    const ancestors = document.querySelector(".navigation-ancestors");
    ancestors.replaceChildren();
    try {
      const options = { htmlDir, language: lang, patternDocuments, positionHash: location.hash,
        initialHash: section.dataset.navigationArrivalHash || address.hash,
        title: section.dataset.navigationTitle || document.title,
        addressableCurrent: section.dataset.navigationAddressable === "true" };
      if (initializeCurrent) {
        const url = navigationTrail.initializeCurrentArrival(location.href, options);
        if (url !== location.href) history.replaceState(history.state, "", url);
      }
      document.querySelector(".project-documents-link").href = navigationTrail.projectDocumentsLink(location.href,
        options);
      const documents = navigationTrail.ancestorLinks(location.href, options);
      const current = navigationTrail.currentPageLink(location.href, options);
      if (current) documents.push(current);
      else if (!options.addressableCurrent && section.dataset.rawSource === "true" && section.dataset.navigationTitle)
        documents.push({current:true, title:section.dataset.navigationTitle});
      for (const entry of documents) {
        const separator = document.createElement("span");
        separator.className = "separator";
        separator.textContent = "·";
        const link = document.createElement(entry.href ? "a" : "span");
        link.className = entry.current ? "navigation-current-link" : "navigation-ancestor-link";
        if (entry.current) link.setAttribute("aria-current", "page");
        if (entry.href) link.href = entry.href;
        link.textContent = entry.title;
        link.title = entry.title;
        ancestors.append(separator, link);
      }
    } catch (error) { navigationTrailNotice(error); }
  }

  function navigationDestination(href, { projectDocuments = false, currentPage = false, destinationTitle = "" } = {}) {
    if (!navigationTrail) return href;
    let destination = new URL(href, location.href);
    if (destination.origin !== site.origin || !destination.pathname.startsWith(site.pathname)) return href;
    const positionHash = window.captureReaderPosition?.() || location.hash;
    try {
      const options = {
        currentUrl: location.href, htmlDir, language: lang, positionHash, patternDocuments,
        title: section.dataset.navigationTitle || document.title,
        destinationTitle,
        addressableCurrent: section.dataset.navigationAddressable === "true"
      };
      if (projectDocuments) destination = new URL(navigationTrail.projectDocumentsLink(location.href, options));
      if (currentPage) {
        const current = navigationTrail.currentPageLink(location.href, options);
        if (current) destination = new URL(current.href);
      }
      return navigationTrail.withNavigationTrail(destination.href, options);
    } catch (error) {
      navigationTrailNotice(error);
      return href;
    }
  }

  function loadNavigationTrail() {
    if (!navigationTrailRequest) navigationTrailRequest = import(new URL("navigation-trail.mjs?v=68", htmlDir).href)
      .then(module => {
        navigationTrail = module;
        renderNavigationAncestors();
        const carryPosition = event => {
          const link = event.target.closest?.("a[href]");
          if (!link || link.hasAttribute("download") || link.getAttribute("href").startsWith("#")) return;
          link.href = navigationDestination(link.href, {
            projectDocuments: link.classList.contains("project-documents-link"),
            currentPage: link.classList.contains("navigation-current-link"),
            destinationTitle: link.textContent.trim()
          });
        };
        // Update the real href before normal, modified, middle-button or menu
        // navigation; every tab carries its own context in its URL.
        for (const type of ["pointerdown", "click", "auxclick", "contextmenu"]) {
          document.addEventListener(type, carryPosition, true);
        }
        return module;
      }).catch(error => {
        navigationTrail = null;
        document.querySelector(".navigation-ancestors")?.replaceChildren();
        console.warn("Navigation trail could not be loaded", error);
        return null;
      });
    return navigationTrailRequest;
  }

  function legacyCatalogDestination(url) {
    if (url.origin !== htmlDir.origin) return null;
    if (!url.pathname.startsWith(htmlDir.pathname)) return null;
    const alias = /^(?:catalog|introduction)(?:\.html|\.(en|ru)\.md)$/.exec(url.pathname.slice(htmlDir.pathname.length));
    if (!alias) return null;
    const result = new URL(indexUrl);
    const language = alias[1] || url.searchParams.get("lang");
    if (language === "en" || language === "ru") result.searchParams.set("lang", language);
    result.hash = url.hash;
    return result;
  }

  function backDestination(referrer) {
    try {
      const previous = new URL(referrer);
      if (/^https?:$/.test(previous.protocol)) return legacyCatalogDestination(previous) || previous;
    } catch {}
    return indexUrl;
  }

  function followBack(event) {
    if (event.defaultPrevented || event.button !== 0 || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    if (history.length > 1) {
      event.preventDefault();
      history.back();
    }
  }

  for (const link of document.querySelectorAll(".back-link")) {
    link.href = backDestination(document.referrer);
    link.addEventListener("click", followBack);
  }
  const controls = document.querySelector(".find-bar");
  const labels = [t("Previous page", "Предыдущая страница"), t("Scroll up", "Прокрутить вверх"),
    t("Find previous", "Найти выше"), t("Search the whole site", "Поиск по всему сайту"), t("Search this document", "Поиск по документу"),
    t("Find next", "Найти ниже"), t("Scroll down", "Прокрутить вниз"), t("Next page", "Следующая страница")];
  [...controls.querySelectorAll("input,button")].forEach((el, i) => {
    el.setAttribute("aria-label", labels[i]);
    el.title = labels[i];
  });
  controls.querySelector("[data-search-all]").addEventListener("click", async () => {
    const { searchPageUrl } = await import(new URL("site-search.mjs?v=50", htmlDir).href);
    const query = controls.querySelector("[data-find-input]").value.trim();
    const destinationTitle = t("Search the whole site", "Поиск по всему сайту") + (query ? ": " + query : "");
    location.href = navigationDestination(searchPageUrl(query, { htmlDir, language: lang }).href, { destinationTitle });
  });
  const languages = controls.querySelector(".language-switch");
  let patternRequest = false;
  let methodHelpRequest = null;
  try {
    const requestedUrl = documentUrl(requested);
    patternRequest = !!requestedUrl && requestedUrl.href.startsWith(patternsDir.href);
    methodHelpRequest = !address.searchParams.has("ref") && requestedUrl && methodHelpPath(requestedUrl);
  } catch {}
  for (const code of ["ru", "en"]) {
    const link = document.createElement("a");
    const url = methodHelpRequest ? methodHelpReaderUrl(methodHelpRequest, code, address.hash) : new URL(address);
    url.searchParams.set("lang", code);
    if (!known && !patternRequest && !methodHelpRequest && !address.searchParams.has("ref") && /\.(en|ru)\.md$/i.test(requested)) {
      url.searchParams.set("doc", requested.replace(/\.(en|ru)\.md$/i, "." + code + ".md"));
    }
    link.href = url;
    link.lang = code;
    link.hreflang = code;
    link.textContent = code.toUpperCase();
    link.setAttribute("aria-label", code === "ru" ? "Русский" : "English");
    if (code === lang) link.setAttribute("aria-current", "true");
    if (languages.childNodes.length) languages.append(" / ");
    languages.append(link);
  }

  const section = document.querySelector(".doc-page");
  const time = document.querySelector("time");
  section.textContent = t("Loading document…", "Загрузка документа…");

  function installBorderedTables(parser) {
    // Native API comments sometimes contain an ASCII border above and below
    // an otherwise ordinary Markdown pipe table. Work on parsed block tokens:
    // code fences, isolated pipe text and ordinary Markdown tables stay literal.
    parser.core.ruler.after("block", "lmx_bordered_tables", state => {
      const tokens = state.tokens;
      for (let i = 3; i < tokens.length; i++) {
        const table = tokens[i];
        const before = tokens.slice(i - 3, i);
        if (table.type !== "table_open" || before[0].type !== "paragraph_open"
            || before[1].type !== "inline" || before[2].type !== "paragraph_close"
            || before[0].level !== table.level || before[0].map?.[1] !== table.map?.[0]) continue;
        const border = /^\s*\|((?:\s*:?-{3,}:?\s*\|)+)\s*$/.exec(before[1].content);
        if (!border) continue;
        const borderCells = border[1].split("|").slice(0, -1).map(value => value.trim());
        let end = i + 1;
        while (end < tokens.length && tokens[end].type !== "table_close") end++;
        if (end === tokens.length) continue;
        const contents = tokens.slice(i + 1, end);
        if (contents.filter(token => token.type === "th_open").length !== borderCells.length) continue;
        // A final matching border is decoration, not a row of dash values.
        let rowStart = end - 1;
        while (rowStart > i && tokens[rowStart].type !== "tr_open") rowStart--;
        const lastRow = tokens.slice(rowStart, end);
        const cells = lastRow.filter(token => token.type === "inline").map(token => token.content.trim());
        if (lastRow.some(token => token.type === "td_open")
            && cells.length === borderCells.length && cells.every((value, n) => value === borderCells[n])) {
          const rowEnd = tokens.findIndex((token, index) => index > rowStart && token.type === "tr_close");
          if (rowEnd > rowStart) tokens.splice(rowStart, rowEnd - rowStart + 1);
        }
        tokens.splice(i - 3, 3);
        i -= 3;
      }
    });
  }

  const md = window.markdownit({ html: false });
  installBorderedTables(md);
  // Document editions and translations share explicit ASCII anchors.
  md.inline.ruler.before("html_inline", "lmx_anchor", (state, silent) => {
    if (state.src[state.pos] !== "<") return false;
    const match = /^<a (?:id|name)=["']([\w.-]+)["']><\/a>/i.exec(state.src.slice(state.pos));
    if (!match) return false;
    if (!silent) {
      const token = state.push("lmx_anchor", "span", 0);
      token.content = match[1];
    }
    state.pos += match[0].length;
    return true;
  });
  md.renderer.rules.lmx_anchor = (tokens, i) => '<span id="md-' + tokens[i].content + '"></span>';

  // Comparison tables mark their minimum with this exact numeric span.
  // Recognize that notation without enabling arbitrary HTML in documents.
  md.inline.ruler.before("html_inline", "lmx_minimum", (state, silent) => {
    if (state.src[state.pos] !== "<") return false;
    const match = /^<span style="color:#176233"><u>(\d+)<\/u><\/span>/.exec(state.src.slice(state.pos));
    if (!match) return false;
    if (!silent) {
      const token = state.push("lmx_minimum", "span", 0);
      token.content = match[1];
    }
    state.pos += match[0].length;
    return true;
  });
  md.renderer.rules.lmx_minimum = (tokens, i) => '<span class="comparison-minimum">' + tokens[i].content + '</span>';

  function patternPath(url) {
    if (url.origin !== patternsDir.origin || !url.pathname.startsWith(patternsDir.pathname)) return null;
    const path = url.pathname.slice(patternsDir.pathname.length).replace(/\.en\.md$/, ".md");
    return patternDocuments.has(path) ? path : null;
  }

  function patternSource(path, language) {
    return new URL(language === "en" ? path.replace(/\.md$/, ".en.md") : path, patternsDir);
  }

  function patternReaderUrl(path, language, hash = "") {
    const source = patternSource(path, language);
    const url = new URL("read.html", htmlDir);
    // Prefer site-root docs/... — Bitbucket CloudFront blocks ../ in query strings.
    url.searchParams.set("doc", "docs/spec/patterns/" + source.pathname.slice(patternsDir.pathname.length));
    url.searchParams.set("lang", language);
    url.hash = hash;
    return url;
  }

  function documentUrl(doc) {
    if (!doc) return null;
    // Canonical links/search results carry repository paths, including root
    // README files. Keep the explicit old html-relative routes working too.
    const pinned = address.searchParams.has("ref");
    const explicit = /^(?:\.{1,2}\/|\/|[a-z][a-z0-9+.-]*:)/i.test(doc);
    const legacyName = /^(index|introduction|catalog|language|c-api|agents|microservice|tools|calculator|player|keyboard|notes|archives|processes|paint|db-navigator|ssh|ide|math|chat|patterns|examples|operators|commander|LMX_semantics|LMX_grammar|LMX_semantics_guide)\.(?:en|ru)\.md$/i.test(doc);
    const url = new URL(doc, explicit || !pinned && (doc.startsWith("operators/") || legacyName) ? htmlDir : site);
    if (!pinned && url.href.startsWith(htmlDir.href)) {
      const retired = /^(?:catalog|introduction)\.(en|ru)\.md$/.exec(url.pathname.slice(htmlDir.pathname.length));
      if (retired) url.pathname = htmlDir.pathname + "index." + retired[1] + ".md";
    }
    return url;
  }

  function operatorPath(url) {
    if (url.origin !== operatorsDir.origin || !url.pathname.startsWith(operatorsDir.pathname)) return null;
    const path = url.pathname.slice(operatorsDir.pathname.length);
    return /\.(en|ru)\.md$/i.test(path) ? path.replace(/\.(en|ru)\.md$/i, "") : null;
  }

  function operatorSource(path, language) {
    return new URL(path + "." + language + ".md", operatorsDir);
  }

  function operatorReaderUrl(path, language, hash = "") {
    const url = new URL("read.html", htmlDir);
    url.searchParams.set("doc", "operators/" + path + "." + language + ".md");
    url.searchParams.set("lang", language);
    url.hash = hash;
    return url;
  }

  function methodHelpPath(url) {
    if (url.origin !== methodHelpDir.origin || !url.pathname.startsWith(methodHelpDir.pathname)) return null;
    const match = /^([A-Za-z0-9_-]+)(?:\.ru)?\.md$/i.exec(url.pathname.slice(methodHelpDir.pathname.length));
    return match ? match[1] : null;
  }

  function methodHelpSource(path, language) {
    return new URL(path + (language === "ru" ? ".ru.md" : ".md"), methodHelpDir);
  }

  function methodHelpReaderUrl(path, language, hash = "") {
    const source = methodHelpSource(path, language);
    const url = new URL("read.html", htmlDir);
    url.searchParams.set("doc", source.pathname.slice(site.pathname.length));
    url.searchParams.set("lang", language);
    url.hash = hash;
    return url;
  }

  function sourceLanguage(name) {
    if (/\.h\.(?:in|generic)$/i.test(name)) return "h";
    if (/\.lm2\.in$/i.test(name)) return "lm2";
    return /\.([a-z0-9+]+)$/i.exec(name)?.[1].toLowerCase() || "";
  }

  function projectText(url) {
    const extension = sourceLanguage(url.pathname);
    if (url.origin !== site.origin || !url.pathname.startsWith(site.pathname)) return false;
    return extension === "md" || extension === "txt" || sourceExtensions.has(extension)
      || !!sourceLinks?.parseRepositorySource(url, { siteUrl: site });
  }

  function textReaderUrl(source, language) {
    const url = new URL("read.html", htmlDir);
    const path = source.pathname.startsWith(site.pathname)
      ? source.pathname.slice(site.pathname.length) : source.pathname;
    url.searchParams.set("doc", path);
    url.searchParams.set("lang", language);
    // Repository-style source references use the same numbered lines in the reader.
    url.hash = /\.md$/i.test(source.pathname) ? source.hash
      : source.hash.replace(/^#L(\d+)(?:-L?\d+)?$/i, "#line-$1");
    return url;
  }

  const searchDescriptions = {
    "index": [
      "LMX project documentation on the language, LMX Commander, agent APIs and microservices.",
      "Документация проекта LMX. Язык, LMX Commander, API для агентов и создание микросервисов."
    ],
    "c-api": [
      "Embed LMX in C and Python applications, read and edit LMX documents and tables, and load additional libraries.",
      "Как встроить LMX в программы на C и Python, читать и изменять документы и таблицы LMX и подключать дополнительные библиотеки."
    ],
    "agents": [
      "How an agent connects to an LMX application, discovers its tools and checks the result.",
      "Как агент подключается к приложению на LMX, получает описание инструментов и проверяет результат."
    ],
    "microservice": [
      "Build an HTTP service for orders in LMX and store the orders in SQLite.",
      "Как создать на LMX HTTP-сервис для приёма заказов и хранить заказы в SQLite."
    ],
    tools: [
      "LMX Tools — applications in the two panes of LMX Commander.",
      "LMX Tools — встроенные приложения LMX Commander."
    ],
    calculator: ["Edit a previous calculation or continue from its result.", "Как исправить выражение и продолжить вычисления с его результата."],
    player: ["Play a folder of MP3 files while using Commander.", "Как слушать музыку и работать с файлами в Commander."],
    keyboard: ["Use the on-screen keyboard in a Commander editor or terminal.", "Как печатать в редакторе и терминале с экранной клавиатуры Commander."],
    notes: ["Replace text throughout a shared Mix document and undo your own edits.", "Удалённая массовая правка в общем документе Mix. Как отменить свои замены и сохранить правки коллег."],
    archives: ["Check filenames in a ZIP archive without extracting it.", "Как проверить содержимое ZIP-архива без распаковки."],
    processes: ["Run a command and return to its terminal session.", "Как запустить команду и вернуться к работающему процессу."],
    "paint": [
      "LMX Paint — edit a picture at actual size and under a magnifying glass.",
      "LMX Paint — работа над рисунком в натуральную величину и под лупой."
    ],
    "db-navigator": [
      "Database navigator — compare a MySQL table with a MongoDB collection side by side.",
      "Навигатор по базам данных — как сопоставить, например, таблицу MySQL и коллекцию MongoDB."
    ],
    "ssh": [
      "SSH terminal — use a remote shell and full-screen programs.",
      "Терминал SSH — командная строка и полноэкранные программы другой машины."
    ],
    "ide": [
      "LMX IDE — check a program, run a draft and return to its source.",
      "LMX IDE — проверка программы, запуск черновика и возврат к исходнику."
    ],
    "math": [
      "LMX Math — from a parabola to the Lorenz attractor. Change the parameters and compare the results.",
      "LMX Math — от параболы до аттрактора Лоренца. Меняйте параметры и сравнивайте результаты."
    ],
    "chat": [
      "Agent chat — ask about the document, selection or recording in the current pane.",
      "Чат с агентом — как задать вопрос о том, что сейчас на панели."
    ],
    "language": [
      "Lingvamyxa (LMX) is a self-hosted actor language for live programming. Explore its graph-based data model, grammar and design pattern comparisons.",
      "Lingvamyxa (LMX) — самоприменимый акторный язык для программирования в ходе исполнения. Введение в модель данных, грамматику языка и примеры реализации шаблонов."
    ],
    "patterns": [
      "Compare implementations of 135 design patterns and algorithms in Lingvamyxa (LMX) and other languages, with code listings and comparison tables.",
      "Сравнение 135 примеров реализации шаблонов и алгоритмов на Lingvamyxa (LMX) и других языках. Исходные тексты, условия сравнения и таблицы размеров."
    ],
    "examples": [
      "LMX source code examples grouped by topic: calls, binding, assignment, arrays, expressions and failure handling, with comments and complete source files.",
      "Примеры исходного кода LMX по темам: вызовы, связывание, присваивание, массивы, выражения и обработка отказов. Комментарии и полные исходные файлы."
    ],
    "operators": [
      "Lingvamyxa (LMX) operators organized by group, with short descriptions, examples and links to the language and adapter documentation.",
      "Операторы Lingvamyxa (LMX) по группам: краткие описания, примеры и ссылки на документацию языка и адаптеров."
    ],
    "semantics": [
      "The LMX language semantics: how structures represent data and code, how names are resolved and how expressions are evaluated.",
      "Семантика LMX: представление данных и кода, поиск имён и правила вычисления выражений."
    ],
    "grammar": [
      "Learn LMX notation through examples: tree and table data, Mix markup, fields, literals, expressions and nested structures.",
      "Грамматика LMX на примерах: деревья и таблицы данных, разметка Mix, поля, литералы, выражения и вложенные структуры."
    ],
    "commander": [
      "Explore LMX Commander, a two-pane file manager written as a document that can open inside one of its own panes.",
      "Как устроен LMX Commander — двухпанельный файловый менеджер, который можно открыть как документ в одной из его собственных панелей."
    ],
    "guide": [
      "Learn LMX semantics through examples of declarations, calls, arguments, arrays, composition and changes to a running program.",
      "Семантика LMX на примерах: объявления, вызовы, аргументы, массивы, композиция и изменение работающей программы."
    ]
  };

  function updateSearchMetadata(pattern, operator) {
    // A reader URL can serve either translation of many documents.
    // Only advertise a document after its Markdown was loaded successfully.
    if (!known && !pattern && !operator) {
      document.querySelector('meta[name="robots"]').content = "noindex, follow";
      return;
    }
    const base = new URL("./", document.querySelector('link[rel="sitemap"]').href);
    for (const language of ["en", "ru"]) {
      const route = pattern ? patternReaderUrl(pattern, language)
        : operator ? operatorReaderUrl(operator, language) : entryUrl(key, language);
      const relative = key === "index"
        ? (language === "en" ? "./" : "?lang=ru")
        : route.href.slice(site.href.length);
      const href = new URL(relative, base).href;
      let alt = document.querySelector('link[rel="alternate"][hreflang="' + language + '"]');
      if (!alt) {
        alt = document.createElement("link");
        alt.rel = "alternate";
        alt.hreflang = language;
        document.head.append(alt);
      }
      alt.href = href;
      if (language === lang) {
        const canonical = document.createElement("link");
        canonical.rel = "canonical";
        canonical.href = href;
        document.head.append(canonical);
      }
    }
    const heading = pattern || operator ? section.querySelector("h1")?.textContent.trim() : title;
    document.title = (heading || title) + " · Lingvamyxa (LMX)";
    const description = pattern
      ? t("Implementation and comparison in LMX: ", "Реализация и сравнение на LMX: ") + (heading || title)
      : operator ? t("LMX operator reference: ", "Справочник операторов LMX: ") + (heading || title)
      : searchDescriptions[key][lang === "ru" ? 1 : 0];
    document.querySelector('meta[name="description"]').content = description;
  }

  function linkUrl(href, source) {
    if (href.startsWith("#")) return href;
    const url = new URL(href, source);
    const reference = sourceLinks?.parseRepositorySource(url, { siteUrl: site });
    // Large source files cannot rely on GitHub's blob-page renderer. Preserve
    // the exact repository ref and line in our literal-source reader instead.
    if (reference?.origin === "github") {
      return sourceLinks.sourceReaderUrl(reference, { htmlUrl: htmlDir, language: lang }).href;
    }
    if (!url.href.startsWith(site.href)) return url.href;
    const landing = legacyCatalogDestination(url);
    if (landing) return landing.href;
    for (const [name, entry] of Object.entries(entries)) {
      for (const language of ["en", "ru"]) {
        const sources = [entry[1], canonicalSources[name]].filter(Boolean);
        if (sources.some(base => url.pathname === new URL(base + "." + language + ".md", site).pathname)) {
          const dest = entryUrl(name, language);
          dest.hash = url.hash;
          return dest.href;
        }
      }
    }
    const pattern = patternPath(url);
    if (pattern) return patternReaderUrl(pattern, lang, url.hash).href;
    const operator = operatorPath(url);
    if (operator) return operatorReaderUrl(operator, lang, url.hash).href;
    const methodHelp = methodHelpPath(url);
    if (methodHelp) return methodHelpReaderUrl(methodHelp, lang, url.hash).href;
    if (projectText(url) && !/\.html?$/i.test(url.pathname)) {
      if (reference && !/\.md$/i.test(reference.path)) {
        return sourceLinks.sourceReaderUrl(reference, { htmlUrl: htmlDir, language: lang }).href;
      }
      return textReaderUrl(url, lang).href;
    }
    if (isCommanderFigure(url)) return url.href;
    if (url.href.startsWith(htmlDir.href) || url.pathname === new URL("index.html", site).pathname) return url.href;
    // Other project files retain their canonical repository links.
    return "https://github.com/michael0xf/LMX/blob/main/" + url.href.slice(site.href.length);
  }

  // THE PUBLISHED COPY. A copy of this site may not serve a file that the published site has (a host that refuses the file, a mirror that lags behind): the
  // same path is then taken from the published GitHub site, and the page says so. A file missing there too gives the answer of this site, as before.
  const publishedSite = new URL("https://michael0xf.github.io/LMX/");
  const takenFromPublished = new Map();
  async function siteFetch(address, options) {
    const response = await fetch(address, options);
    const wanted = new URL(address, site).href;
    if ((response.status !== 403 && response.status !== 404) || !wanted.startsWith(site.href) || site.href === publishedSite.href) return response;
    const copy = new URL(wanted.slice(site.href.length), publishedSite);
    let published;
    try {
      published = await fetch(copy.href, options);
    } catch {
      return response;
    }
    if (!published.ok) return response;
    takenFromPublished.set(wanted.split("#")[0], copy.href);
    return new Response(await published.arrayBuffer(), {status: published.status, headers: published.headers});
  }
  function tellPublished(url) {
    const copy = takenFromPublished.get(new URL(url, site).href.split("#")[0]);
    if (!copy) return;
    const note = document.createElement("p");
    note.className = "published-copy";
    note.append(t("This site does not serve the file; it is shown from the published GitHub site: ", "Этот сайт не отдаёт файл; он показан с опубликованного сайта GitHub: "));
    const link = document.createElement("a");
    link.href = copy;
    link.textContent = copy;
    note.append(link);
    section.before(note);
  }

  function isCommanderFigure(url) {
    return /\/docs\/com\.mtk\.map\/lmx_commander\/lmx-commander[^/]*\.png$/i.test(url.pathname);
  }

  let sourceLinks, sourceLinksRequest;
  function loadSourceLinks() {
    if (!sourceLinksRequest) {
      sourceLinksRequest = import(new URL("source-links.mjs?v=53", htmlDir).href)
        .then(module => (sourceLinks = module))
        .catch(error => {
          console.warn("Source links could not be loaded", error);
          sourceLinks = null;
          return null;
        });
    }
    return sourceLinksRequest;
  }

  let markdownDetailsRequest;
  function loadMarkdownDetails() {
    if (!markdownDetailsRequest) {
      markdownDetailsRequest = import(new URL("markdown-details.mjs?v=52", htmlDir).href)
        .then(module => module.installDetailsBlocks(md))
        .catch(error => {
          console.warn("Markdown details could not be loaded", error);
          return null;
        });
    }
    return markdownDetailsRequest;
  }

  let highlighting;
  function loadHighlighting() {
    if (!highlighting) {
      highlighting = import(new URL("../lmx-dev/js-parser/highlight.mjs?v=55", htmlDir).href).catch(error => {
        console.warn("LMX highlighting could not be loaded", error);
        return null;
      });
    }
    return highlighting;
  }

  let cHighlighting;
  function loadCHighlighting() {
    if (!cHighlighting) {
      cHighlighting = import(new URL("c-highlight.mjs?v=49", htmlDir).href).catch(error => {
        console.warn("Source highlighting could not be loaded", error);
        return null;
      });
    }
    return cHighlighting;
  }

  let codeLanguages;
  function loadCodeLanguages() {
    if (!codeLanguages) {
      codeLanguages = import(new URL("code-languages.mjs?v=49", htmlDir).href).catch(error => {
        console.warn("Source-language routing could not be loaded", error);
        return null;
      });
    }
    return codeLanguages;
  }

  document.addEventListener("copy", copySourceSelection);

  function codeLanguage(pre) {
    if (pre.dataset.language) return pre.dataset.language.trim().toLowerCase().replace(/^\./, "");
    const code = pre.querySelector("code");
    const language = code && [...code.classList].find(name => name.startsWith("language-"));
    return language ? language.slice("language-".length).toLowerCase().replace(/^\./, "") : "";
  }

  function sourceLine(text, start, end, spans, cursor, language = "lmx") {
    const fragment = document.createDocumentFragment();
    let position = start;
    let plain = "";
    while (position < end) {
      while (cursor.index < spans.length && spans[cursor.index].end <= position) cursor.index++;
      const span = spans[cursor.index];
      const stop = span ? Math.min(end, span.start > position ? span.start : span.end) : end;
      const piece = text.slice(position, stop);
      if (!span || span.start > position || span.kind === "plain" || span.kind === "name") plain += piece;
      else {
        if (plain) {
          fragment.append(plain);
          plain = "";
        }
        const token = document.createElement("span");
        token.className = language + "-token " + language + "-token-" + span.kind;
        token.textContent = piece;
        fragment.append(token);
      }
      position = stop;
    }
    if (plain) fragment.append(plain);
    return fragment;
  }

  function copySourceSelection(event) {
    if (event.defaultPrevented || !event.clipboardData) return;
    const active = document.activeElement;
    if (active?.matches("input,textarea") || active?.isContentEditable) return;
    const selection = window.getSelection();
    if (!selection || selection.rangeCount !== 1 || selection.isCollapsed) return;
    const range = selection.getRangeAt(0);
    const ancestor = range.commonAncestorContainer;
    const element = ancestor.nodeType === Node.ELEMENT_NODE ? ancestor : ancestor.parentElement;
    let pre = element?.closest("pre");
    let text;
    if (pre && section.contains(pre)) text = range.toString();
    else if (section.dataset.rawSource === "true") {
      // Select All on a raw-source page includes the viewer's navigation too.
      // Copy the fully selected source, not browser-rendered grid rows or UI.
      pre = section.querySelector("pre");
      if (!pre) return;
      const contents = document.createRange();
      contents.selectNodeContents(pre);
      if (range.compareBoundaryPoints(Range.START_TO_START, contents) > 0) return;
      if (range.compareBoundaryPoints(Range.END_TO_END, contents) < 0) {
        // Chromium Select All can stop before the final line separator when
        // the source is the page's last selectable content. Admit only that
        // text-equivalent EOF boundary, never an unselected source suffix.
        if (!pre.contains(range.endContainer)) return;
        const remainder = document.createRange();
        remainder.setStart(range.endContainer, range.endOffset);
        remainder.setEnd(pre, pre.childNodes.length);
        if (!/^[\r\n]*$/.test(remainder.toString())) return;
      }
      text = pre.textContent;
    } else return;
    // Browser-rendered selection text can discard a final LF or normalize CRLF.
    // Range's stringifier reads the exact text without cloning a large source
    // tree. Unlike rendered Selection text, it keeps the original separators.
    event.clipboardData.setData("text/plain", text);
    event.preventDefault();
  }

  async function numberRows() {
    let n = 0;
    function number(el, syntax = false) {
      const num = document.createElement("span");
      n++;
      el.classList.toggle("line-row", true);
      if (!syntax) el.classList.toggle("line-row-color-" + n % 6, true);
      if (!el.id) el.id = "line-" + n;
      el.dataset.line = n;
      num.className = "line-number";
      num.setAttribute("aria-hidden", "true");
      // The gutter is decoration; keep its digits out of copied source text.
      num.dataset.line = n;
      return num;
    }
    function row(content, syntax = false) {
      const el = document.createElement("span");
      const num = number(el, syntax);
      const body = document.createElement("span");
      body.className = "line-content";
      body.append(...content);
      el.append(num, body);
      return el;
    }
    const blocks = section.querySelectorAll("h1,h2,h3,h4,h5,h6,p,li,pre,table,caption,tr,summary");
    for (const el of blocks) {
      if (el.tagName === "PRE") {
        const language = codeLanguage(el);
        const lmxSyntax = /^(lmx|lm2|lm3)$/.test(language);
        const plain = !language || /^(text|txt|plain|plaintext|text\/plain|unparsed)$/.test(language);
        const routing = !lmxSyntax && !plain ? await loadCodeLanguages() : null;
        const prismSyntax = !!routing?.isPrismLanguage(language);
        const cSyntax = prismSyntax && routing.isCLanguage(language);
        const syntax = lmxSyntax || prismSyntax;
        const terminal = !syntax;
        const text = el.textContent;
        const highlighter = lmxSyntax ? await loadHighlighting() : prismSyntax ? await loadCHighlighting() : null;
        let spans = [];
        if (highlighter) {
          try { spans = highlighter.highlightSource(text, language); }
          catch (error) { console.warn("Source highlighting failed; showing original text", error); }
        }
        el.classList.toggle("lmx-highlight", lmxSyntax);
        el.classList.toggle("c-highlight", cSyntax);
        el.classList.toggle("prism-highlight", prismSyntax && !cSyntax);
        el.classList.toggle("terminal-source", terminal);
        if (language) el.dataset.language = language;
        el.toggleAttribute("data-source-code", !plain);
        // Keep the actual separators, including blank lines and a final LF.
        // Grid rows alone do not supply reliable plain-text clipboard breaks.
        const lines = text.matchAll(/[^\r\n]*(?:\r\n|\r|\n)|[^\r\n]+$/g);
        const rows = document.createDocumentFragment();
        const chunked = prismSyntax && text.length > 1000000;
        let chunkRows = document.createDocumentFragment();
        let chunkLines = 0;
        function finishChunk() {
          if (!chunked || !chunkLines) return;
          const chunk = document.createElement("span");
          chunk.className = "source-chunk";
          chunk.setAttribute("style", "--source-chunk-lines: " + chunkLines);
          chunk.append(chunkRows);
          rows.append(chunk);
          chunkRows = document.createDocumentFragment();
          chunkLines = 0;
        }
        const cursor = { index: 0 };
        let lineCount = 0;
        for (const line of lines) {
          const content = syntax ? sourceLine(text, line.index, line.index + line[0].length, spans, cursor,
            cSyntax ? "c" : prismSyntax ? "prism" : "lmx") : line[0];
          (chunked ? chunkRows : rows).append(row([content], syntax || terminal));
          lineCount++;
          chunkLines++;
          if (lineCount % 1000 === 0) {
            finishChunk();
            // Keep the growing tree detached: laying out every intermediate
            // prefix makes large C amalgamations progressively slower.
            await new Promise(resolve => window.requestAnimationFrame(resolve));
          }
        }
        if (!lineCount) rows.append(row([""], syntax || terminal));
        finishChunk();
        el.replaceChildren(rows);
      } else if (el.tagName === "TABLE") {
        const wrap = document.createElement("div");
        wrap.className = "table-scroll";
        el.replaceWith(wrap);
        wrap.append(el);
      } else if (el.tagName === "SUMMARY") {
        // Keep the browser's native disclosure control and marker. Number its
        // caption without moving the containing details into an inline row.
        const num = number(el);
        const content = document.createElement("span");
        content.className = "line-content";
        content.append(...el.childNodes);
        el.append(num, content);
      } else if (el.tagName === "CAPTION") {
        const num = number(el);
        const content = document.createElement("div");
        content.className = "line-content";
        content.append(...el.childNodes);
        el.append(num, content);
      } else if (el.tagName === "TR") {
        // Keep native table layout, including shared columns and spanning cells.
        const num = number(el);
        const cells = [...el.children].filter(cell => /^(TD|TH)$/.test(cell.tagName));
        for (const cell of cells) {
          const content = document.createElement("div");
          content.className = "line-content";
          content.append(...cell.childNodes);
          cell.append(content);
        }
        if (cells.length) cells[0].prepend(num);
      } else {
        // Prose inside a cell keeps the colour and number of its table row.
        if (el.closest("td,th,caption")) continue;
        // Tight list items have inline content and may also contain nested block lists.
        const block = node => /^(UL|OL|P|PRE|BLOCKQUOTE|TABLE|DIV|DETAILS|SUMMARY|H[1-6])$/.test(node?.tagName);
        const nodes = [...el.childNodes].filter(node => {
          // Markdown separates child blocks with newlines. Moving those into
          // the numbered label renders a blank line per block under pre-line.
          if (el.tagName === "LI" && node.nodeType === Node.TEXT_NODE &&
              !node.textContent.trim() && (block(node.previousSibling) || block(node.nextSibling))) return false;
          return !block(node);
        });
        if (nodes.some(node => node.textContent.trim() || node.nodeName === "IMG" || node.querySelector?.("img"))) {
          const first = nodes[0];
          const marker = document.createComment("");
          first.before(marker);
          marker.replaceWith(row(nodes));
        }
      }
    }
  }

  function setGithubSource(url) {
    if (url) section.dataset.githubSourceUrl = url;
    else delete section.dataset.githubSourceUrl;
    // Navigation supplies the current physical line after the new rows exist.
    for (const row of document.querySelectorAll(".github-source-row")) row.hidden = true;
  }

  function svgRootSize(markup) {
    const tag = String(markup).match(/<svg\b[^>]*>/i)?.[0] || "";
    const width = tag.match(/\bwidth="([0-9.]+)"/i)?.[1];
    const height = tag.match(/\bheight="([0-9.]+)"/i)?.[1];
    return width && height ? { width, height } : null;
  }

  // Reserve the SVG's natural dimensions before showing it. CSS keeps this
  // size on roomy screens and shrinks it proportionally to the text column.
  // The reserved aspect ratio prevents image decoding from moving unread text.
  async function showReadingIllustration(image, url) {
    image.classList.add("reading-illustration");
    image.closest("p")?.classList.add("reading-figure");
    try {
      const response = await fetch(url.href);
      if (!response.ok) throw new Error(String(response.status));
      const size = svgRootSize(await response.text());
      if (size && image.isConnected) {
        image.setAttribute("width", size.width);
        image.setAttribute("height", size.height);
      }
    } catch {}
    if (image.isConnected) image.src = url.href;
  }

  async function show(text, source, modified, markdown = true, pattern = null, operator = null, sourceName = source.pathname, githubSourceUrl = null, addressableCurrent = true) {
    section.dataset.rawSource = String(!markdown);
    section.dataset.navigationAddressable = String(addressableCurrent);
    const language = sourceLanguage(sourceName);
    const linkedSource = !markdown && /^(c|h|c99|inc|inl|cc|cpp|c\+\+|cxx|hh|hpp|h\+\+|hxx|lmx|lm1|lm2|lm3)$/.test(language);
    setGithubSource(linkedSource ? githubSourceUrl : null);
    if (markdown) {
      await Promise.all([loadSourceLinks(), loadMarkdownDetails()]);
      section.innerHTML = md.render(text);
      const downloads = new URL("downloads/", htmlDir);
      for (const link of section.querySelectorAll("a[href]")) {
        const href = link.getAttribute("href");
        const url = new URL(href, source);
        if (url.href.startsWith(downloads.href)) {
          link.href = url.href;
          link.download = "";
        } else link.href = linkUrl(href, source);
      }
      for (const image of section.querySelectorAll("img")) {
        const url = new URL(image.getAttribute("src"), source);
        if (isCommanderFigure(url))
          image.classList.add("commander-figure");
        if (/\/(?:reading\/images|figures)\/[^/]+\.svg$/i.test(url.pathname)) {
          // Cancel the relative src from innerHTML before the first paint can
          // commit a 0-height box, then restore after the size is known.
          image.removeAttribute("src");
          void showReadingIllustration(image, url);
        } else {
          image.src = url.href;
        }
      }
      for (const heading of section.querySelectorAll("h1,h2,h3,h4,h5,h6")) {
        const slug = heading.textContent.trim().toLowerCase().replace(/[^\p{L}\p{N}\s_-]/gu, "").replace(/\s+/g, "-");
        let id = "md-" + slug;
        for (let i = 1; document.getElementById(id); i++) id = "md-" + slug + "-" + i;
        heading.id = id;
      }
    } else {
      const pre = document.createElement("pre");
      pre.textContent = text;
      pre.dataset.language = sourceLanguage(sourceName);
      section.replaceChildren(pre);
    }
    updateSearchMetadata(pattern, operator);
    let sourceTitle = sourceName.split("/").pop();
    try { sourceTitle = decodeURIComponent(sourceTitle); } catch {}
    section.dataset.navigationTitle = !markdown ? sourceTitle : known ? title
      : section.querySelector("h1")?.textContent.trim() || sourceTitle;
    renderNavigationAncestors(true);
    await numberRows();
    const date = new Date(modified || NaN);
    if (!Number.isNaN(date.getTime())) {
      time.hidden = false;
      time.dateTime = date.toISOString();
      time.textContent = new Intl.DateTimeFormat(lang === "ru" ? "ru" : "en-GB", {
        day: "2-digit", month: "2-digit", year: "numeric", hour: "2-digit", minute: "2-digit"
      }).format(date);
    }
    section.setAttribute("aria-busy", "false");
    startNavigation(document.querySelector("main"));
  }

  function filePicker(message) {
    setGithubSource(null);
    section.dataset.navigationAddressable = "false";
    delete section.dataset.navigationTitle;
    document.querySelector('meta[name="robots"]').content = "noindex, follow";
    section.textContent = "";
    section.setAttribute("aria-busy", "false");
    const label = document.createElement("label");
    label.className = "file-load";
    label.textContent = message || t("Open a document or source file", "Открыть документ или исходный файл");
    const input = document.createElement("input");
    input.type = "file";
    input.accept = [".md", ".txt", ".h.in", ".h.generic", ".lm2.in", ...[...sourceExtensions].map(extension => "." + extension)].join(",");
    input.addEventListener("change", async () => {
      const file = input.files[0];
      if (!file) return;
      document.title = file.name + " · LMX";
      await show(await file.text(), htmlDir, file.lastModified, /\.md$/i.test(file.name), null, null, file.name, null, false);
    });
    label.append(input);
    section.append(label);
  }

  async function load() {
    await loadNavigationTrail();
    if (page === "reader" && requested === "search") {
      const { mountSiteSearch } = await import(new URL("site-search.mjs?v=50", htmlDir).href);
      const query = address.searchParams.get("q") || "";
      controls.querySelector("[data-find-input]").value = query;
      const searchTitle = t("Search the whole site", "Поиск по всему сайту") + (query ? ": " + query : "");
      document.title = searchTitle + " · LMX";
      section.dataset.navigationTitle = searchTitle;
      section.dataset.navigationAddressable = "true";
      renderNavigationAncestors(true);
      document.querySelector('meta[name="robots"]').content = "noindex, follow";
      section.replaceChildren();
      const search = mountSiteSearch({ container: section, query, language: lang, htmlDir,
        initialLimit: address.searchParams.get("shown"),
        onLimitChange(limit) {
          const url = new URL(location.href);
          url.searchParams.set("shown", String(limit));
          history.replaceState(history.state, "", url.href);
          renderNavigationAncestors();
        }
      });
      window.addEventListener("pagehide", () => search.cancel(), { once: true });
      section.setAttribute("aria-busy", "false");
      const navigation = startNavigation(document.querySelector("main"));
      // A returned search page can still be shorter than its saved position
      // until results arrive. Restore once after completion unless the reader
      // has already chosen another position or control in the meantime.
      let restorePending = Boolean(address.hash);
      const cancelRestore = () => { restorePending = false; };
      const events = ["pointerdown", "wheel", "keydown", "touchstart"];
      const cleanupRestore = () => {
        for (const type of events) document.removeEventListener(type, cancelRestore, true);
        window.removeEventListener("hashchange", cancelRestore);
        window.removeEventListener("pagehide", abandonRestore);
      };
      const abandonRestore = () => { cancelRestore(); cleanupRestore(); };
      if (restorePending) {
        for (const type of events) document.addEventListener(type, cancelRestore, true);
        window.addEventListener("hashchange", cancelRestore);
        window.addEventListener("pagehide", abandonRestore, { once: true });
      }
      search.finished.then(() => {
        cleanupRestore();
        if (restorePending) navigation.restorePosition(address.hash);
      }).catch(error => { cleanupRestore(); console.warn("Site search failed", error); });
      return;
    }
    if (!known && !requested) return filePicker();
    let source = known
      ? new URL(entries[key][1] + "." + lang + ".md", site)
      : documentUrl(requested);
    const links = await loadSourceLinks();
    const pinned = address.searchParams.get("ref");
    const reference = !known && links?.parseRepositorySource?.(source, { siteUrl: site, revision: pinned });
    if (pinned && !reference) throw new Error("Invalid repository source or revision");
    if (links && reference && (pinned || reference.origin === "github" || !/\.md$/i.test(reference.path))) {
      const loaded = await links.loadRepositorySource({ ...reference, hash: address.hash || reference.hash }, { siteUrl: site, fetch: siteFetch });
      document.title = reference.path.split("/").pop() + " · LMX";
      if (loaded.reference.hash && loaded.reference.hash !== address.hash) {
        const normalized = new URL(location.href);
        normalized.hash = loaded.reference.hash;
        history.replaceState(null, "", normalized);
      }
      const github = links.sourceGitHubUrl(loaded.reference);
      section.dataset.navigationArrivalHash = loaded.reference.hash || address.hash;
      await show(loaded.text, loaded.url, loaded.modified, /\.md$/i.test(reference.path), null, null, reference.path, github?.href);
      tellPublished(loaded.url);
      return;
    }
    if (key === "patterns" || (/\.md$/i.test(source.pathname) && source.href.startsWith(patternsDir.href))) {
      const manifest = await siteFetch(new URL("patterns-documents.json", htmlDir), {cache: "no-cache"});
      if (!manifest.ok) throw new Error("HTTP " + manifest.status + " " + manifest.url);
      patternDocuments = new Set(await manifest.json());
    }
    const pattern = patternPath(source);
    if (pattern) {
      source = patternSource(pattern, lang);
      for (const link of languages.querySelectorAll("a")) {
        link.href = patternReaderUrl(pattern, link.lang, address.hash);
      }
    }
    const operator = operatorPath(source);
    if (operator) {
      source = operatorSource(operator, lang);
      for (const link of languages.querySelectorAll("a")) {
        link.href = operatorReaderUrl(operator, link.lang, address.hash);
      }
    }
    const methodHelp = methodHelpPath(source);
    if (methodHelp) source = methodHelpSource(methodHelp, lang);
    if (!known && !projectText(source)) throw new Error("Document outside the published project or unsupported file type");
    let response;
    try {
      response = await siteFetch(source, {cache: "no-cache"});
    } catch (error) {
      error.message = (error.message || "NetworkError") + " · " + source.href;
      throw error;
    }
    if (!response.ok) throw new Error("HTTP " + response.status + " · " + source.href);
    if (!known) document.title = decodeURIComponent(source.pathname.split("/").pop()) + " · LMX";
    await show(await response.text(), source, response.headers.get("last-modified"), /\.md$/i.test(source.pathname), pattern, operator);
    tellPublished(source);
  }
  load().catch(error => filePicker(t("Could not load the document. Open a local file", "Не удалось загрузить документ. Откройте локальный файл") + " (" + (lang === "ru" && error.messageRu || error.message) + ")"));
})();
