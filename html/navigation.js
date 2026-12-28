/*! LMX | (c) 2026 Mikhail Kravchenko | https://michael0xf.github.io/LMX/ | MIT License */
// Search, selection and navigation adapted from LastContact/index.html.
let readerViewportBars;
function fitReaderViewportBars() {
  if (readerViewportBars) return readerViewportBars.update();
  const header = document.querySelector(".toolbar-row");
  if (!header) return;
  let pending = false;
  const update = () => {
    const style = document.documentElement.style;
    const values = {
      "--reader-scrollbar-width": Math.max(0, window.innerWidth - document.documentElement.clientWidth),
      "--reader-header-height": Math.ceil(header.getBoundingClientRect().height),
    };
    for (const [name, value] of Object.entries(values)) {
      const text = value + "px";
      if (style.getPropertyValue(name) !== text) style.setProperty(name, text);
    }
  };
  const schedule = () => {
    if (pending) return;
    pending = true;
    window.requestAnimationFrame(() => { pending = false; update(); });
  };
  const observer = typeof ResizeObserver === "function" ? new ResizeObserver(schedule) : null;
  observer?.observe(header);
  window.addEventListener("resize", schedule);
  window.visualViewport?.addEventListener("resize", schedule);
  readerViewportBars = { update, observer };
  update();
}
window.addEventListener("DOMContentLoaded", fitReaderViewportBars, { once: true });

function startNavigation(root) {
  fitReaderViewportBars();
  const form = document.querySelector("[data-find-form]");
  const input = form.querySelector("input");
  const prevPageButton = form.querySelector("[data-prev-page]");
  const halfPageUpButton = form.querySelector("[data-half-page-up]");
  const findUpButton = form.querySelector("[data-find-up]");
  const halfPageDownButton = form.querySelector("[data-half-page-down]");
  const nextPageButton = form.querySelector("[data-next-page]");
  const pages = [root.querySelector(".doc-page")];
  const updateGithubSourceLinks = (lineNumber = null) => {
    let url = null;
    try {
      const value = pages[0]?.dataset.githubSourceUrl;
      if (value) {
        const candidate = new URL(value);
        if (candidate.origin === "https://github.com"
            && candidate.pathname.startsWith("/michael0xf/LMX/blob/")) url = candidate;
      }
    } catch {}
    if (url && Number.isInteger(lineNumber) && lineNumber > 0) url.hash = "L" + lineNumber;
    else if (url && !/^#L[1-9]\d*(?:-L?[1-9]\d*)?$/.test(url.hash)) url.hash = "L1";
    for (const link of document.querySelectorAll(".github-source-link")) {
      const row = link.closest(".github-source-row");
      if (url) {
        link.href = url.href;
        link.title = document.documentElement.lang === "ru"
          ? "Открыть эту строку на GitHub" : "Open this line on GitHub";
      } else link.removeAttribute("href");
      if (row) row.hidden = !url;
    }
  };
  updateGithubSourceLinks();
  fitReaderViewportBars();
  const searchNotice = document.createElement("div");
  searchNotice.className = "search-notice";
  searchNotice.setAttribute("role", "status");
  searchNotice.setAttribute("aria-live", "polite");
  searchNotice.hidden = true;
  form.after(searchNotice);
  let lastQuery = "";
  let lastMatch = null;
  let scrollHashTimer = 0;
  let searchNoticeTimer = 0;

  const normalize = (value) => value.toLowerCase();
  const toolbarOffset = () => Math.ceil(document.querySelector(".toolbar-row").getBoundingClientRect().height) + 4;
  const viewportHeight = () => Math.floor(window.visualViewport?.height || document.documentElement.clientHeight || window.innerHeight);
  const screenPageHeight = () => Math.max(1, viewportHeight());
  const screenPageNumber = () => Math.floor(window.scrollY / screenPageHeight()) + 1;
  const screenPageTop = (pageNumber) => Math.max(0, (pageNumber - 1) * screenPageHeight());
  const scrollToTop = (top, behavior = "smooth") => {
    try {
      window.scrollTo({ top, behavior });
    } catch (_) {
      window.scrollTo(0, top);
    }
  };

  const pageTop = (page) => {
    const pageRect = page.getBoundingClientRect();
    return Math.max(0, window.scrollY + pageRect.top - toolbarOffset());
  };

  const pageForNode = (node) => {
    const element = node.nodeType === Node.ELEMENT_NODE ? node : node.parentElement;
    return element?.closest(".doc-page") || null;
  };

  const lineRowForNode = (node) => {
    const element = node.nodeType === Node.ELEMENT_NODE ? node : node.parentElement;
    return element?.closest(".line-row[data-line]") || null;
  };

  const rawSourceRows = new WeakMap();
  const closedDetailsForNode = (node) => {
    const element = node?.closest ? node : node?.parentElement;
    let hidden = null;
    for (let details = element?.closest("details"); details; details = details.parentElement?.closest("details")) {
      const summary = Array.from(details.children).find(child => child.tagName === "SUMMARY");
      // A closed disclosure still displays its own summary. The outermost
      // closed ancestor supplies the visible position for a hidden match.
      if (!details.open && !summary?.contains(element)) hidden = details;
    }
    return hidden;
  };

  const revealDetailsForNode = (node) => {
    let details;
    while ((details = closedDetailsForNode(node))) details.open = true;
  };

  const lineRowsForPage = (page) => {
    if (!page) return [];
    if (page.dataset.rawSource === "true") {
      const pre = page.firstElementChild;
      const cached = rawSourceRows.get(pre);
      if (cached) return cached;
      const rows = Array.from(page.querySelectorAll(".line-row[data-line]"));
      rawSourceRows.set(pre, rows);
      return rows;
    }
    return Array.from(page.querySelectorAll(".line-row[data-line]"));
  };

  const closestLineRow = (page, requestedLine) => {
    if (page?.dataset.rawSource === "true" && Number.isInteger(requestedLine)) {
      const exact = document.getElementById("line-" + requestedLine);
      if (exact && page.contains(exact)) return exact;
    }
    const rows = lineRowsForPage(page);
    if (!rows.length) return null;
    if (!Number.isInteger(requestedLine) || requestedLine < 1) return rows[0];

    return rows.reduce((closest, row) => {
      const closestNumber = Number(closest.dataset.line);
      const rowNumber = Number(row.dataset.line);
      const closestDistance = Math.abs(closestNumber - requestedLine);
      const rowDistance = Math.abs(rowNumber - requestedLine);
      return rowDistance < closestDistance ? row : closest;
    });
  };

  const lineNumberForNode = (node) => {
    const row = lineRowForNode(node);
    return row ? Number(row.dataset.line) : null;
  };

  const locationFromHash = () => {
    const query = location.hash.slice(1);
    const pageMatch = /(?:^|-)page-(\d+)(?=-|$)/.exec(query);
    const lineMatch = /(?:^|-)line-(\d+)(?=-|$)/.exec(query);
    if (!pageMatch && !lineMatch) return null;
    return {
      pageNumber: pageMatch ? Number(pageMatch[1]) : null,
      lineNumber: lineMatch ? Number(lineMatch[1]) : null
    };
  };

  const replacePageHash = (page, lineNumber = null) => {
    const pageNumber = screenPageNumber();
    const parts = [`page-${pageNumber}`];
    if (Number.isInteger(lineNumber) && lineNumber > 0) parts.push(`line-${lineNumber}`);
    const url = new URL(location.href);
    url.hash = parts.join("-");
    if (url.href !== location.href) history.replaceState(history.state, "", url.href);
    updateGithubSourceLinks(lineNumber);
  };

  const textLines = () => {
    const lines = [];
    const boundaries = ".line-content,.line-number,br,hr,div,p,li,ul,ol,blockquote,pre,table,tr,td,th,caption,details,summary,h1,h2,h3,h4,h5,h6";
    let content = null;
    let block = null;
    let nodes = [];
    let parts = [];
    let length = 0;
    const flush = () => {
      if (!nodes.length) return;
      const text = parts.join("");
      const folded = normalize(text);
      let starts = null;
      let ends = null;
      if (folded.length !== text.length) {
        // Unicode lowercasing can expand a character (İ becomes i + dot).
        // Match in the folded text, but select the original UTF-16 positions.
        starts = [];
        ends = [];
        let offset = 0;
        for (const character of text) {
          const lower = normalize(character);
          for (let i = 0; i < lower.length; i++) {
            starts.push(offset + (lower.length === character.length ? i : 0));
            ends.push(offset + (lower.length === character.length ? i + 1 : character.length));
          }
          offset += character.length;
        }
      }
      lines.push({ content, key: nodes[0].node, nodes, folded, starts, ends });
      nodes = [];
      parts = [];
      length = 0;
      content = null;
      block = null;
    };
    const walker = document.createTreeWalker(root, NodeFilter.SHOW_ELEMENT | NodeFilter.SHOW_TEXT);
    let node;
    while ((node = walker.nextNode())) {
      if (node.nodeType === Node.ELEMENT_NODE) {
        // Empty blocks also separate text on their two sides.
        if (node.matches(boundaries)) flush();
        continue;
      }
      const owner = node.parentElement.closest(".line-content");
      if (!owner || node.parentElement.closest(".line-number")) {
        flush();
        continue;
      }
      const scope = node.parentElement.closest(boundaries);
      if (content !== owner || block !== scope) flush();
      // Spaces between coloured spans belong to the searchable source too.
      if (!node.nodeValue.length) continue;
      content = owner;
      block = scope;
      nodes.push({ node, start: length, end: length + node.nodeValue.length });
      parts.push(node.nodeValue);
      length += node.nodeValue.length;
    }
    flush();
    return lines;
  };

  const makeRange = ({ line, start, end }) => {
    const position = (offset) => {
      const part = line.nodes.find(({ end }) => offset <= end) || line.nodes.at(-1);
      return [part.node, offset - part.start];
    };
    const first = position(line.starts ? line.starts[start] : start);
    const last = position(line.ends ? line.ends[end - 1] : end);
    const range = document.createRange();
    range.setStart(...first);
    range.setEnd(...last);
    return range;
  };

  const lineMatches = function* (line, needle, start = 0) {
    while ((start = line.folded.indexOf(needle, start)) !== -1) {
      yield { line, start, end: start + needle.length };
      start += needle.length;
    }
  };

  const matches = function* (query) {
    const needle = normalize(query);
    for (const line of textLines()) yield* lineMatches(line, needle);
  };

  const centerTarget = (target, behavior = "auto") => {
    const rect = target.getBoundingClientRect();
    // A find hit can be beyond the visible columns of an unwrapped listing.
    const listing = target.startContainer?.parentElement?.closest("pre[data-source-code]");
    if (listing && listing.scrollWidth > listing.clientWidth) {
      const left = listing.getBoundingClientRect().left;
      if (rect.left < left || rect.right > left + listing.clientWidth)
        listing.scrollLeft += rect.left - left - Math.max(0, (listing.clientWidth - rect.width) / 2);
    }
    const toolbarHeight = toolbarOffset();
    const usableHeight = Math.max(1, viewportHeight() - toolbarHeight);
    const targetViewportCenter = toolbarHeight + usableHeight / 2;
    const targetCenter = rect.top + rect.height / 2;
    const top = Math.max(0, window.scrollY + targetCenter - targetViewportCenter);
    scrollToTop(top, behavior);
  };

  const selectRange = (range, target = range) => {
    revealDetailsForNode(range.startContainer);
    revealDetailsForNode(range.endContainer);
    const selection = window.getSelection();
    selection.removeAllRanges();
    selection.addRange(range);
    centerTarget(target);
    window.requestAnimationFrame(() => centerTarget(target));
  };

  const hideSearchNotice = () => {
    window.clearTimeout(searchNoticeTimer);
    searchNotice.hidden = true;
  };

  const showSearchNotice = (query) => {
    window.clearTimeout(searchNoticeTimer);
    searchNotice.textContent = `"${query}" not found`;
    searchNotice.hidden = false;
    searchNoticeTimer = window.setTimeout(hideSearchNotice, 3000);
  };

  const selectMatch = (query, match) => {
    const range = makeRange(match);
    const content = match.line.content;
    lastMatch = {
      query: normalize(query),
      content,
      key: match.line.key,
      start: match.start,
      end: match.end
    };
    replacePageHash(pageForNode(content), lineNumberForNode(content));
    selectRange(range);
    return true;
  };

  const findFirst = (query) => {
    for (const match of matches(query)) return match;
    return false;
  };

  const findLast = (query) => {
    let last = null;
    for (const match of matches(query)) last = match;
    return last;
  };

  const rangeTop = (match) => {
    const range = makeRange(match);
    const details = closedDetailsForNode(range.startContainer);
    const summary = details && Array.from(details.children).find(child => child.tagName === "SUMMARY");
    return (summary || details || range).getBoundingClientRect().top;
  };

  const findFromViewport = (query, direction) => {
    const viewportTop = toolbarOffset() + 2;
    let first = null;
    let previous = null;
    let last = null;

    for (const match of matches(query)) {
      const top = rangeTop(match);
      if (!first) first = match;
      last = match;

      if (direction === "down" && top >= viewportTop) {
        return match;
      }
      if (direction === "up") {
        if (top < viewportTop) {
          previous = match;
        } else if (previous) {
          return previous;
        }
      }
    }
    return direction === "down" ? first : (previous || last);
  };

  const findAfterLast = (query) => {
    const needle = normalize(query);
    let afterLast = false;

    for (const line of textLines()) {
      let start = 0;
      if (!afterLast) {
        if (!lastMatch || line.key !== lastMatch.key) continue;
        afterLast = true;
        start = lastMatch.end;
      }
      for (const match of lineMatches(line, needle, start)) return match;
    }
    return afterLast ? findFirst(query) : findFromViewport(query, "down");
  };

  const findBeforeLast = (query) => {
    let previous = null;

    for (const match of matches(query)) {
      if (lastMatch && match.line.key === lastMatch.key && match.start >= lastMatch.start) {
        return previous || findLast(query);
      }
      previous = match;
    }
    return lastMatch ? previous : findFromViewport(query, "up");
  };

  const runFind = (direction) => {
    const query = input.value.trim();
    if (!query) return;
    const normalizedQuery = normalize(query);
    const sameQuery = normalizedQuery === lastQuery && lastMatch && lastMatch.query === normalizedQuery;
    const match = sameQuery
      ? (direction === "down" ? findAfterLast(query) : findBeforeLast(query))
      : findFromViewport(query, direction);

    input.blur();
    lastQuery = normalizedQuery;
    if (match) {
      hideSearchNotice();
      selectMatch(query, match);
    } else {
      lastMatch = null;
      showSearchNotice(query);
    }
  };

  const resetSearch = () => {
    lastQuery = "";
    lastMatch = null;
    hideSearchNotice();
  };

  const currentPageIndex = () => {
    if (!pages.length) return 0;
    const marker = window.scrollY + toolbarOffset() + 6;
    let currentIndex = 0;

    for (let index = 0; index < pages.length; index++) {
      const rect = pages[index].getBoundingClientRect();
      const top = window.scrollY + rect.top;
      if (top <= marker) {
        currentIndex = index;
      } else {
        break;
      }
    }
    return currentIndex;
  };

  const currentLineNumber = (page) => {
    const rows = lineRowsForPage(page);
    if (!rows.length) return null;
    const marker = window.scrollY + toolbarOffset() + 6;
    if (page.dataset.rawSource === "true") {
      // A raw source is one ordered sequence of rows. Markdown can contain
      // nested tables, so its existing document-order traversal stays separate.
      let low = 0;
      let high = rows.length;
      while (low < high) {
        const middle = Math.floor((low + high) / 2);
        if (window.scrollY + rows[middle].getBoundingClientRect().top <= marker) low = middle + 1;
        else high = middle;
      }
      return Number(rows[Math.max(0, low - 1)].dataset.line);
    }
    let currentRow = null;

    for (const row of rows) {
      if (closedDetailsForNode(row)) continue;
      if (!currentRow) currentRow = row;
      const rowTop = window.scrollY + row.getBoundingClientRect().top;
      if (rowTop <= marker) {
        currentRow = row;
      } else {
        break;
      }
    }
    return currentRow ? Number(currentRow.dataset.line) : null;
  };

  const syncHashToCurrentPage = () => {
    if (!pages.length) return;
    const page = pages[currentPageIndex()];
    replacePageHash(page, currentLineNumber(page));
  };

  window.captureReaderPosition = () => {
    window.clearTimeout(scrollHashTimer);
    syncHashToCurrentPage();
    return location.hash;
  };

  const scrollToPageIndex = (
    index,
    behavior = "smooth",
    shouldResetSearch = true,
    requestedLine = null
  ) => {
    if (!pages.length) return;
    const safeIndex = Math.min(Math.max(index, 0), pages.length - 1);
    const page = pages[safeIndex];
    const lineRow = Number.isInteger(requestedLine)
      ? closestLineRow(page, requestedLine)
      : null;
    const destination = lineRow || page;
    revealDetailsForNode(destination);
    const actualLine = lineRow
      ? Number(lineRow.dataset.line)
      : Number(closestLineRow(page, null)?.dataset.line) || null;
    scrollToTop(pageTop(destination), behavior);
    replacePageHash(page, actualLine);
    if (shouldResetSearch) resetSearch();
  };

  const maxScrollTop = () => {
    const documentHeight = Math.max(document.documentElement.scrollHeight, document.body.scrollHeight);
    return Math.max(0, documentHeight - viewportHeight());
  };

  const pageStep = () => Math.max(1, viewportHeight() - toolbarOffset());
  const screenStep = () => pageStep() * 2 / 3;

  const scrollByScreenStep = (direction) => {
    const nextTop = window.scrollY + direction * screenStep();
    const clampedTop = Math.min(Math.max(nextTop, 0), maxScrollTop());
    scrollToTop(clampedTop);
    resetSearch();
  };

  const scrollByPageStep = (direction) => {
    const nextTop = window.scrollY + direction * pageStep();
    const clampedTop = Math.min(Math.max(nextTop, 0), maxScrollTop());
    scrollToTop(clampedTop);
    resetSearch();
  };

  form.addEventListener("submit", (event) => {
    event.preventDefault();
    runFind("down");
  });

  input.addEventListener("input", resetSearch);
  findUpButton.addEventListener("click", () => runFind("up"));
  prevPageButton.addEventListener("click", () => scrollByPageStep(-1));
  halfPageUpButton.addEventListener("click", () => scrollByScreenStep(-1));
  halfPageDownButton.addEventListener("click", () => scrollByScreenStep(1));
  nextPageButton.addEventListener("click", () => scrollByPageStep(1));

  const scheduleHashSync = () => {
    window.clearTimeout(scrollHashTimer);
    scrollHashTimer = window.setTimeout(syncHashToCurrentPage, 120);
  };
  window.addEventListener("scroll", scheduleHashSync);
  // toggle does not bubble. Capture it so copying the address after a manual
  // close records a visible row even when that close causes no scroll event.
  root.addEventListener("toggle", event => {
    if (event.target?.tagName === "DETAILS") scheduleHashSync();
  }, true);

  const scrollToHashTarget = () => {
    const target = locationFromHash();
    if (!target) {
      let id;
      try { id = decodeURIComponent(location.hash.slice(1)); } catch { return; }
      const anchor = document.getElementById("md-" + id) || document.getElementById(id);
      if (anchor) {
        revealDetailsForNode(anchor);
        scrollToTop(pageTop(anchor), "auto");
      }
      return;
    }
    if (target.lineNumber) {
      const exact = document.getElementById("line-" + target.lineNumber);
      const lineRow = exact?.classList.contains("line-row") && root.contains(exact)
        ? exact : root.querySelector(`.line-row[data-line="${target.lineNumber}"]`);
      const linePage = lineRow?.closest(".doc-page");
      const linePageIndex = linePage ? pages.indexOf(linePage) : -1;
      if (linePageIndex >= 0) {
        scrollToPageIndex(linePageIndex, "auto", false, target.lineNumber);
        return;
      }
    }
    if (target.pageNumber) {
      scrollToTop(screenPageTop(Number(target.pageNumber)), "auto");
    }
  };

  const openHashPage = (findOnArrival = false) => {
    scrollToHashTarget();
    window.requestAnimationFrame(() => {
      window.requestAnimationFrame(() => {
        scrollToHashTarget();
        if (findOnArrival) runFind("down");
      });
    });
  };

  const restoreCurrentArrival = event => {
    if (event.defaultPrevented || event.button !== 0 || event.ctrlKey || event.metaKey
        || event.shiftKey || event.altKey) return;
    const link = event.target.closest?.(".navigation-current-link[href]");
    if (!link || link.hasAttribute("download") || (link.target && link.target !== "_self")) return;
    const destination = new URL(link.href, location.href);
    const current = new URL(location.href);
    const query = destination.searchParams.get("find") || "";
    if (!query.trim() || destination.origin !== current.origin || destination.pathname !== current.pathname
        || destination.search !== current.search) return;
    // A same-document anchor does not repeat startup find. Restore the original
    // query from its arrival anchor instead of advancing to the next match.
    event.preventDefault();
    window.clearTimeout(scrollHashTimer);
    if (destination.href !== current.href) history.pushState(history.state, "", destination.href);
    input.value = query;
    resetSearch();
    openHashPage(true);
  };
  document.addEventListener("click", restoreCurrentArrival);
  window.addEventListener("hashchange", () => openHashPage());
  for (const link of document.querySelectorAll(".github-source-link")) {
    const currentSourceLine = () => updateGithubSourceLinks(currentLineNumber(pages[currentPageIndex()]));
    // Include keyboard activation and clicks before the debounced scroll update.
    link.addEventListener("pointerdown", currentSourceLine);
    link.addEventListener("click", currentSourceLine);
  }

  // A site-wide result carries its literal query and the closest source anchor.
  // Start below that anchor, after both layout passes, using the normal find UI.
  const initialQuery = new URL(location.href).searchParams.get("find") || "";
  if (initialQuery) input.value = initialQuery;
  openHashPage(Boolean(initialQuery.trim()));
  return { restorePosition(hash) {
    window.clearTimeout(scrollHashTimer);
    const url = new URL(location.href);
    url.hash = hash;
    history.replaceState(history.state, "", url.href);
    scrollToHashTarget();
  } };
}
