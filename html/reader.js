/*! LMX | (c) 2026 Mikhail Kravchenko | https://michael0xf.github.io/LMX/ | MIT License */
/* LMX document reader. All document content comes from Markdown files. */
(() => {
  "use strict";
  const htmlDir = new URL(document.body.dataset.htmlDir, location.href);
  const site = new URL("../", htmlDir);
  const address = new URL(location.href);
  const page = document.body.dataset.page;
  const requested = address.searchParams.get("doc") || "";
  const key = page === "reader" ? requested : page;
  const entries = {
    introduction: ["index.html", "html/introduction", "Introduction", "Введение"],
    catalog: ["html/catalog.html", "html/catalog", "Catalog", "Каталог"],
    semantics: ["html/read.html", "docs/spec/LMX_semantics", "Semantics", "Семантика"],
    grammar: ["html/read.html", "docs/spec/LMX_grammar", "Grammar", "Грамматика"]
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
    if (name === "grammar" || name === "semantics") url.searchParams.set("doc", name);
    url.searchParams.set("lang", language);
    return url;
  }

  const catalogUrl = entryUrl("catalog", lang);
  const title = known ? t(entries[key][2], entries[key][3]) : t("Document reader", "Просмотр документа");
  document.title = title + " · LMX";
  document.body.insertAdjacentHTML("beforeend", `
    <canvas class="fractal-background" data-fractal-background aria-hidden="true"></canvas>
    <div class="page-shell">
      <div class="toolbar-row"><form class="find-bar" data-find-form>
        <span class="language-switch"></span>
        <button type="button" data-prev-page>⎗</button>
        <button type="button" data-half-page-up>↑▭</button>
        <button type="button" data-find-up>↑🔍</button>
        <input data-find-input type="search" autocomplete="off" spellcheck="false">
        <button type="submit" data-find-down>🔎↓</button>
        <button type="button" data-half-page-down>▭↓</button>
        <button type="button" data-next-page>⎘</button>
      </form></div>
      <div class="document-scroll">
        <nav class="site-footer"><a class="catalog-link">LMX</a><span class="viewer-version">v38</span></nav>
        <main data-pages-root><section class="doc-page" id="page-1" data-page="1" aria-busy="true"></section></main>
        <time class="document-modified" hidden></time>
        <nav class="site-footer site-footer-bottom"><a class="catalog-link">LMX</a><span class="viewer-version">v38</span></nav>
      </div>
    </div>`);
  for (const link of document.querySelectorAll(".catalog-link")) {
    link.href = catalogUrl;
    link.title = t("Document catalog", "Каталог документов");
  }
  const controls = document.querySelector(".find-bar");
  const labels = [t("Previous page", "Предыдущая страница"), t("Scroll up", "Прокрутить вверх"),
    t("Find previous", "Найти выше"), t("Search this document", "Поиск по документу"),
    t("Find next", "Найти ниже"), t("Scroll down", "Прокрутить вниз"), t("Next page", "Следующая страница")];
  [...controls.querySelectorAll("input,button")].forEach((el, i) => {
    el.setAttribute("aria-label", labels[i]);
    el.title = labels[i];
  });
  const languages = controls.querySelector(".language-switch");
  for (const code of ["ru", "en"]) {
    const link = document.createElement("a");
    const url = new URL(address);
    url.searchParams.set("lang", code);
    if (!known && /\.(en|ru)\.md$/i.test(requested)) {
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
  const md = window.markdownit({ html: false });
  // The canonical specifications use explicit ASCII anchors shared by their translations.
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

  function linkUrl(href, source) {
    if (href.startsWith("#")) return href;
    const url = new URL(href, source);
    if (!url.href.startsWith(site.href)) return url.href;
    for (const [name, entry] of Object.entries(entries)) {
      for (const language of ["en", "ru"]) {
        if (url.pathname === new URL(entry[1] + "." + language + ".md", site).pathname) {
          const dest = entryUrl(name, language);
          dest.hash = url.hash;
          return dest.href;
        }
      }
    }
    if (url.href.startsWith(htmlDir.href) && /\.(md|txt)$/i.test(url.pathname)) {
      const dest = new URL("read.html", htmlDir);
      dest.searchParams.set("doc", url.pathname.slice(htmlDir.pathname.length));
      dest.searchParams.set("lang", lang);
      dest.hash = url.hash;
      return dest.href;
    }
    if (url.href.startsWith(htmlDir.href) || url.pathname === new URL("index.html", site).pathname) return url.href;
    // Related specifications, sources and fixtures open at their canonical repository paths.
    return "https://github.com/michael0xf/LMX/blob/main/" + url.href.slice(site.href.length);
  }

  function numberRows() {
    let n = 0;
    function row(content) {
      const el = document.createElement("span");
      const num = document.createElement("span");
      const body = document.createElement("span");
      n++;
      el.className = "line-row line-row-color-" + n % 7;
      el.id = "line-" + n;
      el.dataset.line = n;
      num.className = "line-number";
      num.setAttribute("aria-hidden", "true");
      num.textContent = n;
      body.className = "line-content";
      body.append(...content);
      el.append(num, body);
      return el;
    }
    const blocks = section.querySelectorAll("h1,h2,h3,h4,h5,h6,p,li,pre,table");
    for (const el of blocks) {
      if (el.tagName === "PRE") {
        const lines = el.textContent.replace(/\n$/, "").split("\n");
        el.replaceChildren(...lines.map(line => row([line])));
      } else if (el.tagName === "TABLE") {
        const wrap = document.createElement("div");
        el.replaceWith(wrap);
        wrap.append(row([el]));
      } else {
        // Tight list items have inline content and may also contain nested block lists.
        const nodes = [...el.childNodes].filter(node =>
          node.nodeType === Node.TEXT_NODE || !/^(UL|OL|P|PRE|BLOCKQUOTE|TABLE|DIV|H[1-6])$/.test(node.tagName));
        if (nodes.some(node => node.textContent.trim() || node.nodeName === "IMG")) {
          const first = nodes[0];
          const marker = document.createComment("");
          first.before(marker);
          marker.replaceWith(row(nodes));
        }
      }
    }
  }

  function show(text, source, modified, markdown = true) {
    if (markdown) {
      section.innerHTML = md.render(text);
      for (const link of section.querySelectorAll("a[href]")) link.href = linkUrl(link.getAttribute("href"), source);
      for (const image of section.querySelectorAll("img")) image.src = new URL(image.getAttribute("src"), source);
      for (const heading of section.querySelectorAll("h1,h2,h3,h4,h5,h6")) {
        const slug = heading.textContent.trim().toLowerCase().replace(/[^\p{L}\p{N}\s_-]/gu, "").replace(/\s+/g, "-");
        let id = "md-" + slug;
        for (let i = 1; document.getElementById(id); i++) id = "md-" + slug + "-" + i;
        heading.id = id;
      }
    } else {
      const pre = document.createElement("pre");
      pre.textContent = text;
      section.replaceChildren(pre);
    }
    numberRows();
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
    section.textContent = "";
    section.setAttribute("aria-busy", "false");
    const label = document.createElement("label");
    label.className = "file-load";
    label.textContent = message || t("Open a Markdown or text file", "Открыть Markdown или текстовый файл");
    const input = document.createElement("input");
    input.type = "file";
    input.addEventListener("change", async () => {
      const file = input.files[0];
      if (!file) return;
      document.title = file.name + " · LMX";
      show(await file.text(), htmlDir, file.lastModified, /\.md$/i.test(file.name));
    });
    label.append(input);
    section.append(label);
  }

  async function load() {
    if (!known && !requested) return filePicker();
    const source = known
      ? new URL(entries[key][1] + "." + lang + ".md", site)
      : new URL(requested, htmlDir);
    if (!known && !source.href.startsWith(htmlDir.href)) throw new Error("Document outside html/");
    const response = await fetch(source, {cache: "no-cache"});
    if (!response.ok) throw new Error("HTTP " + response.status);
    if (!known) document.title = decodeURIComponent(source.pathname.split("/").pop()) + " · LMX";
    show(await response.text(), source, response.headers.get("last-modified"), /\.md$/i.test(source.pathname));
  }
  load().catch(error => filePicker(t("Could not load the document. Open a local file", "Не удалось загрузить документ. Откройте локальный файл") + " (" + error.message + ")"));
})();
