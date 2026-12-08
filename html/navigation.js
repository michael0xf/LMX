/*! LMX | (c) 2026 Mikhail Kravchenko | https://michael0xf.github.io/LMX/ | MIT License */
// Search, selection and navigation adapted from LastContact/index.html.
function startNavigation(root) {
  const form = document.querySelector("[data-find-form]");
  const input = form.querySelector("input");
  const prevPageButton = form.querySelector("[data-prev-page]");
  const halfPageUpButton = form.querySelector("[data-half-page-up]");
  const findUpButton = form.querySelector("[data-find-up]");
  const halfPageDownButton = form.querySelector("[data-half-page-down]");
  const nextPageButton = form.querySelector("[data-next-page]");
  const pages = [root.querySelector(".doc-page")];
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
  };

  const textLines = () => {
    const lines = [];
    const boundaries = ".line-content,.line-number,br,hr,div,p,li,ul,ol,blockquote,pre,table,tr,td,th,caption,h1,h2,h3,h4,h5,h6";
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
    const toolbarHeight = toolbarOffset();
    const usableHeight = Math.max(1, viewportHeight() - toolbarHeight);
    const targetViewportCenter = toolbarHeight + usableHeight / 2;
    const targetCenter = rect.top + rect.height / 2;
    const top = Math.max(0, window.scrollY + targetCenter - targetViewportCenter);
    scrollToTop(top, behavior);
  };

  const selectRange = (range, target = range) => {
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
    selectRange(range, lineRowForNode(content) || range);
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
    return makeRange(match).getBoundingClientRect().top;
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
    let currentRow = rows[0];

    for (const row of rows) {
      const rowTop = window.scrollY + row.getBoundingClientRect().top;
      if (rowTop <= marker) {
        currentRow = row;
      } else {
        break;
      }
    }
    return Number(currentRow.dataset.line);
  };

  const syncHashToCurrentPage = () => {
    if (!pages.length) return;
    const page = pages[currentPageIndex()];
    replacePageHash(page, currentLineNumber(page));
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

  window.addEventListener("scroll", () => {
    window.clearTimeout(scrollHashTimer);
    scrollHashTimer = window.setTimeout(syncHashToCurrentPage, 120);
  });

  const scrollToHashTarget = () => {
    const target = locationFromHash();
    if (!target) {
      let id;
      try { id = decodeURIComponent(location.hash.slice(1)); } catch { return; }
      const anchor = document.getElementById("md-" + id) || document.getElementById(id);
      if (anchor) scrollToTop(pageTop(anchor), "auto");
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

  const openHashPage = () => {
    scrollToHashTarget();
    window.requestAnimationFrame(() => {
      window.requestAnimationFrame(scrollToHashTarget);
    });
  };

  window.addEventListener("hashchange", openHashPage);

  openHashPage();
}
