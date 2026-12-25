import test from 'node:test';
import assert from 'node:assert/strict';
import {COMPACT_CONTEXT_PREFIX, encodeTrailTuples, decodeTrailTuples, encodeArrivalTuple,
  decodeArrivalTuple} from '../../html/navigation-context-codec.mjs';

const reader = (doc, language = 'ru', revision) => {
  const parameters = new URLSearchParams({doc, lang:language});
  if (revision !== undefined) parameters.set('ref', revision);
  return 'html/read.html?' + parameters;
};
const userTrail = [
  ['html/index.html?lang=ru', 'page-2-line-26', 'Документы проекта LMX'],
  ['html/operators.html?lang=ru', 'page-3-line-50', 'Операторы языка'],
  [reader('html/operators/geo-tessellation.ru.md'), 'page-2-line-23', 'Разбиение геометрических фигур'],
  [reader('docs/core_catalog/bindings/help/text_hash_extra_libtess2.ru.md'), 'page-1-line-16', 'Полная справка'],
];
const userArrival = ['Типы аргументов и код их реализации', 'type-registry'];

test('The user route is readable, portable and substantially shorter after URL encoding', () => {
  const trail = encodeTrailTuples(userTrail), arrival = encodeArrivalTuple(userArrival);
  assert(trail.startsWith(COMPACT_CONTEXT_PREFIX));
  assert.match(trail, /ops\/geo-tessellation\.ru!ru;p2l23\|/);
  assert(!trail.includes('@geo-tessellation.ru'));
  assert.match(trail, /help\/text_hash_extra_libtess2\.ru/);
  assert.equal(arrival, 'v2:@argument-types.ru;=type-registry');
  const compact = new URLSearchParams({trail, arrival}).toString();
  const legacy = new URLSearchParams({trail:Buffer.from(JSON.stringify(userTrail)).toString('base64url'),
    arrival:Buffer.from(JSON.stringify(userArrival)).toString('base64url')}).toString();
  assert(compact.length < legacy.length * 0.55, `${compact.length} versus ${legacy.length}`);
  const shared = new URL('https://example.test/LMX/html/read.html?' + compact);
  assert.deepEqual(decodeTrailTuples(shared.searchParams.get('trail')), userTrail);
  assert.deepEqual(decodeArrivalTuple(shared.searchParams.get('arrival')), userArrival);
});

test('Only exact stable captions are omitted; a different clicked label remains explicit', () => {
  for (const row of userTrail) assert.equal(encodeTrailTuples([row]).split(';').length, 2);
  const rows = [
    ['html/index.html?lang=ru', 'line-31', 'Введение'],
    ['html/operators.html?lang=ru', 'page-1', 'Все операции'],
    [reader('html/operators/math.ru.md'), 'line-20', 'Математика'],
    [reader('docs/core_catalog/bindings/help/base_x.ru.md'), '', 'Точный прототип функции'],
    [reader('docs/core_catalog/types/README.ru.md'), 'type-registry', 'Types used here'],
  ];
  for (const row of rows) {
    assert.equal(encodeTrailTuples([row]).split(';').length, 3);
    assert.deepEqual(decodeTrailTuples(encodeTrailTuples([row])), [row]);
  }
  assert.deepEqual(decodeTrailTuples('v2:help/base_x!en;p1'),
    [[reader('docs/core_catalog/bindings/help/base_x.md', 'en'), 'page-1', 'Full reference']]);
  assert.throws(() => decodeTrailTuples('v2:source/unknown.md!en;l1'), TypeError);
});

test('Reading references use current title aliases while older v2 literals remain readable', () => {
  const rows = [
    ['html/index.html?lang=ru', 'page-3-line-40', 'Введение'],
    [reader('html/reading/index.ru.md'), 'page-3-line-45', 'Занимательное чтение'],
    [reader('html/reading/encryption.ru.md'), 'page-4-line-96', 'Как encryption и authentication защищают сообщение'],
  ];
  const compact = encodeTrailTuples(rows);
  assert.equal(compact, 'v2:intro.ru;p3l40;@introduction.ru|reading/index.ru;p3l45|reading/encryption.ru;p4l96');
  assert.deepEqual(decodeTrailTuples(compact), rows);
  assert.equal(encodeArrivalTuple([rows[2][2], 'line-96']), 'v2:@reading/encryption.ru;l96');
  const old = 'v2:intro.ru;p3l40;@introduction.ru|source/html/reading/index.ru.md!ru;p3l45;=Занимательное чтение'
    + '|source/html/reading/encryption.ru.md!ru;p4l96;=Как encryption и authentication защищают сообщение';
  assert.deepEqual(decodeTrailTuples(old), rows);
  const copy = new URL('https://example.test/?' + new URLSearchParams({trail:compact}));
  assert.deepEqual(decodeTrailTuples(copy.searchParams.get('trail')), rows);
  assert(copy.href.length < new URL('https://example.test/?' + new URLSearchParams({trail:old})).href.length / 2);
  for (const ref of [reader('html/reading/encryption.ru.md', 'en'),
    reader('html/reading/encryption.ru.md', 'ru', 'a'.repeat(40)), reader('html/reading/unlisted.en.md', 'en')]) {
    const row = [ref, 'reading-content', 'Custom label with a different meaning'];
    assert.deepEqual(decodeTrailTuples(encodeTrailTuples([row])), [row]);
  }
});

test('Reader paths, entry editions and pinned revisions retain their exact reference', () => {
  const refs = [
    'html/index.html?lang=en', 'html/operators.html?lang=ru', 'html/patterns.html?lang=en',
    'html/examples.html?lang=ru', reader('grammar'), reader('semantics', 'en'), reader('guide'),
    reader('language'), reader('commander'), reader('agents'), reader('microservice', 'en'),
    reader('docs/core_catalog/types/README.ru.md'), reader('docs/core_catalog/types/README.en.md', 'en'),
    reader('html/operators/math.en.md', 'ru', 'a'.repeat(40)),
    reader('docs/core_catalog/bindings/help/base_x.md', 'en', 'main'),
    reader('docs/core_catalog/bindings/help/base_x.ru.md', 'ru'),
    reader('docs/core_catalog/types/common_models.lmx'),
    reader('docs/core_catalog/examples/native.c', 'en', 'release-1.0'),
    reader('docs/spec/LMX_grammar.en.md', 'en'),
    reader('third_party/lmx_c99_compact/vendor/lib/example.h', 'en', 'HEAD'),
    reader('docs/core_catalog/matrix/README.ru.md'), reader('unknown/Текст ~!;|.md'),
  ];
  const rows = refs.map(ref => [ref, 'line-31', 'Different clicked label']);
  assert.deepEqual(decodeTrailTuples(encodeTrailTuples(rows)), rows);
});

test('Search query, language and expanded result limit survive one URL layer', () => {
  const query = ' A+B & C=1 ? # | ; ! ~ % café Я🙂\nnext ';
  const ref = 'html/read.html?' + new URLSearchParams({doc:'search', q:query, lang:'en', shown:'100'});
  const rows = [[ref, 'page-25', 'Search result 70']];
  const encoded = encodeTrailTuples(rows);
  assert.match(encoded, /^v2:search\//);
  const parameters = new URLSearchParams(new URLSearchParams({trail:encoded}).toString());
  assert.deepEqual(decodeTrailTuples(parameters.get('trail')), rows);
  const empty = [['html/read.html?doc=search&q=&lang=ru', '', 'Поиск']];
  assert.deepEqual(decodeTrailTuples(encodeTrailTuples(empty)), empty);
});

test('Unfamiliar query fields, spelling and alias-looking refs use exact literal fallback', () => {
  const refs = ['operators.ru', '=odd ref', 'html/read.html?lang=ru&doc=grammar',
    'html/read.html?doc=some%2fdoc.md&lang=ru',
    'html/read.html?doc=docs/a.md&lang=ru&ref=',
    'html/read.html?doc=docs/a.md&lang=ru&find=word#anchor',
    'html/read.html?doc=search&q=x&lang=en&shown=51',
    'html/read.html?doc=search&q=x&lang=en&extra=kept',
    'html/read.html?doc=docs/a.md&doc=docs/b.md&lang=ru'];
  for (const ref of refs) {
    const row = [ref, '', 'Title'];
    assert(encodeTrailTuples([row]).startsWith('v2:='));
    assert.deepEqual(decodeTrailTuples(encodeTrailTuples([row])), [row]);
  }
});

test('Named anchors cannot collide with compact page/line positions', () => {
  const positions = ['', 'page-3-line-50', 'page-3', 'line-31', 'p3l50', 'p3', 'l31',
    'p03l50', 'type-registry', 'раздел_Я', 'page-9007199254740992'];
  for (const position of positions) {
    const value = ['Arrival', position];
    assert.deepEqual(decodeArrivalTuple(encodeArrivalTuple(value)), value);
  }
  assert.equal(encodeArrivalTuple(['Arrival', 'p3l50']), 'v2:=Arrival;=p3l50');
  assert.equal(encodeArrivalTuple(['Arrival', 'page-3-line-50']), 'v2:=Arrival;p3l50');
});

test('Clicked captions remain exact, including Unicode, alias text and delimiter collisions', () => {
  const captions = ['@math.ru', '=literal', 'Title | with ; separators ! ~ and ~7C',
    'Русский — 日本語 — café — 🙂', '<img src=x onerror=alert(1)>', 'A\0B\nC\u007f', ''];
  for (const caption of captions) {
    const value = [caption, 'line-1'];
    const encoded = encodeArrivalTuple(value);
    assert(encoded.startsWith('v2:='));
    assert.deepEqual(decodeArrivalTuple(encoded), value);
    const outer = new URL('https://example.test/?' + new URLSearchParams({arrival:encoded}));
    assert.deepEqual(decodeArrivalTuple(outer.searchParams.get('arrival')), value);
  }
  assert.deepEqual(decodeArrivalTuple(encodeArrivalTuple(['Полная справка', ''])), ['Полная справка', '']);
});

test('Malformed framing, escapes, versions, aliases and compact positions are rejected', () => {
  const arrivals = ['', 'v1:@math.ru;l31', 'v3:@math.ru;l31', 'v2:', 'v2:@missing.ru;l31',
    'v2:Title;l31', 'v2:=Title;l0', 'v2:=Title;p01', 'v2:=Title;p1l0',
    'v2:=Title;p9007199254740992', 'v2:=Title;line-31', 'v2:=Title;l1;extra',
    'v2:=bad~;l1', 'v2:=bad~7c;l1', 'v2:=bad~41;l1', 'v2:=bad!title;l1',
    'v2:=bad\nraw;l1', 'v2:=bad|row;l1'];
  for (const value of arrivals) assert.throws(() => decodeArrivalTuple(value), TypeError, value);
  const trails = ['v2:missing.ru;l1;=Title', 'v2:source/unknown.md!en;l1', 'v2:intro.ru;l1;@missing',
    'v2:ops/math.ru!fr;l1;=Title', 'v2:ops/!ru;l1;=Title',
    'v2:unknown/path!ru;l1;=Title', 'v2:ops/math.ru!ru!;l1;=Title',
    'v2:search/x!ru!51;l1;=Title', 'v2:search/x!ru!100!extra;l1;=Title',
    'v2:intro.ru;l1;=Title|', 'v2:intro.ru;l1;=Title;extra'];
  for (const value of trails) assert.throws(() => decodeTrailTuples(value), TypeError, value);
  assert.throws(() => decodeTrailTuples('v2:' + 'x'.repeat(65536)),
    {name:'RangeError', message:'Navigation context is too long for a URL'});
  assert.throws(() => encodeArrivalTuple(['\ud800', '']), TypeError);
  assert.throws(() => encodeTrailTuples([[12, '', 'Title']]), TypeError);
  assert.throws(() => encodeArrivalTuple(['Only one']), TypeError);
  assert.throws(() => encodeArrivalTuple(['x'.repeat(65536), '']), RangeError);
  assert.deepEqual(decodeTrailTuples(encodeTrailTuples([])), []);
});
