/*! LMX | (c) 2026 Mikhail Kravchenko | https://michael0xf.github.io/LMX/ | MIT License */
/** Portable navigation tuples with readable references, positions and captions. */
import {READING_NAVIGATION_TITLES} from './reading-navigation-titles.mjs?v=55';

export const COMPACT_CONTEXT_PREFIX = 'v2:';
const MAX_CONTEXT_LENGTH = 65536;
const BASE = 'https://navigation.invalid/';
const RESERVED = /[~;|!\u0000-\u001f\u007f]/;

// Built-in aliases are part of the URL format. Keep their exact captions stable.
// Reading aliases use the current generated document titles. A custom clicked
// label stays literal unless it exactly matches one of those titles.
const CAPTIONS = new Map(Object.entries({
  'project-documents.en':'Project documents LMX', 'project-documents.ru':'Документы проекта LMX',
  'language.en':'The LMX language', 'language.ru':'Язык LMX',
  'c-api.en':'Embeddable library API', 'c-api.ru':'API встраиваемой библиотеки',
  'tools.en':'LMX Tools', 'tools.ru':'LMX Tools',
  'calculator.en':'Calculator', 'calculator.ru':'Калькулятор',
  'player.en':'MP3 player', 'player.ru':'MP3-плеер',
  'keyboard.en':'Klava', 'keyboard.ru':'Клава',
  'notes.en':'Notepad with remote bulk editing', 'notes.ru':'Блокнот с удалённой массовой правкой',
  'archives.en':'ZIP archives', 'archives.ru':'Архивы ZIP',
  'processes.en':'Processes and terminals', 'processes.ru':'Процессы и терминалы',
  'paint.en':'LMX Paint', 'paint.ru':'LMX Paint',
  'db-navigator.en':'Database navigator', 'db-navigator.ru':'Навигатор по базам данных',
  'ssh.en':'SSH terminal', 'ssh.ru':'Терминал SSH',
  'ide.en':'LMX IDE', 'ide.ru':'LMX IDE',
  'lmx-math.en':'LMX Math', 'lmx-math.ru':'LMX Math',
  'chat.en':'Agent chat', 'chat.ru':'Чат с агентом',
  'commander.en':'LMX Commander', 'commander.ru':'LMX Commander',
  'agents.en':'API for agents', 'agents.ru':'API для агентов',
  'microservice.en':'Building a microservice', 'microservice.ru':'Создание микросервиса',
  'introduction.en':'Introduction', 'introduction.ru':'Введение',
  'operators.en':'Language operators', 'operators.ru':'Операторы языка',
  'patterns.en':'Design pattern comparisons', 'patterns.ru':'Сравнительные примеры шаблонов проектирования',
  'examples.en':'Source code examples', 'examples.ru':'Примеры исходного кода',
  'grammar.en':'Grammar', 'grammar.ru':'Грамматика',
  'semantics.en':'Semantics', 'semantics.ru':'Семантика',
  'guide.en':'Semantics through examples', 'guide.ru':'Семантика на примерах',
  'full-reference.en':'Full reference', 'full-reference.ru':'Полная справка',
  'argument-types.en':'Argument types and their implementation code',
  'argument-types.ru':'Типы аргументов и код их реализации',
  'geo-tessellation.en':'Tessellation', 'geo-tessellation.ru':'Разбиение геометрических фигур',
  'math.en':'Mathematical operators', 'math.ru':'Математические операторы',
  'mathematics.en':'Mathematics', 'mathematics.ru':'Математика',
  'source.en':'Source code', 'source.ru':'Исходный код',
  'c99-prototype.en':'C99 prototype', 'c99-prototype.ru':'Прототип C99',
  'lmx-example.en':'LMX example', 'lmx-example.ru':'Пример LMX',
}));
for (const [key, caption] of Object.entries(READING_NAVIGATION_TITLES))
  CAPTIONS.set('reading/' + key, caption);
const CAPTION_ALIASES = new Map([...CAPTIONS].map(([key, value]) => [value, key]));

function invalid() { return new TypeError('Malformed compact navigation context'); }

function text(value) {
  if (typeof value !== 'string' || /[\uD800-\uDFFF]/u.test(value)) throw invalid();
  return value;
}

// Unicode stays literal here. URLSearchParams supplies the one outer UTF-8
// encoding layer. Fixed-width escapes protect our separators and themselves.
function quote(value) {
  return text(value).replace(/[~;|!\u0000-\u001f\u007f]/g,
    character => '~' + character.charCodeAt(0).toString(16).toUpperCase().padStart(2, '0'));
}

function unquote(value) {
  let result = '';
  for (let index = 0; index < value.length; index++) {
    const character = value[index];
    if (character === '~') {
      const hex = value.slice(index + 1, index + 3);
      if (!/^[0-9A-F]{2}$/.test(hex)) throw invalid();
      const decoded = String.fromCharCode(parseInt(hex, 16));
      if (!RESERVED.test(decoded)) throw invalid();
      result += decoded; index += 2;
    } else {
      if (RESERVED.test(character)) throw invalid();
      result += character;
    }
  }
  return text(result);
}

function readerReference(doc, language, revision) {
  const url = new URL('html/read.html', BASE);
  url.searchParams.set('doc', doc); url.searchParams.set('lang', language);
  if (revision) url.searchParams.set('ref', revision);
  return url.pathname.slice(1) + url.search;
}

const REFERENCES = new Map();
for (const language of ['en', 'ru']) {
  for (const [alias, name] of Object.entries({intro:'index', operators:'operators', patterns:'patterns',
    language:'language', 'c-api':'c-api', commander:'commander', agents:'agents', microservice:'microservice',
    calculator:'calculator', player:'player', keyboard:'keyboard',
    notes:'notes', archives:'archives', processes:'processes',
    tools:'tools', 'paint':'paint', 'db-navigator':'db-navigator', 'ssh':'ssh', 'ide':'ide', 'math':'math', 'chat':'chat',
    examples:'examples', grammar:'grammar', semantics:'semantics', guide:'guide'})) {
    const ref = ['language', 'c-api', 'commander', 'agents', 'microservice',
      'calculator', 'player', 'keyboard', 'notes', 'archives', 'processes',
      'tools', 'paint', 'db-navigator', 'ssh', 'ide', 'math', 'chat', 'grammar', 'semantics', 'guide'].includes(name) ? readerReference(name, language)
      : 'html/' + name + '.html?lang=' + language;
    REFERENCES.set(alias + '.' + language, ref);
  }
  REFERENCES.set('types.' + language,
    readerReference('docs/core_catalog/types/README.' + language + '.md', language));
}
for (const key of Object.keys(READING_NAVIGATION_TITLES)) {
  const language = key.slice(-2);
  REFERENCES.set('reading/' + key, readerReference('html/reading/' + key + '.md', language));
}
const REFERENCE_ALIASES = new Map([...REFERENCES].map(([key, value]) => [value, key]));
const PATHS = [
  ['reading/', 'html/reading/', '.md'],
  ['ops/', 'html/operators/', '.md'],
  ['help/', 'docs/core_catalog/bindings/help/', '.md'],
  ['types/', 'docs/core_catalog/types/', ''],
  ['examples/', 'docs/core_catalog/examples/', ''],
  ['spec/', 'docs/spec/', ''],
  ['c99/', 'third_party/lmx_c99_compact/', ''],
  ['catalog/', 'docs/core_catalog/', ''],
  ['source/', '', ''],
];

function encodePath(path) {
  for (const [alias, prefix, suffix] of PATHS)
    if (path.startsWith(prefix) && path.endsWith(suffix) && path.length > prefix.length + suffix.length)
      return alias + quote(path.slice(prefix.length, suffix ? -suffix.length : undefined));
  throw invalid();
}

function decodePath(value) {
  for (const [alias, prefix, suffix] of PATHS) if (value.startsWith(alias)) {
    const part = unquote(value.slice(alias.length));
    if (!part) throw invalid();
    return prefix + part + suffix;
  }
  throw invalid();
}

function validShown(value) {
  const number = Number(value);
  return /^[1-9]\d*$/.test(value) && Number.isSafeInteger(number) && number > 50 && number % 50 === 0;
}

function searchReference(query, language, shown) {
  const url = new URL('html/read.html', BASE);
  url.searchParams.set('doc', 'search'); url.searchParams.set('q', query); url.searchParams.set('lang', language);
  if (shown) url.searchParams.set('shown', shown);
  return url.pathname.slice(1) + url.search;
}

function decodeReference(value) {
  if (value.startsWith('=')) return unquote(value.slice(1));
  if (REFERENCES.has(value)) return REFERENCES.get(value);
  const parts = value.split('!');
  if (parts.length < 2 || parts.length > 3 || !['en', 'ru'].includes(parts[1])) throw invalid();
  if (parts[0].startsWith('search/')) {
    if (parts.length === 3 && !validShown(parts[2])) throw invalid();
    return searchReference(unquote(parts[0].slice(7)), parts[1], parts[2]);
  }
  const revision = parts.length === 3 ? unquote(parts[2]) : undefined;
  if (revision === '') throw invalid();
  return readerReference(decodePath(parts[0]), parts[1], revision);
}

function encodeReference(value) {
  text(value);
  if (REFERENCE_ALIASES.has(value)) return REFERENCE_ALIASES.get(value);
  try {
    const url = new URL(value, BASE), parameters = url.searchParams;
    if (value.startsWith('html/read.html?') && !url.hash
        && parameters.getAll('doc').length === 1 && parameters.getAll('lang').length === 1
        && ['en', 'ru'].includes(parameters.get('lang'))) {
      const language = parameters.get('lang'), doc = parameters.get('doc');
      let encoded;
      if (doc === 'search' && parameters.getAll('q').length === 1
          && parameters.getAll('shown').length <= 1
          && [...parameters.keys()].every(key => ['doc', 'q', 'lang', 'shown'].includes(key))) {
        const shown = parameters.get('shown');
        if (shown === null || validShown(shown))
          encoded = 'search/' + quote(parameters.get('q')) + '!' + language + (shown === null ? '' : '!' + shown);
      } else if (parameters.getAll('ref').length <= 1
          && [...parameters.keys()].every(key => ['doc', 'lang', 'ref'].includes(key))) {
        const revision = parameters.get('ref');
        encoded = encodePath(doc) + '!' + language + (revision === null ? '' : '!' + quote(revision));
      }
      // Unfamiliar query order/spelling or optional fields use the exact literal
      // fallback. The codec never silently canonicalizes its caller's data.
      if (encoded && decodeReference(encoded) === value) return encoded;
    }
  } catch {}
  return '=' + quote(value);
}

function encodePosition(value) {
  text(value);
  if (!value) return '';
  const page = /^page-([1-9]\d*)(?:-line-([1-9]\d*))?$/.exec(value);
  const line = /^line-([1-9]\d*)$/.exec(value);
  if (page && page.slice(1).filter(Boolean).every(number => Number.isSafeInteger(Number(number))))
    return 'p' + page[1] + (page[2] ? 'l' + page[2] : '');
  if (line && Number.isSafeInteger(Number(line[1]))) return 'l' + line[1];
  return '=' + quote(value);
}

function decodePosition(value) {
  if (!value) return '';
  if (value.startsWith('=')) return unquote(value.slice(1));
  const page = /^p([1-9]\d*)(?:l([1-9]\d*))?$/.exec(value);
  const line = /^l([1-9]\d*)$/.exec(value);
  if (page && page.slice(1).filter(Boolean).every(number => Number.isSafeInteger(Number(number))))
    return 'page-' + page[1] + (page[2] ? '-line-' + page[2] : '');
  if (line && Number.isSafeInteger(Number(line[1]))) return 'line-' + line[1];
  throw invalid();
}

function encodeCaption(value) {
  text(value);
  return CAPTION_ALIASES.has(value) ? '@' + CAPTION_ALIASES.get(value) : '=' + quote(value);
}

function decodeCaption(value) {
  if (value.startsWith('=')) return unquote(value.slice(1));
  if (value.startsWith('@') && CAPTIONS.has(value.slice(1))) return CAPTIONS.get(value.slice(1));
  throw invalid();
}

// Defaults replace a caption only when its exact text matches the registry.
function defaultCaption(reference) {
  if (REFERENCES.has(reference)) {
    if (reference.startsWith('reading/')) return CAPTIONS.get(reference);
    const key = reference.replace(/^intro\./, 'project-documents.').replace(/^types\./, 'argument-types.');
    return CAPTIONS.get(key);
  }
  const parts = reference.split('!');
  if (parts.length < 2 || parts.length > 3 || !['en', 'ru'].includes(parts[1])) return undefined;
  if (parts[0].startsWith('help/')) return CAPTIONS.get('full-reference.' + parts[1]);
  if (parts[0].startsWith('ops/')) {
    const match = /^([a-z0-9_-]+)\.(?:en|ru)$/.exec(unquote(parts[0].slice(4)));
    return match ? CAPTIONS.get(match[1] + '.' + parts[1]) : undefined;
  }
  if (/^types\/README\.(?:en|ru)\.md$/.test(parts[0]))
    return CAPTIONS.get('argument-types.' + parts[1]);
  return undefined;
}

// Use the destination's registered title even when the link is part of a
// sentence. The old @math aliases belong to the operator reference.
export function registeredCaption(reference, label) {
  if (CAPTION_ALIASES.has(label)) return label;
  const alias = REFERENCE_ALIASES.get(reference);
  if (!alias) return undefined;
  if (alias.startsWith('math.')) return CAPTIONS.get('lmx-' + alias);
  return defaultCaption(alias);
}

function tuple(value, size) {
  if (!Array.isArray(value) || value.length !== size) throw invalid();
  value.forEach(text);
  return value;
}

function envelope(value) {
  text(value);
  if (value.length > MAX_CONTEXT_LENGTH) throw new RangeError('Navigation context is too long for a URL');
  if (!value.startsWith(COMPACT_CONTEXT_PREFIX)) throw invalid();
  return value.slice(COMPACT_CONTEXT_PREFIX.length);
}

function encoded(value) {
  const result = COMPACT_CONTEXT_PREFIX + value;
  if (result.length > MAX_CONTEXT_LENGTH) throw new RangeError('Navigation context is too long for a URL');
  return result;
}

export function encodeTrailTuples(tuples) {
  if (!Array.isArray(tuples)) throw invalid();
  return encoded(tuples.map(value => {
    const [reference, position, caption] = tuple(value, 3);
    const ref = encodeReference(reference), cells = [ref, encodePosition(position)];
    if (defaultCaption(ref) !== caption) cells.push(encodeCaption(caption));
    return cells.join(';');
  }).join('|'));
}

export function decodeTrailTuples(value) {
  const body = envelope(value);
  return body ? body.split('|').map(row => {
    const cells = row.split(';');
    if (cells.length !== 2 && cells.length !== 3) throw invalid();
    const ref = decodeReference(cells[0]);
    const caption = cells.length === 3 ? decodeCaption(cells[2]) : defaultCaption(cells[0]);
    if (caption === undefined) throw invalid();
    return [ref, decodePosition(cells[1]), caption];
  }) : [];
}

export function encodeArrivalTuple(value) {
  const [caption, position] = tuple(value, 2);
  return encoded(encodeCaption(caption) + ';' + encodePosition(position));
}

export function decodeArrivalTuple(value) {
  const cells = envelope(value).split(';');
  if (cells.length !== 2) throw invalid();
  return [decodeCaption(cells[0]), decodePosition(cells[1])];
}
