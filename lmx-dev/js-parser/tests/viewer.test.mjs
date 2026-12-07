import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { runInNewContext } from 'node:vm';
import * as highlighting from '../highlight.mjs';

// DOM-adapter regression: exercise the actual viewer functions without browser
// dependencies. Layout, native clipboard and browser selection remain separate
// integration checks; the adapter checks source text and Range endpoints.
const readerSource = readFileSync(new URL('../../../html/reader.js', import.meta.url), 'utf8');
const navigationSource = readFileSync(new URL('../../../html/navigation.js', import.meta.url), 'utf8');
const Node = { ELEMENT_NODE: 1, TEXT_NODE: 3, COMMENT_NODE: 8, DOCUMENT_FRAGMENT_NODE: 11 };

function between(source, first, next) {
  const start = source.indexOf(first);
  const end = source.indexOf(next, start + first.length);
  assert.ok(start >= 0 && end > start, `Viewer function boundaries changed: ${first}`);
  return source.slice(start, end);
}

class DomNode {
  constructor(type, name = '', value = '') {
    this.nodeType = type;
    this.nodeName = name;
    this.tagName = type === Node.ELEMENT_NODE ? name : undefined;
    this.nodeValue = type === Node.TEXT_NODE || type === Node.COMMENT_NODE ? value : null;
    this.childNodes = [];
    this.parentNode = null;
    this.className = '';
    this.dataset = {};
    this.attributes = {};
    this.listeners = new Map();
  }

  get parentElement() {
    return this.parentNode?.nodeType === Node.ELEMENT_NODE ? this.parentNode : null;
  }

  get classList() {
    const node = this;
    const values = () => node.className.split(/\s+/).filter(Boolean);
    return {
      [Symbol.iterator]() { return values()[Symbol.iterator](); },
      contains(value) { return values().includes(value); },
      toggle(value, force) {
        const classes = new Set(values());
        const present = force === undefined ? !classes.has(value) : force;
        if (present) classes.add(value);
        else classes.delete(value);
        node.className = [...classes].join(' ');
        return present;
      },
    };
  }

  get textContent() {
    if (this.nodeValue !== null) return this.nodeValue;
    return this.childNodes.filter(node => node.nodeType !== Node.COMMENT_NODE)
      .map(node => node.textContent).join('');
  }

  set textContent(value) {
    if (this.nodeValue !== null) this.nodeValue = String(value);
    else this.replaceChildren(...(value === '' ? [] : [String(value)]));
  }

  detach() {
    if (this.parentNode) {
      const siblings = this.parentNode.childNodes;
      siblings.splice(siblings.indexOf(this), 1);
      this.parentNode = null;
    }
  }

  append(...items) {
    for (const item of items) {
      const node = typeof item === 'string' ? new DomNode(Node.TEXT_NODE, '#text', item) : item;
      if (node.nodeType === Node.DOCUMENT_FRAGMENT_NODE) this.append(...[...node.childNodes]);
      else {
        node.detach();
        node.parentNode = this;
        this.childNodes.push(node);
      }
    }
  }

  replaceChildren(...items) {
    for (const node of this.childNodes) node.parentNode = null;
    this.childNodes = [];
    this.append(...items);
  }

  before(node) {
    const parent = this.parentNode;
    node.detach();
    node.parentNode = parent;
    parent.childNodes.splice(parent.childNodes.indexOf(this), 0, node);
  }

  replaceWith(node) {
    this.before(node);
    this.detach();
  }

  setAttribute(name, value) {
    this.attributes[name] = String(value);
  }

  addEventListener(type, callback) {
    const listeners = this.listeners.get(type) || [];
    listeners.push(callback);
    this.listeners.set(type, listeners);
  }

  async fire(type) {
    for (const callback of this.listeners.get(type) || []) await callback({ type, target: this });
  }

  matches(selector) {
    if (this.nodeType !== Node.ELEMENT_NODE) return false;
    if (selector.startsWith('.')) return this.classList.contains(selector.slice(1));
    return this.tagName === selector.toUpperCase();
  }

  querySelectorAll(selector) {
    const choices = selector.split(',').map(item => item.trim());
    const found = [];
    const visit = (node) => {
      for (const child of node.childNodes) {
        if (choices.some(choice => child.matches(choice))) found.push(child);
        visit(child);
      }
    };
    visit(this);
    return found;
  }

  querySelector(selector) {
    return this.querySelectorAll(selector)[0] || null;
  }

  closest(selector) {
    for (let node = this; node; node = node.parentElement) {
      if (node.matches(selector)) return node;
    }
    return null;
  }
}

function textNodes(root) {
  const nodes = [];
  for (const child of root.childNodes) {
    if (child.nodeType === Node.TEXT_NODE) nodes.push(child);
    else nodes.push(...textNodes(child));
  }
  return nodes;
}

function documentAdapter() {
  return {
    createElement: name => new DomNode(Node.ELEMENT_NODE, name.toUpperCase()),
    createDocumentFragment: () => new DomNode(Node.DOCUMENT_FRAGMENT_NODE, '#document-fragment'),
    createComment: value => new DomNode(Node.COMMENT_NODE, '#comment', value),
    createTreeWalker(root) {
      const nodes = textNodes(root);
      let index = 0;
      return { nextNode: () => nodes[index++] || null };
    },
    createRange() {
      let first;
      let last;
      const check = (node, offset) => {
        assert.equal(node.nodeType, Node.TEXT_NODE);
        assert.ok(Number.isInteger(offset) && offset >= 0 && offset <= node.nodeValue.length);
        return { node, offset };
      };
      return {
        setStart(node, offset) { first = check(node, offset); },
        setEnd(node, offset) { last = check(node, offset); },
        toString() {
          const content = first.node.parentElement.closest('.line-content');
          assert.equal(last.node.parentElement.closest('.line-content'), content);
          const nodes = textNodes(content);
          const offset = point => nodes.slice(0, nodes.indexOf(point.node))
            .reduce((sum, node) => sum + node.nodeValue.length, point.offset);
          return content.textContent.slice(offset(first), offset(last));
        },
        getBoundingClientRect() {
          return { top: first.node.parentElement.closest('.line-row').top };
        },
      };
    },
  };
}

function readerFixture() {
  const document = documentAdapter();
  const section = document.createElement('section');
  const main = document.createElement('main');
  main.append(section);
  const robots = document.createElement('meta');
  document.querySelector = (selector) => {
    if (selector === 'main') return main;
    if (selector === 'meta[name="robots"]') return robots;
    throw new Error(`Unexpected document selector: ${selector}`);
  };
  let frames = 0;
  let navigationCalls = 0;
  const api = runInNewContext(
    between(readerSource, '  const sourceExtensions =', '  let patternDocuments =')
      + between(readerSource, '  function codeLanguage(', '  async function load(')
      + '\n({ codeLanguage, sourceLine, numberRows, show, filePicker });',
    {
      document, section, Node,
      htmlDir: new URL('https://example.test/LMX/html/'),
      lang: 'en', time: document.createElement('time'), t: en => en,
      updateSearchMetadata() {},
      startNavigation(root) { assert.equal(root, main); navigationCalls++; },
      loadHighlighting: () => Promise.resolve(highlighting),
      window: { requestAnimationFrame(callback) { frames++; queueMicrotask(callback); } },
    },
  );
  const pre = (text, language, fenced = false) => {
    const element = document.createElement('pre');
    if (fenced) {
      const code = document.createElement('code');
      if (language) code.className = `extra language-${language}`;
      code.textContent = text;
      element.append(code);
    } else {
      if (language) element.dataset.language = language;
      element.textContent = text;
    }
    section.append(element);
    return element;
  };
  return { ...api, document, section, pre, frames: () => frames, navigationCalls: () => navigationCalls };
}

test('DOM adapter: sourceLine preserves a token crossing CRLF, CR, LF and Unicode', () => {
  const fixture = readerFixture();
  const pieces = ['"one\r\n', '\ttwo\r', '\n', '😀 <script>&</script>"'];
  const text = pieces.join('');
  const spans = [{ start: 0, end: text.length, kind: 'string' }];
  const cursor = { index: 0 };
  let start = 0;
  const rendered = fixture.document.createDocumentFragment();
  for (const piece of pieces) {
    const fragment = fixture.sourceLine(text, start, start + piece.length, spans, cursor);
    assert.equal(fragment.textContent, piece);
    assert.equal(fragment.childNodes[0].className, 'lmx-token lmx-token-string');
    rendered.append(fragment);
    start += piece.length;
  }
  assert.equal(rendered.textContent, text);
  assert.equal(rendered.querySelector('script'), null);
});

test('DOM adapter: numbered source keeps separators, tabs, blank lines and final newline exactly', async () => {
  for (const newline of ['\n', '\r\n', '\r']) {
    for (const final of ['', newline]) {
      const fixture = readerFixture();
      const written = ['Root:', '\ttext: "<script>alert(1)</script> 😀"', '', '\tvalue: 42'];
      const expected = written.map((line, i) => line + (i < written.length - 1 ? newline : final));
      const text = expected.join('');
      const pre = fixture.pre(text, 'lm2');
      await fixture.numberRows();
      assert.equal(pre.textContent, text);
      assert.equal(fixture.section.textContent, text);
      const rows = pre.querySelectorAll('.line-row');
      assert.deepEqual(rows.map(row => row.querySelector('.line-content').textContent), expected);
      rows.forEach((row, index) => {
        assert.equal(row.id, `line-${index + 1}`);
        assert.equal(Number(row.dataset.line), index + 1);
        assert.equal(row.querySelector('.line-number').textContent, '');
        assert.equal(Number(row.querySelector('.line-number').dataset.line), index + 1);
      });
      assert.equal(pre.querySelector('script'), null);
      assert.ok(pre.querySelector('.lmx-token-string'));
    }
  }
  for (const [text, count] of [['', 1], ['\n', 1], ['\r\n\r\n', 2], ['\t\r\n\t', 2]]) {
    const fixture = readerFixture();
    const pre = fixture.pre(text, 'lmx');
    await fixture.numberRows();
    assert.equal(pre.textContent, text);
    assert.equal(pre.querySelectorAll('.line-row').length, count);
  }
});

test('DOM adapter: source and fenced LMX language tags survive row rendering case-insensitively', async () => {
  for (const [language, normalized] of [
    ['LMX', 'lmx'], ['Lm2', 'lm2'], ['lM3', 'lm3'], ['.LMX', 'lmx'], ['.LM2', 'lm2'], ['.lm3', 'lm3'],
  ]) {
    for (const fenced of [false, true]) {
      const fixture = readerFixture();
      const pre = fixture.pre('root:\n    return: c.f(42) # note\n', language, fenced);
      assert.equal(fixture.codeLanguage(pre), normalized);
      await fixture.numberRows();
      assert.equal(pre.dataset.language, normalized);
      assert.ok(pre.classList.contains('lmx-highlight'));
      assert.equal(pre.classList.contains('terminal-source'), false);
      assert.ok(pre.querySelector('.lmx-token-head'));
      assert.ok(pre.querySelector('.lmx-token-number'));
      assert.ok(pre.querySelector('.lmx-token-comment'));
      assert.equal(pre.querySelector('code'), null);
      for (const row of pre.querySelectorAll('.line-row')) {
        assert.equal([...row.classList].some(name => name.startsWith('line-row-color-')), false);
      }
    }
  }
});

test('DOM adapter: explicit foreign languages use one terminal class without LMX tokens or row colors', async () => {
  const text = 'return: c.f(42)\r\n\t<script>literal</script>\r\n';
  for (const [language, normalized] of [
    ['c', 'c'], ['py', 'py'], ['Python', 'python'], ['.py', 'py'], ['CPP', 'cpp'],
    ['js', 'js'], ['javascript', 'javascript'], ['unknownLanguage', 'unknownlanguage'], ['lm1', 'lm1'],
  ]) {
    for (const fenced of [false, true]) {
      const fixture = readerFixture();
      const pre = fixture.pre(text, language, fenced);
      await fixture.numberRows();
      assert.equal(pre.textContent, text);
      assert.equal(pre.dataset.language, normalized);
      assert.ok(pre.classList.contains('terminal-source'));
      assert.equal(pre.classList.contains('lmx-highlight'), false);
      assert.equal(pre.querySelector('.lmx-token'), null);
      assert.equal(pre.querySelector('code'), null);
      assert.equal(pre.querySelector('script'), null);
      for (const row of pre.querySelectorAll('.line-row')) {
        assert.equal([...row.classList].some(name => name.startsWith('line-row-color-')), false);
        assert.equal(row.querySelector('.line-number').textContent, '');
      }
    }
  }
});

test('DOM adapter: plain-text markers and untagged blocks keep ordinary rendering', async () => {
  const text = 'return: c.f(42)\r\n\t<script>literal</script>\r\n';
  for (const language of ['', 'text', 'txt', '.TXT', 'plain', 'plaintext', 'text/plain', 'unparsed']) {
    for (const fenced of [false, true]) {
      const fixture = readerFixture();
      const pre = fixture.pre(text, language, fenced);
      await fixture.numberRows();
      assert.equal(pre.textContent, text);
      assert.equal(pre.classList.contains('lmx-highlight'), false);
      assert.equal(pre.classList.contains('terminal-source'), false);
      assert.equal(pre.querySelector('.lmx-token'), null);
      assert.ok(pre.querySelector('.line-row').classList.contains('line-row-color-1'));
      assert.equal(pre.querySelector('script'), null);
    }
  }
  const fixture = readerFixture();
  const paragraph = fixture.document.createElement('p');
  paragraph.append('An ordinary ', 'paragraph.');
  fixture.section.append(paragraph);
  await fixture.numberRows();
  assert.equal(paragraph.textContent, 'An ordinary paragraph.');
  assert.ok(paragraph.querySelector('.line-row').classList.contains('line-row-color-1'));
});

test('DOM adapter: local file selection determines the source language from file.name', async () => {
  for (const [name, language, mode] of [
    ['example.PY', 'py', 'terminal-source'], ['example.cpp', 'cpp', 'terminal-source'],
    ['example.LM2', 'lm2', 'lmx-highlight'], ['example.txt', 'txt', null], ['README', '', null],
  ]) {
    const fixture = readerFixture();
    fixture.filePicker();
    const input = fixture.section.querySelector('input');
    assert.ok(input.accept.split(',').includes('.py'));
    const text = 'root:\n\ttext: "<script>😀</script>"\n';
    input.files = [{ name, text: async () => text }];
    await input.fire('change');
    const pre = fixture.section.querySelector('pre');
    assert.equal(pre.textContent, text);
    assert.equal(pre.dataset.language, language);
    assert.equal(pre.classList.contains('terminal-source'), mode === 'terminal-source');
    assert.equal(pre.classList.contains('lmx-highlight'), mode === 'lmx-highlight');
    assert.equal(fixture.document.title, `${name} · LMX`);
    assert.equal(fixture.navigationCalls(), 1);
  }
});

test('reader URLs preserve project source paths and line anchors through the reader', () => {
  const site = new URL('https://example.test/LMX/');
  const htmlDir = new URL('html/', site);
  const api = runInNewContext(
    between(readerSource, '  const sourceExtensions =', '  let patternDocuments =')
      + between(readerSource, '  function documentUrl(', '  function operatorPath(')
      + between(readerSource, '  function projectText(', '  const searchDescriptions =')
      + '\n({ documentUrl, projectText, textReaderUrl });',
    { site, htmlDir, URL },
  );
  for (const [path, documentParameter] of [
    ['example.py', '/LMX/example.py'],
    ['docs/example.py', 'docs/example.py'],
    ['docs/spec/example.CPP', 'docs/spec/example.CPP'],
    ['html/example.py', 'example.py'],
    ['lmx-dev/anyfile.js', '/LMX/lmx-dev/anyfile.js'],
  ]) {
    const source = new URL(path + '#L27-L31', site);
    assert.equal(api.projectText(source), true);
    const reader = api.textReaderUrl(source, 'ru');
    assert.equal(reader.pathname, '/LMX/html/read.html');
    assert.equal(reader.searchParams.get('doc'), documentParameter);
    assert.equal(reader.searchParams.get('lang'), 'ru');
    assert.equal(reader.hash, '#line-27');
    const restored = api.documentUrl(reader.searchParams.get('doc'));
    assert.equal(restored.origin, source.origin);
    assert.equal(restored.pathname, source.pathname);
  }
  const markdown = api.textReaderUrl(new URL('docs/spec/book.md#section', site), 'en');
  assert.equal(markdown.hash, '#section');
  assert.equal(api.documentUrl('../docs/example.py').href, new URL('docs/example.py', site).href);
  assert.equal(api.documentUrl(''), null);
  for (const source of [
    new URL('https://outside.test/LMX/example.py'),
    new URL('https://example.test/elsewhere/example.py'),
    new URL('future.unknownlanguage', site),
  ]) assert.equal(api.projectText(source), false);
});

test('back navigation uses history for ordinary clicks and retains a usable direct-entry link', () => {
  const catalogUrl = new URL('https://example.test/LMX/html/catalog.html?lang=ru');
  let wentBack = 0;
  const history = { length: 2, back() { wentBack++; } };
  const api = runInNewContext(
    between(readerSource, '  function backDestination(', '  for (const link of document.querySelectorAll(".back-link"))')
      + '\n({ backDestination, followBack });',
    { URL, catalogUrl, history },
  );
  const referrer = 'https://example.test/LMX/html/operators.html?lang=ru#math';
  assert.equal(api.backDestination(referrer).href, referrer);
  for (const invalid of ['', 'not a URL', 'javascript:alert(1)', 'data:text/html,test']) {
    assert.equal(api.backDestination(invalid).href, catalogUrl.href);
  }
  const click = overrides => ({ button: 0, preventDefault() { this.prevented = true; }, ...overrides });
  const normal = click();
  api.followBack(normal);
  assert.equal(wentBack, 1);
  assert.equal(normal.prevented, true);
  for (const override of [{ button: 1 }, { ctrlKey: true }, { metaKey: true }, { shiftKey: true }, { altKey: true }, { defaultPrevented: true }]) {
    const event = click(override);
    api.followBack(event);
    assert.equal(event.prevented, undefined);
  }
  assert.equal(wentBack, 1);
  history.length = 1;
  const direct = click();
  api.followBack(direct);
  assert.equal(direct.prevented, undefined);
  assert.equal(wentBack, 1);
});

function methodHelpFixture(lang, requested) {
  const site = new URL('https://example.test/LMX/');
  const htmlDir = new URL('html/', site);
  const methodHelpDir = new URL('docs/core_catalog/bindings/help/', site);
  let fetched;
  let shown;
  const api = runInNewContext(
    between(readerSource, '  const sourceExtensions =', '  let patternDocuments =')
      + between(readerSource, '  function documentUrl(', '  function operatorPath(')
      + between(readerSource, '  function methodHelpPath(', '  const searchDescriptions =')
      + between(readerSource, '  function linkUrl(', '  let highlighting;')
      + between(readerSource, '  async function load(', '  load().catch(')
      + '\n({ methodHelpPath, methodHelpSource, methodHelpReaderUrl, linkUrl, load });',
    {
      URL, site, htmlDir, methodHelpDir, lang, requested, known: false, key: requested,
      entries: {}, document: {}, patternsDir: new URL('docs/spec/patterns/', site),
      patternPath: () => null, operatorPath: () => null,
      fetch: async source => {
        fetched = source;
        return { ok: true, text: async () => '# translated reference', headers: { get: () => null } };
      },
      show: async (text, source) => { shown = { text, source }; },
    },
  );
  return { ...api, site, methodHelpDir, fetched: () => fetched, shown: () => shown };
}

test('method help resolves both legacy and translated URLs to the selected language', async () => {
  for (const lang of ['ru', 'en']) {
    for (const requested of [
      'docs/core_catalog/bindings/help/platform_extra_sdl3.md',
      'docs/core_catalog/bindings/help/platform_extra_sdl3.ru.md',
      '../docs/core_catalog/bindings/help/platform_extra_sdl3.md',
    ]) {
      const api = methodHelpFixture(lang, requested);
      await api.load();
      const suffix = lang === 'ru' ? '.ru.md' : '.md';
      assert.equal(api.fetched().pathname, '/LMX/docs/core_catalog/bindings/help/platform_extra_sdl3' + suffix);
      assert.equal(api.shown().source.href, api.fetched().href);
    }
  }
});

test('method help links and language switches keep method anchors and the English base filename', () => {
  const hash = '#method-capi_9cb12c8871cecc3c';
  for (const lang of ['ru', 'en']) {
    const api = methodHelpFixture(lang, 'docs/core_catalog/bindings/help/platform_extra_sdl3.md');
    const suffix = lang === 'ru' ? '.ru.md' : '.md';
    for (const original of ['platform_extra_sdl3.md', 'platform_extra_sdl3.ru.md']) {
      const target = new URL(original + hash, api.methodHelpDir);
      const routed = new URL(api.linkUrl(target.href, api.site));
      assert.equal(routed.searchParams.get('doc'), 'docs/core_catalog/bindings/help/platform_extra_sdl3' + suffix);
      assert.equal(routed.searchParams.get('lang'), lang);
      assert.equal(routed.hash, hash);
      const alternate = api.methodHelpReaderUrl('platform_extra_sdl3', lang, hash);
      assert.equal(alternate.href, routed.href);
    }
    for (const other of [
      new URL('https://outside.test/LMX/docs/core_catalog/bindings/help/platform_extra_sdl3.md'),
      new URL('docs/core_catalog/bindings/help-other/platform_extra_sdl3.md', api.site),
      new URL('docs/core_catalog/bindings/help/subdir/file.md', api.site),
      new URL('docs/core_catalog/bindings/help/index.json.gz', api.site),
    ]) assert.equal(api.methodHelpPath(other), null);
  }
});

test('DOM adapter: a large source keeps its text and line sequence across asynchronous batches', async () => {
  const fixture = readerFixture();
  const text = 'int: value 42\n'.repeat(1001);
  const pre = fixture.pre(text, 'lm3');
  await fixture.numberRows();
  assert.equal(pre.textContent, text);
  assert.equal(pre.querySelectorAll('.line-row').length, 1001);
  assert.equal(pre.querySelectorAll('.line-row').at(-1).id, 'line-1001');
  assert.equal(fixture.frames(), 1);
});

function searchFixture() {
  const document = documentAdapter();
  const root = document.createElement('main');
  const call = ['return', ':', ' ', 'c.SDL_sqrt', '(', 'x', ')', '\n'];
  const parts = [call, call, ['ПРИВЕТ', ' ', 'МИР', '\n'],
    ['İ', 'stanbul', ' ', '😀', 'İ', 'X', '\n'], ['cross'], ['line'], ['ΑΣ', ' ', 'İ']];
  parts.forEach((pieces, index) => {
    const row = document.createElement('span');
    row.className = 'line-row';
    row.top = index === 0 ? -50 : index * 90 + 10;
    const gutter = document.createElement('span');
    gutter.className = 'line-number';
    gutter.textContent = '123456789';
    const content = document.createElement('span');
    content.className = 'line-content';
    content.index = index;
    for (const piece of pieces) {
      if (!piece.trim()) content.append(piece);
      else {
        const token = document.createElement('span');
        token.className = 'lmx-token';
        token.textContent = piece;
        content.append(token);
      }
    }
    row.append(gutter, content);
    root.append(row);
  });
  const normalization = navigationSource.match(/^\s*const normalize = .*;$/m)?.[0];
  assert.ok(normalization, 'Navigation normalization changed');
  const api = runInNewContext(
    normalization + '\nlet lastMatch = null; const toolbarOffset = () => 40;\n'
      + between(navigationSource, '  const textLines =', '  const centerTarget =')
      + between(navigationSource, '  const findFirst =', '  const runFind =')
      + `\n({ matches, makeRange, findFirst, findLast, findAfterLast, findBeforeLast, findFromViewport,
        remember(match) { lastMatch = { content: match.line.content, start: match.start, end: match.end }; }
      });`,
    { root, document, NodeFilter: { SHOW_TEXT: 4 } },
  );
  return { ...api, results: query => [...api.matches(query)]
    .map(match => [match.line.content.index, api.makeRange(match).toString()]) };
}

test('DOM adapter: search spans token boundaries and whitespace, but excludes gutters and other lines', () => {
  const search = searchFixture();
  const query = 'return: c.SDL_sqrt(x)';
  assert.deepEqual(search.results(query), [[0, query], [1, query]]);
  assert.deepEqual(search.results('привет мир'), [[2, 'ПРИВЕТ МИР']]);
  assert.deepEqual(search.results('crossline'), []);
  assert.deepEqual(search.results('123456789'), []);
});

test('DOM adapter: Unicode case conversion maps matches back to original Range offsets', () => {
  const search = searchFixture();
  assert.deepEqual(search.results('i\u0307stanbul'), [[3, 'İstanbul']]);
  assert.deepEqual(search.results('😀i\u0307x'), [[3, '😀İX']]);
  assert.deepEqual(search.results('x'), [[0, 'x'], [1, 'x'], [3, 'X']]);
  assert.deepEqual(search.results('ας'), [[6, 'ΑΣ']]);
});

test('DOM adapter: search keeps viewport direction and next/previous wraparound', () => {
  const search = searchFixture();
  const query = 'return: c.SDL_sqrt(x)';
  assert.equal(search.findFromViewport(query, 'down').line.content.index, 1);
  assert.equal(search.findFromViewport(query, 'up').line.content.index, 0);
  search.remember(search.findFirst(query));
  assert.equal(search.findAfterLast(query).line.content.index, 1);
  assert.equal(search.findBeforeLast(query).line.content.index, 1);
  search.remember(search.findLast(query));
  assert.equal(search.findAfterLast(query).line.content.index, 0);
  assert.equal(search.findBeforeLast(query).line.content.index, 0);
});
