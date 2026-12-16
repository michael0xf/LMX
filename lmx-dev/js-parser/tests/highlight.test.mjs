import test from 'node:test';
import assert from 'node:assert/strict';
import { highlightSource, isLmxLanguage } from '../highlight.mjs';
import { lex, scanHighlight, sourceComments } from '../lexer.mjs';

const KINDS = new Set([
  'plain', 'name', 'head', 'signature', 'call', 'door', 'number', 'string', 'comment', 'operator', 'punctuation',
]);

function checked(text, highlighter = highlightSource) {
  const spans = highlighter(text);
  let cursor = 0;
  for (const span of spans) {
    assert.deepEqual(Object.keys(span).sort(), ['end', 'kind', 'start']);
    assert.equal(span.start, cursor);
    assert.ok(Number.isInteger(span.end) && span.end > span.start && span.end <= text.length);
    assert.ok(KINDS.has(span.kind), span.kind);
    cursor = span.end;
  }
  assert.equal(cursor, text.length);
  assert.equal(spans.map(({ start, end }) => text.slice(start, end)).join(''), text);
  return spans.map((span) => ({ ...span, text: text.slice(span.start, span.end) }));
}

function kindOf(spans, spelling) {
  return spans.find((span) => span.text === spelling)?.kind;
}

test('only the requested language tags are selected', () => {
  for (const language of ['lmx', 'lm2', 'lm3', 'LMX', 'Lm2', ' lm3 ', '.lmx', '.LM2', '.lm3']) {
    assert.equal(isLmxLanguage(language), true);
  }
  for (const language of ['', 'c', 'cpp', 'text', 'unparsed', 'lm1', 'l2', 'language-lmx', 'lmx extra', null]) {
    assert.equal(isLmxLanguage(language), false);
  }
});

test('named signatures highlight the name before ::', () => {
  const spans = checked('    Angle :: @AngleInput\n');
  assert.equal(kindOf(spans, 'Angle'), 'signature');
  assert.equal(kindOf(spans, 'AngleInput'), 'name');
});

test('heads and calls are hints from written neighbors, with no reserved words', () => {
  const spans = checked('return end fn sub\nreturn: value\nend()\nfn : item\nsub (arg)\nnext\n(arg)');
  assert.deepEqual(spans.filter((span) => ['return', 'end', 'fn', 'sub'].includes(span.text))
    .map(({ text, kind }) => [text, kind]), [
    ['return', 'name'], ['end', 'name'], ['fn', 'name'], ['sub', 'name'],
    ['return', 'head'], ['end', 'call'], ['fn', 'head'], ['sub', 'call'],
  ]);
  assert.equal(kindOf(spans, 'next'), 'name');
  assert.equal(kindOf(checked('name # comment\n(value)'), 'name'), 'name');
});

test('foreign doors stay whole while paths keep their written separators', () => {
  const spans = checked(String.raw`math\sqrt(x) c.item->length py.a.b c.sizeof(@) ` + '`c.sizeof`');
  assert.equal(kindOf(spans, 'math'), 'name');
  assert.equal(kindOf(spans, '\\'), 'punctuation');
  assert.equal(kindOf(spans, 'sqrt'), 'call');
  for (const name of ['c.item->length', 'py.a.b', 'c.sizeof']) assert.equal(kindOf(spans, name), 'door');
  assert.equal(kindOf(spans, '`c.sizeof`'), 'name');
});

test('strict tokens and display ranges share names, literals and number boundaries', () => {
  const source = 'x `x` 9007199254740993 0xffULL .5F L"я" \'a\' # note\n';
  const tokens = lex(source);
  const spans = checked(source, scanHighlight);
  const significant = spans.filter((span) => !['plain', 'comment'].includes(span.kind));
  assert.deepEqual(significant.map((span) => span.text), tokens.map((token) => token.text));
  assert.equal(kindOf(spans, '9007199254740993'), 'number');
  assert.equal(kindOf(spans, 'L"я"'), 'string');
  assert.equal(kindOf(spans, "'a'"), 'string');
  assert.equal(kindOf(spans, '# note'), 'comment');
});

test('ordinary text and exact names shield comment and markup characters', () => {
  const spans = checked('`a # { b }` "# <script>not code</script>" \'#\' # real');
  assert.equal(kindOf(spans, '`a # { b }`'), 'name');
  assert.equal(kindOf(spans, '"# <script>not code</script>"'), 'string');
  assert.deepEqual(spans.filter((span) => span.kind === 'comment').map((span) => span.text), ['# real']);
});

test('raw quotes close only at an exactly matching run', () => {
  for (const quote of ['"', "'"]) {
    const raw = quote.repeat(4) + 'a' + quote.repeat(5) + '# still raw\n{x}' + quote.repeat(4);
    const spans = checked(`text: ${raw} next: 2`);
    assert.equal(kindOf(spans, raw), 'string');
    assert.equal(kindOf(spans, 'next'), 'head');
    assert.equal(spans.filter((span) => span.kind === 'comment').length, 0);
    assert.throws(() => lex(raw), /raw quoted text/);
  }
});

test('raw quote limits and incomplete raw text preserve the exact source', () => {
  for (const count of [3, 80]) {
    const raw = '"'.repeat(count) + '\0 😀 # still text\n' + '"'.repeat(count);
    assert.deepEqual(checked(raw).map(({ text, kind }) => [text, kind]), [[raw, 'string']]);
  }
  const incomplete = '"""text\n# not a comment\n { not a mark';
  assert.deepEqual(checked(incomplete).map(({ text, kind }) => [text, kind]), [[incomplete, 'string']]);
  assert.equal(checked('"'.repeat(81))[0].kind, 'plain');
});

test('column-zero raw text fences preserve longer interior runs', () => {
  const raw = '===\r\n====\r\n# text { }\r\n=== \t';
  const spans = checked(raw + '\r\nnext: 1');
  assert.equal(kindOf(spans, raw), 'string');
  assert.equal(kindOf(spans, 'next'), 'head');
  assert.equal(spans.filter((span) => span.kind === 'comment').length, 0);
  const indented = checked('  ===\nname: 2');
  assert.equal(indented.some((span) => span.kind === 'string'), false);
});

test('raw file comments require a matching pure fence and shield arbitrary contents', () => {
  const raw = '****\n***\n*****\n**** trailing\n\0 <img onerror=x> "unterminated\n****';
  const spans = checked(raw + '\nafter: 3');
  assert.equal(kindOf(spans, raw), 'comment');
  assert.equal(kindOf(spans, 'after'), 'head');
  assert.throws(() => lex(raw), /raw file comments/);
  assert.throws(() => sourceComments(raw), /raw file comments/);
  const incomplete = '***\n# anything\n } "';
  assert.deepEqual(checked(incomplete).map(({ text, kind }) => [text, kind]), [[incomplete, 'comment']]);
});

test('raw fences accept exactly 3 through 80 markers without decoding their contents', () => {
  for (const marker of ['*', '=']) {
    for (const count of [3, 80]) {
      const raw = marker.repeat(count) + '\nvalue: 1 # content\n' + marker.repeat(count);
      assert.deepEqual(checked(raw).map(({ text, kind }) => [text, kind]), [
        [raw, marker === '*' ? 'comment' : 'string'],
      ]);
    }
    for (const count of [2, 81]) {
      const spans = checked(marker.repeat(count) + '\nvalue: 1');
      assert.equal(kindOf(spans, 'value'), 'head');
    }
  }
});

test('dotted levels and disabled items remain visible without syntax rejection', () => {
  const source = '. Root:\n.. % Draft:\n... title: "x"\n. Published:\n.. return: 2';
  const spans = checked(source);
  assert.equal(kindOf(spans, 'Draft'), 'head');
  assert.equal(kindOf(spans, 'title'), 'head');
  assert.equal(kindOf(spans, '%'), 'operator');
  assert.throws(() => lex(source), /unexpected dot/);
  assert.throws(() => lex('% Draft:\n    title: "x"'), /disabled source/);
});

test('a Mix line comment ends at its local closing brace', () => {
  const spans = checked('item: {#)} after: 2 # outer } remains comment');
  assert.equal(kindOf(spans, '#)'), 'comment');
  assert.equal(kindOf(spans, 'after'), 'head');
  assert.equal(kindOf(spans, '# outer } remains comment'), 'comment');
  const quoted = checked('item: {value: "}" # inside} next()');
  assert.equal(kindOf(quoted, '# inside'), 'comment');
  assert.equal(kindOf(quoted, 'next'), 'call');
});

test('UTF-16 offsets preserve astral characters, unpaired surrogates and every newline', () => {
  const source = '𝒙: "😀" # я\r\nnext: 2\rlast: 3\n\ud800\udc00 \ud800 \udc00';
  const spans = checked(source);
  assert.deepEqual(spans[0], { start: 0, end: 2, kind: 'head', text: '𝒙' });
  for (const span of spans) {
    for (const position of [span.start, span.end]) {
      if (position > 0 && position < source.length) {
        const before = source.charCodeAt(position - 1), after = source.charCodeAt(position);
        assert.equal(before >= 0xD800 && before <= 0xDBFF && after >= 0xDC00 && after <= 0xDFFF, false);
      }
    }
  }
});

test('incomplete ordinary literals recover at the next physical line', () => {
  const spans = checked('text: "unfinished\nnext: 1\nlast: "escape\\');
  assert.equal(kindOf(spans, '"unfinished'), 'string');
  assert.equal(kindOf(spans, 'next'), 'head');
  assert.equal(kindOf(spans, '"escape\\'), 'string');
  checked('"a\\\r\nb"\r\nnext: 2');
  checked('`unfinished\n# retained as identifier');
});

test('malformed numeric or unsupported characters do not hide the following source', () => {
  const spans = checked('09 0xQ 12bad ٢ \0 💡 next: 4');
  assert.equal(kindOf(spans, 'next'), 'head');
  assert.equal(kindOf(spans, '4'), 'number');
  for (const invalid of ['09', '0xQ', '12bad', '٢', '\0', '💡']) assert.throws(() => lex(invalid));
});

test('source that resembles HTML or script is only returned as data ranges', () => {
  const source = '</script><img src=x onerror="throw 1">\n__proto__: constructor\n"<svg/onload=alert(1)>"';
  const spans = checked(source);
  assert.ok(spans.every((span) => !Object.hasOwn(span, 'html')));
  assert.equal(kindOf(spans, '__proto__'), 'head');
  assert.equal(kindOf(spans, '"<svg/onload=alert(1)>"'), 'string');
});

test('empty input, whitespace and long runs are coalesced without suffix rescanning', () => {
  assert.deepEqual(highlightSource(''), []);
  const whitespace = ' \t\r\n'.repeat(30000);
  assert.deepEqual(highlightSource(whitespace), [{ start: 0, end: whitespace.length, kind: 'plain' }]);
  const unknown = '💡\0'.repeat(30000);
  assert.deepEqual(highlightSource(unknown), [{ start: 0, end: unknown.length, kind: 'plain' }]);
  const broken = '?💡09\0 '.repeat(5000) + 'after: 1';
  assert.equal(kindOf(checked(broken), 'after'), 'head');
  const punctuation = '('.repeat(50000);
  assert.deepEqual(highlightSource(punctuation), [{ start: 0, end: punctuation.length, kind: 'punctuation' }]);
});
