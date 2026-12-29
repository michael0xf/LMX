import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { runInNewContext } from 'node:vm';
import * as highlighting from '../highlight.mjs';
import * as cHighlighting from '../../../html/c-highlight.mjs';
import * as codeLanguages from '../../../html/code-languages.mjs';
import * as sourceLinks from '../../../html/source-links.mjs';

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

test('viewport measurement follows the sole upper panel without requiring a footer', () => {
  let height = 68;
  const header = { getBoundingClientRect: () => ({ height }) };
  const styles = new Map();
  const observed = [], listeners = new Map();
  let changed;
  const api = runInNewContext(
    between(navigationSource, 'let readerViewportBars;', 'window.addEventListener("DOMContentLoaded"')
      + '\n({ fitReaderViewportBars });',
    {
      document: {
        querySelector(selector) {
          assert.equal(selector, '.toolbar-row');
          return header;
        },
        documentElement: { clientWidth: 1248, style: {
          getPropertyValue: name => styles.get(name) || '',
          setProperty: (name, value) => styles.set(name, value),
        } },
      },
      window: { innerWidth: 1280, requestAnimationFrame: callback => callback(),
        addEventListener: (name, callback) => listeners.set(name, callback),
        visualViewport: { addEventListener() {} } },
      ResizeObserver: class {
        constructor(callback) { changed = callback; }
        observe(node) { observed.push(node); }
      },
    },
  );
  api.fitReaderViewportBars();
  assert.deepEqual(observed, [header]);
  assert.equal(styles.get('--reader-header-height'), '68px');
  assert.equal(styles.get('--reader-scrollbar-width'), '32px');
  assert.equal(styles.has('--reader-footer-height'), false);
  height = 104.5;
  changed();
  assert.equal(styles.get('--reader-header-height'), '105px');
  height = 70;
  listeners.get('resize')();
  assert.equal(styles.get('--reader-header-height'), '70px');
  api.fitReaderViewportBars();
  assert.deepEqual(observed, [header], 'Repeated navigation reuses the same header observer');
});

test('raw Select All accepts a browser-trimmed final newline but not an unselected source suffix', () => {
  for (const [suffix, inside, expected] of [
    ['', true, true], ['\n', true, true], ['\r\n\n', true, true],
    ['return value;\n', true, false], [' \n', true, false], ['\n', false, false],
  ]) {
    const end = {};
    const pre = { textContent: 'first\r\nlast\r\n\n', childNodes: [{}], contains: node => inside && node === end };
    const ancestor = { nodeType: Node.ELEMENT_NODE, closest: () => null };
    const range = { commonAncestorContainer: ancestor, endContainer: end, endOffset: 4,
      compareBoundaryPoints: () => -1 };
    const section = { dataset: { rawSource: 'true' }, querySelector: () => pre };
    let copied = null, prevented = false;
    const copy = runInNewContext(
      between(readerSource, '  function copySourceSelection(', '  async function numberRows(')
        + '\ncopySourceSelection;',
      { Node, section, Range: { START_TO_START: 0, END_TO_END: 2 },
        document: { activeElement: null, createRange: () => ({ selectNodeContents() {},
          setStart(node, offset) { assert.equal(node, end); assert.equal(offset, 4); },
          setEnd(node, offset) { assert.equal(node, pre); assert.equal(offset, 1); },
          toString: () => suffix }) },
        window: { getSelection: () => ({ rangeCount: 1, isCollapsed: false, getRangeAt: () => range }) } },
    );
    copy({ clipboardData: { setData(type, text) { assert.equal(type, 'text/plain'); copied = text; } },
      preventDefault() { prevented = true; } });
    assert.equal(prevented, expected, JSON.stringify({ suffix, inside }));
    assert.equal(copied, expected ? pre.textContent : null);
  }
});

test('current-page self return repeats the arrival query without hijacking other link navigation', () => {
  const arrival = 'https://example.test/LMX/html/read.html?doc=example.md&find=needle&arrival=kept#heading';
  for (const override of [{}, {sameHash:true}, {ctrlKey:true}, {metaKey:true}, {shiftKey:true},
    {altKey:true}, {button:1}, {defaultPrevented:true}, {target:'_blank'}, {download:true},
    {currentLink:false}, {href:arrival.replace('example.md', 'another.md')},
    {href:arrival.replace('example.test', 'outside.test')}, {href:arrival.replace('needle', '')}]) {
    const location = {href:override.sameHash ? arrival : arrival.replace('#heading', '#page-5-line-18')};
    const operations = [], input = {value:'a later query'};
    const link = {href:override.href || arrival, target:override.target || '',
      hasAttribute(name) {return name === 'download' && !!override.download;}};
    const restore = runInNewContext(
      between(navigationSource, '  const restoreCurrentArrival =', '\n  document.addEventListener("click", restoreCurrentArrival);')
        + '\nrestoreCurrentArrival;',
      {URL, location, input, scrollHashTimer:123,
        window:{clearTimeout(timer) {assert.equal(timer,123);operations.push('clear');}},
        history:{state:{preserved:true},pushState(state, unused, href) {
          assert.equal(state.preserved,true);assert.equal(href,arrival);operations.push('push');location.href=href;
        }},
        resetSearch() {operations.push('reset');},
        openHashPage(find) {assert.equal(find,true);operations.push('find');}},
    );
    let prevented = false;
    restore({button:0, ...override,
      target:{closest() {return override.currentLink === false ? null : link;}},
      preventDefault() {prevented=true;}});
    const accepted = Object.keys(override).length === 0 || !!override.sameHash;
    assert.equal(prevented,accepted,JSON.stringify(override));
    assert.deepEqual(operations,accepted ? (override.sameHash ? ['clear','reset','find'] : ['clear','push','reset','find']) : []);
    assert.equal(input.value,accepted ? 'needle' : 'a later query');
  }
});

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

  get children() {
    return this.childNodes.filter(node => node.nodeType === Node.ELEMENT_NODE);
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

  prepend(...items) {
    const fragment = new DomNode(Node.DOCUMENT_FRAGMENT_NODE, '#document-fragment');
    fragment.append(...items);
    let index = 0;
    for (const node of [...fragment.childNodes]) {
      node.detach();
      node.parentNode = this;
      this.childNodes.splice(index++, 0, node);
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

  getAttribute(name) {
    return this.attributes[name] ?? null;
  }

  // The DOM's toggleAttribute: without `force` it flips the attribute; with `force` it adds (true) or removes (false) it.
  toggleAttribute(name, force) {
    const present = Object.prototype.hasOwnProperty.call(this.attributes, name);
    if (present && (force === undefined || !force)) {
      delete this.attributes[name];
      return false;
    }
    if (!present && (force === undefined || force)) {
      this.setAttribute(name, '');
      return true;
    }
    return present;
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
    return selector.split(',').some(part => {
      part = part.trim();
      if (part.startsWith('.')) return this.classList.contains(part.slice(1));
      return this.tagName === part.toUpperCase();
    });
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
    createTreeWalker(root, whatToShow = 0xFFFFFFFF) {
      const nodes = [];
      const visit = parent => {
        for (const node of parent.childNodes) {
          if (whatToShow & (1 << (node.nodeType - 1))) nodes.push(node);
          visit(node);
        }
      };
      visit(root);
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
  const githubRows = [document.createElement('span')];
  document.querySelectorAll = selector => {
    if (selector === '.github-source-row') return githubRows;
    throw new Error(`Unexpected document selector: ${selector}`);
  };
  document.querySelector = (selector) => {
    if (selector === 'main') return main;
    if (selector === 'meta[name="robots"]') return robots;
    throw new Error(`Unexpected document selector: ${selector}`);
  };
  let frames = 0;
  let navigationCalls = 0;
  const navigationGithubSources = [];
  const api = runInNewContext(
    between(readerSource, '  const sourceExtensions =', '  let patternDocuments =')
      + between(readerSource, '  function sourceLanguage(', '  function projectText(')
      + between(readerSource, '  function codeLanguage(', '  async function load(')
      + '\n({ codeLanguage, sourceLine, numberRows, show, filePicker });',
    {
      document, section, Node, known: false,
      htmlDir: new URL('https://example.test/LMX/html/'),
      lang: 'en', time: document.createElement('time'), t: en => en,
      updateSearchMetadata() {},
      renderNavigationAncestors() {},
      startNavigation(root) {
        assert.equal(root, main); navigationCalls++;
        navigationGithubSources.push(section.dataset.githubSourceUrl);
      },
      loadHighlighting: () => Promise.resolve(highlighting),
      loadCHighlighting: () => Promise.resolve(cHighlighting),
      loadCodeLanguages: () => Promise.resolve(codeLanguages),
      loadSourceLinks: () => Promise.resolve(sourceLinks),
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
  return { ...api, document, section, pre, githubRows, navigationGithubSources,
    frames: () => frames, navigationCalls: () => navigationCalls };
}

function element(document, name, ...children) {
  const node = document.createElement(name);
  node.append(...children);
  return node;
}

function tableRow(document, cellTag, ...contents) {
  return element(document, 'tr', ...contents.map(content => element(document, cellTag, content)));
}

function assertNumberedRow(row, number, id = `line-${number}`) {
  assert.ok(row.classList.contains('line-row'));
  assert.equal(row.id, id);
  assert.equal(Number(row.dataset.line), number);
  assert.deepEqual([...row.classList].filter(name => name.startsWith('line-row-color-')),
    [`line-row-color-${number % 6}`]);
  const gutters = row.querySelectorAll('.line-number')
    .filter(gutter => gutter.closest('.line-row') === row);
  assert.equal(gutters.length, 1);
  assert.equal(gutters[0].getAttribute('aria-hidden'), 'true');
  assert.equal(Number(gutters[0].dataset.line), number);
  assert.equal(gutters[0].textContent, '');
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

test('DOM adapter: unknown languages retain terminal green without invented tokens or row colors', async () => {
  const text = 'return: c.f(42)\r\n\t<script>literal</script>\r\n';
  for (const [language, normalized] of [
    ['unknownLanguage', 'unknownlanguage'], ['lm1', 'lm1'],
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

test('DOM adapter: other supported languages share Prism role classes and retain exact text', async () => {
  const text = 'return f(42, "<script>😀</script>")\r\n';
  for (const language of ['py', 'Python', '.py', 'js', 'javascript', 'ts', 'csharp', 'cs', 'java', 'go', 'rust']) {
    for (const fenced of [false, true]) {
      const fixture = readerFixture();
      const pre = fixture.pre(text, language, fenced);
      await fixture.numberRows();
      assert.equal(pre.textContent, text);
      assert.ok(pre.classList.contains('prism-highlight'));
      for (const value of ['c-highlight', 'lmx-highlight', 'terminal-source']) assert.equal(pre.classList.contains(value), false);
      assert.ok(pre.querySelector('.prism-token-number'));
      assert.ok(pre.querySelector('.prism-token-string'));
      assert.equal(pre.querySelector('script'), null);
      for (const row of pre.querySelectorAll('.line-row')) {
        assert.equal([...row.classList].some(name => name.startsWith('line-row-color-')), false);
      }
    }
  }
});

test('DOM adapter: C, C99 and C++ source share token classes and retain exact text', async () => {
  for (const language of ['c', '.C', 'h', '.H', 'C99', 'inc', 'inl', 'CPP', 'c++', 'cxx', 'cc', 'hpp', 'h++', 'hxx', 'hh']) {
    const fixture = readerFixture();
    const text = 'int f(char *restrict s) { return 42; } // 😀\r\n';
    const pre = fixture.pre(text, language, true);
    await fixture.numberRows();
    assert.equal(pre.textContent, text);
    assert.ok(pre.classList.contains('c-highlight'));
    assert.equal(pre.classList.contains('terminal-source'), false);
    assert.equal(pre.classList.contains('lmx-highlight'), false);
    for (const kind of ['type', 'function', 'keyword', 'number', 'comment']) {
      assert.ok(pre.querySelector('.c-token-' + kind), kind);
    }
    assert.equal(pre.querySelector('.line-number').textContent, '');
  }
});

test('DOM adapter: plain-text markers and untagged blocks keep exact terminal-green text', async () => {
  const text = 'return: c.f(42)\r\n\t<script>literal</script>\r\n';
  for (const language of ['', 'text', 'txt', '.TXT', 'plain', 'plaintext', 'text/plain', 'unparsed']) {
    for (const fenced of [false, true]) {
      const fixture = readerFixture();
      const pre = fixture.pre(text, language, fenced);
      await fixture.numberRows();
      assert.equal(pre.textContent, text);
      assert.equal(pre.classList.contains('lmx-highlight'), false);
      assert.equal(pre.classList.contains('terminal-source'), true);
      assert.equal(pre.querySelector('.lmx-token'), null);
      assert.equal([...pre.querySelector('.line-row').classList].some(name => name.startsWith('line-row-color-')), false);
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

test('DOM adapter: table rows keep one original table and share the six-color prose sequence', async () => {
  const fixture = readerFixture();
  const { document, section } = fixture;
  const before = element(document, 'p', 'Before the table.');
  const after = element(document, 'p', 'After the table.');
  const caption = element(document, 'caption', 'Original caption');
  const columns = element(document, 'colgroup', element(document, 'col'), element(document, 'col'));
  columns.children[0].setAttribute('span', '1');
  const heading = tableRow(document, 'th', 'Name', 'Description');
  heading.children[0].setAttribute('scope', 'col');
  const bodyRows = Array.from({ length: 5 }, (_, i) => tableRow(document, 'td', `item-${i}`, `detail-${i}`));
  bodyRows[1].id = 'existing-row-anchor';
  bodyRows[1].className = 'original-row';
  const link = element(document, 'a', 'SDL_sqrt');
  link.setAttribute('href', 'read.html?doc=help.md&lang=ru#method-sqrt');
  bodyRows[0].children[1].append(' ', link);
  const foot = tableRow(document, 'td', 'Total', '5');
  const head = element(document, 'thead', heading);
  const body = element(document, 'tbody', ...bodyRows);
  const footer = element(document, 'tfoot', foot);
  const table = element(document, 'table', caption, columns, head, body, footer);
  table.id = 'original-table';
  table.setAttribute('aria-label', 'Arguments');
  section.append(before, table, after);

  const originalText = section.textContent;
  const rows = [heading, ...bodyRows, foot];
  const originalCells = rows.map(row => [...row.children]);
  const contents = originalCells.flat().map(cell => [cell, [...cell.childNodes]]);
  await fixture.numberRows();

  assert.deepEqual(section.querySelectorAll('table'), [table]);
  assert.equal(table.id, 'original-table');
  assert.equal(table.getAttribute('aria-label'), 'Arguments');
  assert.equal(table.parentElement.tagName, 'DIV');
  assert.ok(table.parentElement.classList.contains('table-scroll'));
  assert.deepEqual(section.querySelectorAll('.table-scroll'), [table.parentElement]);
  assert.deepEqual(table.children, [caption, columns, head, body, footer]);
  assert.equal(columns.children[0].getAttribute('span'), '1');
  assert.equal(heading.children[0].getAttribute('scope'), 'col');
  assert.deepEqual(table.querySelectorAll('tr'), rows);
  rows.forEach((row, index) => {
    assert.deepEqual(row.children, originalCells[index]);
    assertNumberedRow(row, index + 3, row === bodyRows[1] ? 'existing-row-anchor' : `line-${index + 3}`);
    assert.equal(row.querySelector('.line-number').parentElement, row.children[0]);
  });
  assert.ok(bodyRows[1].classList.contains('original-row'));
  for (const [cell, nodes] of contents) {
    const content = cell.children.find(node => node.classList.contains('line-content'));
    assert.equal(content.tagName, 'DIV');
    assert.deepEqual(content.childNodes, nodes);
  }
  assert.deepEqual(section.querySelectorAll('.line-row'), [before.querySelector('.line-row'), caption, ...rows, after.querySelector('.line-row')]);
  assertNumberedRow(before.querySelector('.line-row'), 1);
  assertNumberedRow(caption, 2);
  assertNumberedRow(after.querySelector('.line-row'), 10);
  assert.equal(link.closest('td'), bodyRows[0].children[1]);
  assert.equal(link.getAttribute('href'), 'read.html?doc=help.md&lang=ru#method-sqrt');
  assert.equal(section.textContent, originalText);
  const search = navigationFixture(document, section);
  const captions = [...search.matches('Original caption')];
  assert.equal(captions.length, 1);
  assert.equal(captions[0].line.content.parentElement, caption);
  assert.equal(search.makeRange(captions[0]).toString(), 'Original caption');
});

test('DOM adapter: table numbering preserves rowspan, colspan and the original cells', async () => {
  const fixture = readerFixture();
  const { document, section } = fixture;
  const group = element(document, 'th', 'Coordinates');
  group.setAttribute('colspan', '2');
  group.setAttribute('scope', 'colgroup');
  const fixed = element(document, 'th', 'Units');
  fixed.setAttribute('rowspan', '2');
  const headRows = [element(document, 'tr', group, fixed), tableRow(document, 'th', 'x', 'y')];
  const shared = element(document, 'td', 'Shared label');
  shared.setAttribute('rowspan', '2');
  const bodyRows = [
    element(document, 'tr', shared, element(document, 'td', '10'), element(document, 'td', 'px')),
    tableRow(document, 'td', '20', 'px'),
  ];
  const summary = element(document, 'td', 'Summary');
  summary.setAttribute('colspan', '3');
  const foot = element(document, 'tr', summary);
  const table = element(document, 'table', element(document, 'thead', ...headRows),
    element(document, 'tbody', ...bodyRows), element(document, 'tfoot', foot));
  section.append(table);
  const rows = [...headRows, ...bodyRows, foot];
  const originalCells = rows.map(row => [...row.children]);
  const originalText = table.textContent;

  await fixture.numberRows();

  assert.deepEqual(section.querySelectorAll('table'), [table]);
  assert.deepEqual(table.querySelectorAll('td,th'), originalCells.flat());
  rows.forEach((row, index) => {
    assert.deepEqual(row.children, originalCells[index], 'The gutter must not introduce another table cell');
    assertNumberedRow(row, index + 1);
  });
  assert.equal(group.getAttribute('colspan'), '2');
  assert.equal(group.getAttribute('scope'), 'colgroup');
  assert.equal(fixed.getAttribute('rowspan'), '2');
  assert.equal(shared.getAttribute('rowspan'), '2');
  assert.equal(summary.getAttribute('colspan'), '3');
  assert.equal(table.textContent, originalText);
});

test('DOM adapter: nested table rows are numbered once in document order without numbering cell prose', async () => {
  const fixture = readerFixture();
  const { document, section } = fixture;
  const innerRows = [tableRow(document, 'th', 'Inner heading'), tableRow(document, 'td', 'Inner value')];
  const inner = element(document, 'table', element(document, 'tbody', ...innerRows));
  const heading = element(document, 'h3', 'Cell heading');
  const paragraph = element(document, 'p', 'Cell paragraph');
  const item = element(document, 'li', 'Cell list item');
  const first = element(document, 'tr', element(document, 'td', heading, paragraph,
    element(document, 'ul', item), inner), element(document, 'td', 'Outer value'));
  const last = tableRow(document, 'td', 'Last outer row', 'End');
  const outer = element(document, 'table', element(document, 'tbody', first, last));
  const after = element(document, 'p', 'After both tables.');
  section.append(outer, after);
  const originalText = section.textContent;

  await fixture.numberRows();

  assert.deepEqual(section.querySelectorAll('table'), [outer, inner]);
  assert.deepEqual(section.querySelectorAll('.table-scroll'), [outer.parentElement, inner.parentElement]);
  assert.equal(inner.parentElement.closest('table'), outer);
  const expected = [first, ...innerRows, last, after.querySelector('.line-row')];
  assert.deepEqual(section.querySelectorAll('.line-row'), expected);
  expected.forEach((row, index) => assertNumberedRow(row, index + 1));
  assert.equal(new Set(expected.map(row => row.id)).size, expected.length);
  assert.equal(first.closest('table'), outer);
  assert.equal(last.closest('table'), outer);
  innerRows.forEach(row => assert.equal(row.closest('table'), inner));
  for (const prose of [heading, paragraph, item]) assert.equal(prose.querySelector('.line-row'), null);
  assert.equal(section.textContent, originalText);
});

test('DOM adapter: source blocks inside table cells retain highlighting, source text and global line numbers', async () => {
  const fixture = readerFixture();
  const { document, section } = fixture;
  const lmxText = 'root:\r\n\treturn: c.f(42) # note\r\n';
  const cText = 'const char *s = "<script>literal</script>";\n\treturn 0;\n';
  const lmx = fixture.pre(lmxText, 'LM2', true);
  const c = fixture.pre(cText, 'c', true);
  const first = element(document, 'tr', element(document, 'td', lmx), element(document, 'td', c));
  const last = tableRow(document, 'td', 'After the code', 'Value');
  const table = element(document, 'table', element(document, 'tbody', first, last));
  const after = element(document, 'p', 'After the table.');
  section.append(table, after);
  const originalText = section.textContent;

  await fixture.numberRows();

  assert.deepEqual(section.querySelectorAll('table'), [table]);
  assert.deepEqual(table.querySelectorAll('tr'), [first, last]);
  assert.equal(lmx.closest('table'), table);
  assert.equal(c.closest('table'), table);
  assert.equal(lmx.textContent, lmxText);
  assert.equal(c.textContent, cText);
  assert.ok(lmx.classList.contains('lmx-highlight'));
  assert.ok(lmx.querySelector('.lmx-token-head'));
  assert.ok(lmx.querySelector('.lmx-token-number'));
  assert.ok(lmx.querySelector('.lmx-token-comment'));
  assert.ok(c.classList.contains('c-highlight'));
  assert.ok(c.querySelector('.c-token-type'));
  assert.ok(c.querySelector('.c-token-string'));
  assert.equal(c.querySelector('.lmx-token'), null);
  assert.equal(section.querySelector('script'), null);
  const sourceRows = [...lmx.querySelectorAll('.line-row'), ...c.querySelectorAll('.line-row')];
  assert.deepEqual(section.querySelectorAll('.line-row'), [first, ...sourceRows, last, after.querySelector('.line-row')]);
  assert.deepEqual(sourceRows.map(row => Number(row.dataset.line)), [2, 3, 4, 5]);
  for (const row of sourceRows) {
    assert.equal([...row.classList].some(name => name.startsWith('line-row-color-')), false);
    assert.equal(row.querySelector('.line-number').textContent, '');
  }
  assertNumberedRow(first, 1);
  assertNumberedRow(last, 6);
  assertNumberedRow(after.querySelector('.line-row'), 7);
  assert.equal(section.textContent, originalText);
});

test('DOM adapter: local file selection determines the source language from file.name', async () => {
  for (const [name, language, mode] of [
    ['example.PY', 'py', 'prism-highlight'], ['example.cpp', 'cpp', 'c-highlight'],
    ['example.c++', 'c++', 'c-highlight'], ['example.hxx', 'hxx', 'c-highlight'],
    ['example.C', 'c', 'c-highlight'], ['example.H', 'h', 'c-highlight'],
    ['example.h.in', 'h', 'c-highlight'], ['example.h.generic', 'h', 'c-highlight'],
    ['example.inc', 'inc', 'c-highlight'], ['example.inl', 'inl', 'c-highlight'],
    ['example.LM2', 'lm2', 'lmx-highlight'], ['example.txt', 'txt', 'terminal-source'], ['README', '', 'terminal-source'],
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
    assert.equal(pre.classList.contains('c-highlight'), mode === 'c-highlight');
    assert.equal(pre.classList.contains('prism-highlight'), mode === 'prism-highlight');
    assert.equal(fixture.document.title, `${name} · LMX`);
    assert.equal(fixture.navigationCalls(), 1);
  }
});

test('DOM adapter: repository C-family and LMX sources supply the exact git URL before navigation', async () => {
  for (const suffix of ['c', 'h', 'cpp', 'c++', 'cc', 'cxx', 'hpp', 'h.in', 'h.generic', 'lmx', 'lm1', 'lm2', 'lm3']) {
    const fixture = readerFixture();
    const path = 'third_party/source.' + suffix;
    const source = new URL(path, 'https://example.test/LMX/');
    const github = 'https://github.com/michael0xf/LMX/blob/' + 'a'.repeat(40) + '/' + path;
    await fixture.show('value\r\n\r\nlast\r\n', source, null, false, null, null, path, github);
    assert.equal(fixture.section.dataset.githubSourceUrl, github, suffix);
    assert.deepEqual(fixture.navigationGithubSources, [github]);
    assert.equal(fixture.section.textContent, 'value\r\n\r\nlast\r\n');
    for (const row of fixture.githubRows) row.hidden = false;
    fixture.filePicker();
    assert.equal(fixture.section.dataset.githubSourceUrl, undefined);
    assert.ok(fixture.githubRows.every(row => row.hidden));
  }
});

test('DOM adapter: unknown local files and other source languages never invent a git target', async () => {
  const fixture = readerFixture();
  const source = new URL('https://example.test/LMX/local.c');
  await fixture.show('int x;\n', source, null, false);
  assert.equal(fixture.section.dataset.githubSourceUrl, undefined);
  await fixture.show('print(42)\n', new URL('other.py', source), null, false, null, null, 'other.py', 'https://github.com/michael0xf/LMX/blob/main/other.py');
  assert.equal(fixture.section.dataset.githubSourceUrl, undefined);
});

test('reader URLs preserve project source paths and line anchors through the reader', () => {
  const site = new URL('https://example.test/LMX/');
  const htmlDir = new URL('html/', site);
  const api = runInNewContext(
    between(readerSource, '  const sourceExtensions =', '  let patternDocuments =')
      + between(readerSource, '  function documentUrl(', '  function operatorPath(')
      + between(readerSource, '  function sourceLanguage(', '  const searchDescriptions =')
      + '\n({ documentUrl, projectText, textReaderUrl });',
    { site, htmlDir, URL, sourceLinks, address: new URL('read.html', htmlDir) },
  );
  for (const [path, documentParameter] of [
    ['example.py', 'example.py'],
    ['docs/example.py', 'docs/example.py'],
    ['docs/spec/example.CPP', 'docs/spec/example.CPP'],
    ['html/example.py', 'html/example.py'],
    ['lmx-dev/anyfile.js', 'lmx-dev/anyfile.js'],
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
  for (const path of ['third_party/example.c', 'third_party/example.h.in', 'third_party/example.h.generic', 'third_party/example.inc']) {
    assert.equal(api.documentUrl(path).href, new URL(path, site).href);
    assert.equal(api.projectText(new URL(path, site)), true);
  }
  assert.equal(api.projectText(new URL('third_party/arbitrary.in', site)), false);
  for (const source of [
    new URL('https://outside.test/LMX/example.py'),
    new URL('https://example.test/elsewhere/example.py'),
    new URL('future.unknownlanguage', site),
  ]) assert.equal(api.projectText(source), false);
});

test('back navigation uses history for ordinary clicks and retains a usable direct-entry link', () => {
  const htmlDir = new URL('https://example.test/LMX/html/');
  const indexUrl = new URL('index.html?lang=ru', htmlDir);
  let wentBack = 0;
  const history = { length: 2, back() { wentBack++; } };
  const api = runInNewContext(
    between(readerSource, '  function legacyCatalogDestination(', '  for (const link of document.querySelectorAll(".back-link"))')
      + '\n({ backDestination, followBack });',
    { URL, htmlDir, indexUrl, history },
  );
  const referrer = 'https://example.test/LMX/html/operators.html?lang=ru#math';
  assert.equal(api.backDestination(referrer).href, referrer);
  for (const invalid of ['', 'not a URL', 'javascript:alert(1)', 'data:text/html,test']) {
    assert.equal(api.backDestination(invalid).href, indexUrl.href);
  }
  assert.equal(api.backDestination('https://example.test/LMX/html/catalog.html?lang=en#language').href,
    'https://example.test/LMX/html/index.html?lang=en#language');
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
  const indexUrl = new URL('index.html?lang=' + lang, htmlDir);
  let fetched;
  let shown;
  const api = runInNewContext(
    between(readerSource, '  const sourceExtensions =', '  let patternDocuments =')
      + between(readerSource, '  function legacyCatalogDestination(', '  function backDestination(')
      + between(readerSource, '  function documentUrl(', '  function operatorPath(')
      + between(readerSource, '  function methodHelpPath(', '  const searchDescriptions =')
      + between(readerSource, '  function linkUrl(', '  let sourceLinks')
      + between(readerSource, '  async function load(', '  load().catch(')
      + '\n({ methodHelpPath, methodHelpSource, methodHelpReaderUrl, linkUrl, load });',
    {
      URL, site, htmlDir, indexUrl, methodHelpDir, lang, requested, known: false, key: requested,
      page: 'reader', address: new URL('read.html', htmlDir), sourceLinks,
      loadNavigationTrail: async () => {},
      loadSourceLinks: () => Promise.resolve(sourceLinks),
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
  let sourceReplacements = 0;
  const replaceChildren = pre.replaceChildren.bind(pre);
  pre.replaceChildren = (...children) => { sourceReplacements++; replaceChildren(...children); };
  await fixture.numberRows();
  assert.equal(pre.textContent, text);
  assert.equal(pre.querySelectorAll('.line-row').length, 1001);
  assert.equal(pre.querySelectorAll('.line-row').at(-1).id, 'line-1001');
  assert.equal(fixture.frames(), 1);
  assert.equal(sourceReplacements, 1, 'Source rows are committed once after detached batches');
});

test('DOM adapter: large C chunks preserve all source text and physical anchors', async () => {
  const fixture = readerFixture();
  const text = ('// ' + 'x'.repeat(1020) + '\r\n').repeat(1002);
  const pre = fixture.pre(text, 'c');
  await fixture.numberRows();
  assert.equal(pre.textContent, text);
  assert.equal(pre.querySelectorAll('.source-chunk').length, 2);
  const rows = pre.querySelectorAll('.line-row');
  assert.equal(rows.length, 1002);
  assert.equal(rows[1000].id, 'line-1001');
  assert.equal(rows[1001].querySelector('.line-content').textContent, '// ' + 'x'.repeat(1020) + '\r\n');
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
  const api = navigationFixture(document, root);
  return { ...api, results: query => [...api.matches(query)]
    .map(match => [match.line.content.index, api.makeRange(match).toString()]) };
}

function navigationFixture(document, root) {
  const normalization = navigationSource.match(/^\s*const normalize = .*;$/m)?.[0];
  assert.ok(normalization, 'Navigation normalization changed');
  const api = runInNewContext(
    normalization + '\nlet lastMatch = null; const toolbarOffset = () => 40;\n'
      // closedDetailsForNode is declared in the same function as rangeTop, before it: the cut must carry it too
      + between(navigationSource, '  const rawSourceRows =', '  const lineRowsForPage =')
      + between(navigationSource, '  const textLines =', '  const centerTarget =')
      + between(navigationSource, '  const findFirst =', '  const runFind =')
      + `\n({ matches, makeRange, findFirst, findLast, findAfterLast, findBeforeLast, findFromViewport,
        remember(match) { lastMatch = { content: match.line.content, key: match.line.key, start: match.start, end: match.end }; }
      });`,
    { root, document, Node, NodeFilter: { SHOW_ELEMENT: 1, SHOW_TEXT: 4 } },
  );
  return api;
}

test('DOM adapter: table search stays within a cell and visits nested cell text only once', async () => {
  const fixture = readerFixture();
  const { document, section } = fixture;
  const link = element(document, 'a', 'SDL_sqrt');
  link.setAttribute('href', '#method-sqrt');
  const call = element(document, 'td', 'call ', element(document, 'code', link, '(', element(document, 'span', 'x'), ')'));
  const innerCell = element(document, 'td', 'unique needle');
  const inner = element(document, 'table', element(document, 'tbody', element(document, 'tr', innerCell)));
  const table = element(document, 'table', element(document, 'tbody',
    element(document, 'tr', call, element(document, 'td', 'cross'), element(document, 'td', 'cell')),
    element(document, 'tr', element(document, 'td', 'Outer text ', inner, ' after'))));
  section.append(table);
  const originalText = section.textContent;
  await fixture.numberRows();
  const search = navigationFixture(document, section);

  const calls = [...search.matches('call SDL_sqrt(x)')];
  assert.equal(calls.length, 1);
  assert.equal(calls[0].line.content.parentElement, call);
  assert.equal(search.makeRange(calls[0]).toString(), 'call SDL_sqrt(x)');
  assert.deepEqual([...search.matches('crosscell')], []);
  const nested = [...search.matches('unique needle')];
  assert.equal(nested.length, 1);
  assert.equal(nested[0].line.content.parentElement, innerCell);
  assert.equal(search.makeRange(nested[0]).toString(), 'unique needle');
  assert.equal(call.querySelector('a'), link);
  assert.equal(link.getAttribute('href'), '#method-sqrt');
  assert.equal(section.textContent, originalText);
});

test('DOM adapter: nested table search does not join outer text across populated or empty tables', async () => {
  for (const nestedText of ['inside', '']) {
    const fixture = readerFixture();
    const { document, section } = fixture;
    const innerCell = element(document, 'td', nestedText);
    const inner = element(document, 'table', element(document, 'tbody', element(document, 'tr', innerCell)));
    const outerCell = element(document, 'td', 'alpha', inner, 'omega');
    section.append(element(document, 'table', element(document, 'tbody', element(document, 'tr', outerCell))));
    await fixture.numberRows();
    const search = navigationFixture(document, section);

    assert.deepEqual([...search.matches('alphaomega')], []);
    for (const query of ['alpha', 'omega', ...(nestedText ? [nestedText] : [])]) {
      const matches = [...search.matches(query)];
      assert.equal(matches.length, 1);
      assert.equal(search.makeRange(matches[0]).toString(), query);
    }
  }
});

test('DOM adapter: repeated search around a nested table follows document order in both directions', async () => {
  const fixture = readerFixture();
  const { document, section } = fixture;
  const innerCell = element(document, 'td', 'inside repeat');
  const inner = element(document, 'table', element(document, 'tbody', element(document, 'tr', innerCell)));
  const outerCell = element(document, 'td', 'alpha repeat', inner, 'omega repeat');
  const expectedChunks = [outerCell.childNodes[0], innerCell.childNodes[0], outerCell.childNodes[2]];
  section.append(element(document, 'table', element(document, 'tbody', element(document, 'tr', outerCell))));
  await fixture.numberRows();
  const search = navigationFixture(document, section);
  const matches = [...search.matches('repeat')];

  assert.equal(matches.length, 3);
  assert.deepEqual(matches.map(match => match.line.nodes[0].node), expectedChunks);
  assert.deepEqual(matches.map(match => search.makeRange(match).toString()), ['repeat', 'repeat', 'repeat']);
  assert.equal(matches[0].line.content, matches[2].line.content);
  assert.equal(matches[0].start, matches[2].start, 'Outer chunks deliberately have equal match offsets');
  for (let index = 0; index < matches.length; index++) {
    search.remember(matches[index]);
    const next = search.findAfterLast('repeat');
    const previous = search.findBeforeLast('repeat');
    assert.equal(next.line.nodes[0].node, expectedChunks[(index + 1) % matches.length]);
    assert.equal(previous.line.nodes[0].node, expectedChunks[(index + matches.length - 1) % matches.length]);
    assert.equal(search.makeRange(next).toString(), 'repeat');
    assert.equal(search.makeRange(previous).toString(), 'repeat');
  }
});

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
