import test from 'node:test';
import assert from 'node:assert/strict';
import {
  lex, sourceComments, parseSource, parseExpression, splitTopLevel, readNumber,
} from '../index.mjs';

const expression = (text) => parseExpression(lex(text, 'expression.lm2'));
const spellings = (tokens) => tokens.map((token) => token.text);
const heads = (statements) => statements.map((statement) => statement.tokens[0].text);

function rejects(action, message, source, line, column) {
  assert.throws(action, (error) => {
    assert.match(error.message, message);
    if (source !== undefined) {
      assert.equal(error.source, source);
      assert.equal(error.line, line);
      assert.equal(error.column, column);
      assert.equal(String(error), `${source}:${line}:${column}: ${error.message}`);
    }
    return true;
  });
}

test('dotted names are atoms; structural continuations use backslash paths', () => {
  const tokens = lex('c.item->length c.item.length py.a.b c.sizeof(@)');
  assert.deepEqual(spellings(tokens).slice(0, 4), [
    'c.item->length', 'c.item.length', 'py.a.b', 'c.sizeof',
  ]);
  assert.ok(tokens.slice(0, 4).every((token) => token.kind === 'name'));
  assert.deepEqual(spellings(lex('item.length custom_package.item')), ['item.length', 'custom_package.item']);
  for (const text of ['item.length.extra', 'item . length', 'item. length']) {
    rejects(() => lex(text), /unexpected dot/);
  }
  // grammar, path steps: "S\field\method(args)" is retained as one LMX Structure headed `\`, and the entire path is attached.
  // Its steps are its fields in order.
  const tree = expression(String.raw`item\parent\length`);
  assert.equal(tree.kind, 'path');
  assert.equal(tree.value, '\\');
  assert.deepEqual(tree.args.map((step) => step.value), ['item', 'parent', 'length']);
});

test('integer facts retain precision, radix and canonical suffix', () => {
  const tokens = lex('9007199254740993 18446744073709551615ULL 0xFFFFFFFFFFFFFFFFllu 077LU');
  assert.deepEqual(tokens.map((token) => token.number.value), [
    9007199254740993n, 18446744073709551615n, 18446744073709551615n, 63n,
  ]);
  assert.deepEqual(tokens.map((token) => token.number.suffix), ['', 'ull', 'ull', 'ul']);
  assert.equal(tokens[2].number.hexadecimal, true);
  assert.equal(tokens[3].number.octal, true);
  assert.equal(readNumber('0').octal, false);
  assert.deepEqual({ ...readNumber('42uL') }, {
    spelling: '42uL', floating: false, hexadecimal: false, octal: false,
    suffix: 'ul', float_suffix: '', value: 42n,
  });
});

test('floating literals preserve their written form and have no integer value', () => {
  for (const [text, hex, suffix] of [
    ['1.25e-3', false, ''], ['.5F', false, 'f'],
    ['0x1.8p+2L', true, 'l'], ['1e10', false, ''],
  ]) {
    const number = readNumber(text);
    assert.equal(number.spelling, text);
    assert.equal(number.floating, true);
    assert.equal(number.hexadecimal, hex);
    assert.equal(number.float_suffix, suffix);
    assert.equal(number.value, null);
  }
  assert.deepEqual(spellings(lex('1.(2)')), ['1', '.', '(', '2', ')']);
});

test('bad numeric spellings fail at the literal location', () => {
  for (const text of ['09', '0xQ', '12bad', '1ULLL', '1e+']) {
    rejects(() => lex(`\n  ${text}`, 'bad-number.lm2'), /C99 numeric|C99 octal|C99 integer/,
      'bad-number.lm2', 2, 3);
  }
  rejects(() => readNumber('42uu'), /invalid C99 integer suffix/);
  rejects(() => readNumber('0x1.2'), /invalid C99 numeric literal/);
});

test('exact identifiers and text shield hashes from the comment scanner', () => {
  const comments = [];
  const tokens = lex('x `x` `a # b` "# text" \'#\' # comment', 'shield.lm2', { comments });
  assert.deepEqual(spellings(tokens), ['x', '`x`', '`a # b`', '"# text"', "'#'"]);
  assert.deepEqual(comments.map((comment) => comment.text), ['# comment']);
  assert.deepEqual(sourceComments('`a # b` "# text" \'#\''), []);
});

test('astral characters count as one source column; comments use UTF-8 byte offsets', () => {
  const source = '`𝒙` "😀" # я\r\n  name # конец';
  const comments = [];
  const tokens = lex(source, 'unicode.lm2', { comments });
  assert.deepEqual(tokens.map(({ line, column }) => [line, column]), [[1, 1], [1, 5], [2, 3]]);
  assert.deepEqual(comments.map(({ line, column }) => [line, column]), [[1, 9], [2, 8]]);
  assert.equal(comments[0].offset, 14);
  const bytes = new TextEncoder().encode(source);
  for (const comment of comments) {
    assert.equal(comment.source, 'unicode.lm2');
    assert.ok(new TextDecoder().decode(bytes.subarray(comment.offset)).startsWith(comment.text));
  }
  assert.deepEqual(sourceComments(source, 'unicode.lm2'), comments);
  rejects(() => lex('`😀` .field', 'unicode-error.lm2'), /unexpected dot/,
    'unicode-error.lm2', 1, 5);
});

test('newline forms preserve token and comment locations', () => {
  for (const newline of ['\n', '\r\n', '\r']) {
    const source = ['# header', 'A:', '    int: x 1 # inline', '    int: y 2', '# eof'].join(newline);
    const roots = parseSource(source, 'lines.lm2');
    assert.equal(roots[0].children[1].tokens[0].line, 4);
    assert.deepEqual(sourceComments(source).map((comment) => comment.line), [1, 3, 5]);
  }
});

test('literal boundaries and unsupported lexical forms are diagnosed', () => {
  for (const source of ['"unterminated', '"a""b"', '"a\nb"', '`unterminated', '`a\0b`', '\0']) {
    assert.throws(() => lex(source));
  }
  rejects(() => parseSource('***\ntext\n***\n'), /raw file comments/);
  rejects(() => parseSource('A:\n    % int: hidden 1\n'), /disabled source/);
  rejects(() => lex('"""raw"""'), /raw quoted text/);
  assert.deepEqual(spellings(lex('x % 2')), ['x', '%', '2']);
});

test('blank lines reset nesting; comment-only lines retain it', () => {
  const roots = parseSource('A:\n    B:\n        int: x 1\n\n    C:\n        int: y 2\n');
  assert.deepEqual(heads(roots), ['A', 'C']);
  assert.equal(roots[0].children[0].children[0].level, 2);
  assert.equal(roots[1].level, 0);
  assert.equal(roots[1].block, 1);
  const comments = parseSource('A:\n    int: x 1\n# retained\n    int: y 2\n');
  assert.equal(comments[0].children.length, 2);
  assert.deepEqual(comments[0].children[1].leading_comments, ['# retained']);
});

test('dedent needs no closing word; end and return keep written positions', () => {
  const roots = parseSource('D:\n    Point:\n        Inner:\n            int: x 4\n    end: missing\n    return: int\n    run:\n        if: choice\n            value := 1\n        else:\n            value := 2\n        return: value\n        end\n');
  assert.deepEqual(heads(roots[0].children), ['Point', 'end', 'return', 'run']);
  assert.equal(roots[0].children[0].children[0].children[0].level, 3);
  assert.deepEqual(roots[0].children[0].trailers, []);
  const body = roots[0].children[3].children;
  assert.deepEqual(heads(body), ['if', 'else', 'return', 'end']);
  assert.deepEqual(body.map((node) => node.level), [2, 2, 2, 2]);
  assert.equal(body[1].children.length, 1);
  assert.deepEqual(body[2].children, []);
});

test('explicit fences remain structural without becoming source statements', () => {
  const roots = parseSource('A:\n    B:\n        int: x 1\n    ---\n    C:\n');
  assert.deepEqual(heads(roots[0].children), ['B', 'C']);
  assert.deepEqual(spellings(roots[0].children[0].children[0].trailers), ['--', '-']);
});

test('bounded continuation preserves coordinates and rejects incomplete boundaries', () => {
  const roots = parseSource('A:\n    run:\n        f(\n            1;\n            2\n        )\n', 'continued.lm2');
  const statement = roots[0].children[0].children[0];
  assert.equal(statement.tokens[2].line, 4);
  assert.equal(parseExpression(statement.tokens).args.length, 3);
  rejects(() => parseSource('A:\n    f(\n\n    )\n', 'blank.lm2'), /blank physical line/,
    'blank.lm2', 2, 6);
  rejects(() => parseSource('A:\n    f(\n        a\n            b\n    )\n'), /nested vertical fields/);
  rejects(() => parseSource('A:\n \tB:\n', 'mixed.lm2'), /mixed spaces/,
    'mixed.lm2', 2, 1);
  rejects(() => parseSource('A:\n    B:\n  C:\n'), /dedent/);
});

test('a spliced ordinary literal remains in one source statement', () => {
  const roots = parseSource('A:\n    @char: text "😀\\\nя"\n    int: count 2\n');
  assert.equal(roots[0].children.length, 2);
  assert.equal(roots[0].children[0].tokens.at(-1).text, '"😀\\\nя"');
  assert.equal(roots[0].children[1].line, 4);
});

test('a long physical line does not spread its tokens into JavaScript call arguments', () => {
  const roots = parseSource('v '.repeat(150000), 'long-line.lm2');
  assert.equal(roots.length, 1);
  assert.equal(roots[0].tokens.length, 150000);
  assert.equal(roots[0].tokens.at(-1).column, 299999);
});

test('operator precedence, assignment and conditional associativity are retained', () => {
  const tree = expression('a + b * 2 = c || d && e');
  assert.equal(tree.value, '||');
  assert.equal(tree.args[0].value, '=');
  assert.equal(tree.args[0].args[0].value, '+');
  assert.equal(tree.args[0].args[0].args[1].value, '*');
  assert.equal(tree.args[1].value, '&&');
  const assigned = expression('a := b := 2');
  assert.equal(assigned.value, ':=');
  assert.equal(assigned.args[1].value, ':=');
  const conditional = expression('a ? b : c ? d : e');
  assert.equal(conditional.kind, 'conditional');
  assert.equal(conditional.args[2].kind, 'conditional');
});

test('named actuals, whole groups and separate argument positions stay distinct', () => {
  const named = expression(String.raw`math\sum(b := 2, a := c.strlen("x"))`);
  assert.equal(named.args[0].kind, 'path');
  assert.deepEqual(named.args.slice(1).map((arg) => arg.value), ['b', 'a']);
  assert.equal(named.args[2].args[0].args[0].value, 'c.strlen');
  for (const source of ['f(a b c)', 'f(a,b,c)', 'f(a; b; c)', 'f(a b,c)']) {
    assert.deepEqual(expression(source).args.slice(1).map((arg) => arg.value), ['a', 'b', 'c']);
  }
  const group = expression('f((1 2))');
  assert.equal(group.args.length, 2);
  assert.equal(group.args[1].kind, 'group');
  assert.equal(group.args[1].args.length, 2);
  assert.equal(expression('f()').args.length, 1);
  assert.equal(expression('f(())').args.length, 2);
  for (const source of ['f(a := 1, b := 2)', 'f(a := 1 b := 2)', 'f(a := 1; b := 2)']) {
    const fields = expression(source).args.slice(1);
    assert.deepEqual(fields.map((arg) => arg.kind), ['named', 'named']);
    assert.deepEqual(fields.map((arg) => arg.value), ['a', 'b']);
    assert.deepEqual(fields.map((arg) => arg.args[0].value), ['1', '2']);
  }
  // grammar 2.3: a semicolon divides the contents into segments, each an anonymous Structure. Semantics 6.1 and 7.6.1: the grouper
  // removes single-element wrappers, so a segment of one field is that field; a multi-field group remains one argument
  const mixed = expression('f(a; b c)');
  assert.deepEqual(mixed.args.slice(1).map((arg) => arg.kind), ['name', 'group']);
  assert.deepEqual(mixed.args[2].args.map((arg) => arg.value), ['b', 'c']);
  const fixed = expression('f(a := 1 b := 2; c := 3)');
  assert.deepEqual(fixed.args.slice(1).map((arg) => arg.kind), ['group', 'named']);
  assert.equal(fixed.args[1].args.length, 2);
  assert.equal(fixed.args[2].value, 'c');
});

test('whitespace separates adjacent groups and arrays without inventing calls or indices', () => {
  const arrays = expression('[[1 2 3] [4 5 6]]');
  assert.deepEqual(arrays.args.map((arg) => arg.kind), ['array', 'array']);
  const groups = expression('((1 2) (3 4))');
  assert.deepEqual(groups.args.map((arg) => arg.kind), ['group', 'group']);
  assert.equal(expression('(f)(1)').kind, 'call');
  // the rule of 24 December (commit 8660a7abe): a square suffix after an operand takes one element; grammar 5.5 calls it an index suffix
  assert.equal(expression('(a)[1]').kind, 'element');
  rejects(() => expression('(f) (1)'), /unexpected token/);
  rejects(() => expression('(a) [1]'), /unexpected token/);
  const rows = expression('[1 2; 3 4]');
  assert.deepEqual(rows.args.map((arg) => arg.value), ['segment', 'segment']);
});

test('a trailing semicolon keeps its anonymous Structure boundary', () => {
  // grammar: one trailing separator is allowed, and a segment of several fields stays one anonymous Structure, a group argument
  for (const source of ['f(a b;)', 'f(a := 1 b := 2;)']) {
    const call = expression(source);
    assert.equal(call.args.length, 2);
    assert.equal(call.args[1].kind, 'group');
    assert.equal(call.args[1].args.length, 2);
  }
  for (const [trailing, plain] of [['f(a;)', 'f(a)'], ['f(a := 1;)', 'f(a := 1)']]) {
    assert.deepEqual(expression(trailing), expression(plain));
  }
});

test('address, dereference, index and cast retain their own syntax nodes', () => {
  // semantics 6.1 precedence: prefix @ binds before postfix @, which binds before path `\`, so @Record\item is (@Record)\item
  const address = expression(String.raw`@Record\item`);
  assert.equal(address.value, '\\');
  assert.equal(address.args[0].kind, 'unary');
  assert.equal(address.args[0].value, '@');
  const dereference = expression(String.raw`\ptr + arr[i + 1]`);
  assert.equal(dereference.args[0].value, '\\');
  assert.equal(dereference.args[1].kind, 'element');
  const cast = expression('(cast: (@char) address)').args[0];
  assert.equal(cast.kind, 'cast');
  // the cast keeps the written spelling of its TYPE (the same node as a computed type: its value is the text, not the tokens)
  assert.equal(cast.value, '@char');
  assert.equal(cast.args[0].value, 'address');
});

test('sizeof is a name whose written argument is parsed by the ordinary rules', () => {
  // The book names no sizeof form and no list of its argument types; its only sizeof lines are semantics 136 and 2003 (sizeof(TypeRef)).
  // grammar: "A separate `@` anywhere else is the type `@`", so the argument @ of sizeof(@) is that type.
  // grammar: `matrix :[][3]int` is the book's multi-dimension spelling; a `[]` right after a bracket is an empty index, which is refused
  for (const type of ['@', '@byte', '@(5)byte', '@[]int', '[][3]int', '[](3)byte', 'PostCursorFields']) {
    for (const name of ['sizeof', 'c.sizeof']) {
      const call = expression(`${name}(${type})`);
      assert.equal(call.args[0].value, name);
      assert.ok(call.args.length >= 2);
    }
  }
  assert.equal(expression('sizeof(@)').args[1].kind, 'type_form');
  assert.equal(expression('sizeof(touch())').args[1].kind, 'call');
  assert.equal(expression('sizeof').value, 'sizeof');
  assert.equal(expression(String.raw`box\sizeof`).kind, 'path');
});

test('offsetof keeps its written name; a dotted C door name stays one atom', () => {
  // semantics, C door: "The general `c.name` rule applies to `c.sizeof`"; the book names no bare offsetof form
  const cases = [['offsetof(Header length)', 'offsetof'], ['offsetof(Header; length)', 'offsetof'], ['c.offsetof(c.Header; length)', 'c.offsetof']];
  for (const [source, name] of cases) {
    const call = expression(source);
    assert.equal(call.args[0].value, name);
    assert.deepEqual(call.args.slice(1).map((arg) => arg.kind), ['name', 'name']);
    assert.equal(call.args[2].value, 'length');
  }
});

test('region splitting keeps empty slots and ignores nested separators', () => {
  assert.deepEqual(splitTopLevel(lex(';a;(b;c);')).map(spellings), [[], ['a'], ['(', 'b', ';', 'c', ')'], []]);
  assert.deepEqual(splitTopLevel(lex('a,(b,c);d'), new Set([',', ';'])).map(spellings), [
    ['a'], ['(', 'b', ',', 'c', ')'], ['d'],
  ]);
  rejects(() => splitTopLevel(lex('(a;b]')), /unmatched closing/);
});

test('unsupported expressions fail instead of accepting only a prefix', () => {
  for (const source of ['a b', '1 +', 'a[1)', 'a[]']) {
    assert.throws(() => expression(source));
  }
  // the book supports these: a power operator (semantics 6.1.1), a slice with a start and a stop (grammar: slices),
  // and a missing position between two semicolons (grammar 2.3, "Fields, segments and missing positions")
  for (const source of ['f(1;;2)', 'a[1:2]', 'a ** b']) {
    assert.doesNotThrow(() => expression(source));
  }
  rejects(() => parseExpression([]), /expected an expression/, '<input>', 1, 1);
  rejects(() => parseSource('(', ''), /missing/, '', 1, 1);
});
