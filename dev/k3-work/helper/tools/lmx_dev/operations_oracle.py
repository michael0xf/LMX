#!/usr/bin/env python3
r"""The oracle of the operations (helper, 22 December 2026).

Input: the output of a ReaderCheck run in which every record of the parser-set section is marked by a line `@ record N`,
written before the line `if: mode != 2U && ...` of tests/reader_check.lm2 (a diagnostic copy, made in /tmp, not shared).
From it the `expected:` block (the flat dump of the former parser) and the `read:` block (the Reader's graph) of each
record are taken, up to the line `records N` that ends the section.

What it does: for each record whose flat dump holds an operator sign, it groups the FLAT dump by the grammar, prints the
grouped tree in the dump's form, and compares it with the `read:` block. It opens no kernel source (operations.lm2 and
reader.lm2 are not read). A difference is not a failure until a sentence says who is wrong: the script reports agree,
differ, or cannot judge with the reason, and the sums.

Steps: 1 = binary signs and the named assignment (this file); 2 = unary and postfix; 3 = squares. A step is enabled
by the table below; a sign outside the enabled steps gives `cannot judge`.

How the input is made: in a copy of tests/reader_check.lm2 made in /tmp (not shared) insert, before the line
`                if: mode != 2U && ReaderCheck\record_to_int\rewritten(record) = 0` (16 spaces), the line
`                Platform\text_code\line("@ record" (cast: (int) record))`; run `fast_check_wsl.sh NAME TREE - reader_check` and
take `generations/acceptance/reader_check/run.out` of that run.

Usage: python operations_oracle.py RUN_OUT --reference tests/parser-set-reference.txt --root REPO [--differ N] [--refusals N]
"""
import collections
import re
import sys

# The binary table: sign -> (priority, associativity, the line the row comes from). Higher binds tighter.
BINARY = {
    ':=': (10, 'right', 'docs/spec/EXPRESSION_GROUPING.md:100 (section 5: LMX keeps the C relative order; assignment is the C assignment); html/LMX_grammar.en.md:728 (`x := 5`, `:=` recognized whole)'),
    '**=': (10, 'right', 'docs/spec/EXPRESSION_ALGORITHM.md:211 (`**=` keeps the low priority of assignment)'),
    '||': (30, 'left', 'docs/spec/EXPRESSION_GROUPING.md:100 (C order: logical or below and)'),
    '&&': (40, 'left', 'docs/spec/EXPRESSION_GROUPING.md:100 (C order); html/LMX_grammar.en.md:728 (`&&` recognized whole)'),
    '=': (80, 'left', 'docs/spec/ARRAY_EXPRESSIONS.en.md:53 (`=` is equality); docs/spec/EXPRESSION_GROUPING.md:100 (C order)'),
    '==': (80, 'left', 'docs/spec/EXPRESSION_GROUPING.md:100 (C order: equality)'),
    '!=': (80, 'left', 'docs/spec/EXPRESSION_GROUPING.md:100 (C order: equality)'),
    '<': (90, 'left', 'docs/spec/EXPRESSION_GROUPING.md:100 (C order: relational)'),
    '<=': (90, 'left', 'docs/spec/EXPRESSION_GROUPING.md:100 (C order: relational); html/LMX_grammar.en.md:728 (`<=` recognized whole)'),
    '>': (90, 'left', 'docs/spec/EXPRESSION_GROUPING.md:100 (C order: relational)'),
    '>=': (90, 'left', 'docs/spec/EXPRESSION_GROUPING.md:100 (C order: relational)'),
    '+': (100, 'left', 'docs/spec/EXPRESSION_GROUPING.md:100 (C order: additive below multiplicative)'),
    '-': (100, 'left', 'docs/spec/EXPRESSION_GROUPING.md:100 (C order: additive below multiplicative)'),
    '*': (110, 'left', 'docs/spec/EXPRESSION_ALGORITHM.md:201 (multiplication 110)'),
    '/': (110, 'left', 'docs/spec/EXPRESSION_GROUPING.md:100 (C order: same level as `*`)'),
    '%': (110, 'left', 'docs/spec/EXPRESSION_GROUPING.md:100 (C order: same level as `*`)'),
    '**': (131, 'right', 'docs/spec/EXPRESSION_ALGORITHM.md:201 (sys.priority("**") = 131, right binding)'),
    '::': (10, 'right', 'docs/spec/ARROW_EXAMPLES.md:63 (the priority of `::` is sys.priority(":="))'),
    '->': (100, 'left', 'docs/spec/ARROW_EXAMPLES.md:63 (the priority of `->` is sys.priority("+"))'),
}
# The unary table (step 2): the prefix sign and its priority. A prefix sign binds its operand at that priority or above.
UNARY = {
    '-': (130, 'docs/spec/EXPRESSION_ALGORITHM.md:201 (the threshold of the argument of unary + and -: 130)'),
    '+': (130, 'docs/spec/EXPRESSION_ALGORITHM.md:201 (the threshold of the argument of unary + and -: 130)'),
    '!': (140, 'docs/spec/EXPRESSION_ALGORITHM.md:201 (the threshold of the argument of !: 140)'),
}
# the kind of each sign in the source, set by judge(): 'binary' (spaced on both sides), 'prefix' (spaced before, adjoined to its
# operand: LMX_grammar 3.2 `1 +2` is a separate 1 and a unary +2), or 'glued' (an error: LMX_grammar 3.2 `a-b`)
SIGN_KIND = {}
SEPS = set()
FOLDS = 0

ATOM = re.compile(r'^(\s*)atom "(.*)"$')
FRAME = re.compile(r'^(\s*)frame head="(.*)" body=structure fields=(\d+)$')
STRUCT = re.compile(r'^(\s*)((?:MIX at \d+ |MIX |Square )?)structure fields=(\d+)$')
NUMBER = re.compile(r'^-?[0-9]+$')
IDENT = re.compile(r'^([A-Za-z_][A-Za-z_0-9]*|-?[0-9.]+|`.*`|".*"|\'.*\')$')


class Unsupported(Exception):
    """A shape this step does not judge; the text is the reason."""


class Node:
    def __init__(self, kind, text='', tag=None, children=None):
        self.kind = kind          # 'atom', 'frame', 'struct', 'other'
        self.text = text          # atom text, frame head, or the raw line of an other
        self.tag = tag            # 'Square ' / 'MIX ' / None for a struct
        self.children = children or []


def parse_dump(lines, i):
    """One node at lines[i]; its children follow it, as many as its `fields=N` says."""
    line = lines[i]
    m = ATOM.match(line)
    if m:
        return Node('atom', m.group(2)), i + 1
    m = FRAME.match(line)
    if m:
        node, count = Node('frame', m.group(2)), int(m.group(3))
    else:
        m = STRUCT.match(line)
        if not m:
            return Node('other', line.strip()), i + 1
        node, count = Node('struct', tag=(m.group(2) or None)), int(m.group(3))
    j = i + 1
    for _ in range(count):
        child, j = parse_dump(lines, j)
        node.children.append(child)
    return node, j


def render(node, depth, out):
    pad = '  ' * depth
    if node.kind == 'atom':
        out.append(pad + 'atom "%s"' % node.text)
    elif node.kind == 'frame':
        out.append(pad + 'frame head="%s" body=structure fields=%d' % (node.text, len(node.children)))
        for c in node.children:
            render(c, depth + 1, out)
    elif node.kind == 'struct':
        out.append(pad + '%sstructure fields=%d' % (node.tag or '', len(node.children)))
        for c in node.children:
            render(c, depth + 1, out)
    else:
        out.append(pad + node.text)


# The spellings that the flat dump writes as signs (LMX_grammar 3.2 and the sections on squares, paths and declarations).
# Other atoms with special characters (`p@`, `@x`, `a.Lib`, `:int`) are words, that is operands, and are not signs here.
SIGNS = set(BINARY) | {'!', '@', '?', ':', '::', '\\', '--', '++', '->', '.', '.:', '~', '<<', '>>', '<<=', '>>=',
                       '+=', '-=', '*=', '/=', '%=', '&=', '|=', '^='}


def is_sign(node):
    return node.kind == 'atom' and node.text in SIGNS


def is_operation_atom(text):
    """An atom that makes its record an operation for the oracle: a sign of the table, or any atom that is no word, no
    number and no quoted text (a pointer glued to a name, a head with a colon, a sign of a later step)."""
    if text in SIGNS:
        return True
    if NUMBER_LIKE.match(text) or re.match(r'^[A-Za-z_][A-Za-z_0-9]*$', text) or re.match(r'^(`.*`|".*"|\'.*\')$', text):
        return False
    return True


NUMBER_LIKE = re.compile(r'^-?[0-9][0-9.]*(e[+-]?[0-9]+)?$')
DOT_SIGN = re.compile(r'\.\.|(?:^|[\s(\[{,;:=])\.(?![0-9])', re.M)
NUMERAL_TOKEN = re.compile(r'(?<![A-Za-z_0-9.])(?:0[xX][0-9a-fA-F]+|0[oO][0-7]+|0[bB][01]+|\.?[0-9][0-9.]*(?:[eE][+-]?[0-9]+)?)(?![A-Za-z_0-9])')


def is_binary(node):
    return node.kind == 'atom' and node.text in BINARY and getattr(node, 'hint', 'binary') == 'binary'


def preorder(node):
    yield node
    for c in node.children:
        yield from preorder(c)


def unwrap(node):
    """A one-element group is the value it holds (EXPRESSION_GROUPING.md:157-167, section 9)."""
    while node.kind == 'struct' and node.tag is None and len(node.children) == 1:
        node = node.children[0]
    return node


def is_glued_unary(text):
    """`@y`, `p@`: a pointer sign glued to its name is a unary or postfix operation (LMX_grammar 3.2: a unary operation adjoins)."""
    return text != '@' and (text.startswith('@') or text.endswith('@'))


def operand(tokens, i):
    if i >= len(tokens):
        raise Unsupported('a sign without its right operand (an incomplete expression in the flat dump)')
    t = tokens[i]
    # a written group stays a Structure, whatever it holds (html/LMX_grammar.en.md:352); only a computed operation takes its value
    if t.kind == 'atom' and is_glued_unary(t.text):
        return glued_pointer(t.text), i + 1
    if t.kind == 'atom' and t.text in UNARY and getattr(t, 'hint', '') == 'prefix' or t.kind == 'atom' and t.text == '!':
        return prefix(tokens, i)
    if is_sign(t):
        raise Unsupported('the sign %r stands where an operand is: a unary or postfix sign (step 2)' % t.text)
    return t, i + 1


def glued_pointer(text):
    """`@x` is the prefix `@` on x; `x@` is the postfix `@` on x, the head `var@`; `@x@` is `(@x)@` (LMX_grammar 3.2)."""
    if re.search(r'[\[\]()]', text):
        raise Unsupported('a pointer sign glued to a closing bracket, %r: the postfix applies to the whole square (LMX_grammar 5.5)' % text)
    prefix = len(text) - len(text.lstrip('@'))
    postfix = len(text) - len(text.rstrip('@'))
    name = text.strip('@')
    if not name:
        raise Unsupported('a pointer sign without a name, %r' % text)
    node = Node('atom', name)
    for _ in range(prefix):
        node = Node('frame', '@', children=[node])
    for _ in range(postfix):
        node = Node('frame', 'var@', children=[node])
    return node


def prefix(tokens, i):
    """A prefix sign adjoining its operand: a numeral takes the sign (`-7` is one numeral, `+2` is 2), any other operand
    makes a frame with the sign as head (EXPRESSION_ALGORITHM.md:201, priorities 130 and 140)."""
    sign = tokens[i].text
    if i + 1 >= len(tokens):
        raise Unsupported('a prefix sign %r without its operand' % sign)
    nxt = tokens[i + 1]
    if nxt.kind == 'atom' and NUMBER.match(nxt.text):
        return Node('atom', ('-' + nxt.text) if sign == '-' else nxt.text), i + 2
    operand_node, j = parse_expr(tokens, i + 1, UNARY[sign][0])
    return Node('frame', sign, children=[operand_node]), j


def fold(op, a, b):
    return {'+': a + b, '-': a - b, '*': a * b}[op]


def known_number(node):
    """The numeral of a known operand: a numeral, or a written group that holds one (a group disappears with a computed operation)."""
    if node.kind == 'struct' and node.tag is None and len(node.children) == 1:
        node = node.children[0]
    if node.kind == 'atom' and NUMBER.match(node.text):
        return node.text
    return None


def make_binary(op, left, right):
    global FOLDS
    a, b = known_number(left), known_number(right)
    if a is not None and b is not None:
        if op in ('+', '-', '*'):
            FOLDS += 1
            return Node('atom', str(fold(op, int(a), int(b))))
        raise Unsupported('a known operation %r on numbers is not in step 1' % op)
    node = Node('frame', op)
    node.children = [left, right]
    return node


def is_question(node):
    return node.kind == 'atom' and node.text == '?'


def is_colon(node):
    return node.kind == 'atom' and node.text == ':'


def parse_expr(tokens, i, minprec):
    left, i = operand(tokens, i)
    while i < len(tokens):
        tok = tokens[i]
        if is_question(tok):
            # the conditional form (LMX_grammar 3.5, html/LMX_grammar.en.md:771-785): one Structure of three operands, the
            # condition and the two branches; its priority is the C conditional's (20, right-assoc) under the operators above
            if minprec > 20:
                break
            mid, j = parse_expr(tokens, i + 1, 0)
            if j >= len(tokens) or not is_colon(tokens[j]):
                raise Unsupported('a ? without its separate colon (LMX_grammar 3.5)')
            right, i = parse_expr(tokens, j + 1, 20)
            left = Node('frame', '?:', children=[left, mid, right])
            continue
        if is_binary(tok) and BINARY[tok.text][0] >= minprec:
            op = tok.text
            prec, assoc, _ = BINARY[op]
            right, i = parse_expr(tokens, i + 1, prec if assoc == 'right' else prec + 1)
            left = make_binary(op, left, right)
            continue
        break
    return left, i


def group_values(tokens):
    values, i = [], 0
    while i < len(tokens):
        node, i = parse_expr(tokens, i, 0)
        values.append(node)
    return values


def process(node, root=False):
    """Group the flat fields of every structure and frame; the groups inside are grouped first."""
    if node.kind in ('atom', 'other'):
        return node
    # a pointer sign glued to its name is the unary or postfix operation it spells (step 2): `@y`, `p@`
    node.children = [glued_pointer(c.text) if c.kind == 'atom' and is_glued_unary(c.text) else c for c in node.children]
    node.children = [process(c) if c.kind in ('struct', 'frame') else c for c in node.children]
    if node.kind == 'frame' and node.text.endswith('[') and (any(is_sign(c) for c in node.children) or node.children):
        raise Unsupported('an index square: whether the names denote an index, a slice or an operation decides (LMX_grammar 5.5)')
    if any(is_sign(c) for c in node.children):
        # a square group bounds its own region and the usual rules apply inside it (LMX_grammar 5.1); a MIX group is not judged
        if (node.tag or '').startswith('MIX'):
            raise Unsupported('a sign inside a MIX group: not in steps 1-3')
        for c in node.children:
            if is_sign(c) and c.text not in BINARY and c.text not in UNARY and c.text not in ('?', ':'):
                raise Unsupported('the sign %r is not in steps 1-3' % c.text)
        node.children = group_values(node.children)
    if (root or node.kind == 'frame') and node.tag is None:
        # html/LMX_grammar.en.md:412: a comma ends the expression; a segment whose fields group into one field is that field
        # (no anonymous Structure). html/LMX_grammar.en.md:400-404: a semicolon segment is an anonymous Structure in `(1; 2)`
        # and `f(1; 2)` whatever its fields: it stays a group
        if any(c.kind == 'struct' and c.tag is None and len(c.children) == 1 for c in node.children):
            if SEPS == {'comma'}:
                node.children = [c.children[0] if c.kind == 'struct' and c.tag is None and len(c.children) == 1 else c
                                 for c in node.children]
            elif SEPS in (set(), {'semicolon'}):
                pass
            else:
                raise Unsupported('the separators of the source mix a comma and a semicolon: positions needed')
    return node


def read_records(path):
    """Expected and read blocks of each marked record of the parser-set section."""
    lines = open(path, encoding='utf-8', errors='replace', newline='').read().replace('\r\n', '\n').split('\n')
    end = next((k for k, l in enumerate(lines) if l.startswith('records ')), len(lines))
    recs, cur, k = {}, None, 0
    while k < end:
        line = lines[k]
        if line.startswith('@ record '):
            cur, k = int(line.split()[2]), k + 1
            continue
        if line == 'expected:' and cur is not None:
            exp, read = [], []
            k += 1
            while k < end and lines[k] != 'read:':
                exp.append(lines[k])
                k += 1
            k += 1
            while (k < end and not lines[k].startswith('@ record') and lines[k] != 'expected:'
                   and not lines[k].startswith('tests/') and not lines[k].startswith('  not yet written, record')):
                read.append(lines[k])
                k += 1
            recs[cur] = (strip_empty(exp), strip_empty(read))
            continue
        k += 1
    return recs


def strip_empty(lines):
    while lines and lines[-1] == '':
        lines = lines[:-1]
    return lines


def has_sign(lines):
    return any(ATOM.match(l) and is_sign(Node('atom', ATOM.match(l).group(2))) for l in lines)


def spacing_unknown(expected, source):
    """True where a + or - stands in the flat dump and some occurrence in the source is not spaced on both sides."""
    if source is None:
        return False
    signs = {l for l in (ATOM.match(x).group(2) for x in expected if ATOM.match(x)) if l in ('+', '-')}
    for sign in signs:
        for m in re.finditer(re.escape(sign), source):
            before = source[m.start() - 1] if m.start() > 0 else ' '
            after = source[m.end()] if m.end() < len(source) else ' '
            if not (before in ' \t\n' and after in ' \t\n'):
                return True
    return False


OPERAND_POSITION = set(' \t\n([{,;:=')


def sign_kind(source, m):
    """binary: spaced on both sides; prefix: at an operand position (a space or an opening mark before it) and adjoined to
    its operand after it (LMX_grammar 3.2: `1 +2` is a unary +2); glued: anything else, an error."""
    before = source[m.start() - 1] if m.start() > 0 else ' '
    after = source[m.end()] if m.end() < len(source) else ' '
    if before in ' \t\n' and after in ' \t\n':
        return 'binary'
    if before in OPERAND_POSITION and after not in ' \t\n':
        return 'prefix'
    return 'glued'


def glued_binary(expected, source):
    """True where a binary sign of the table stands in the source with no space on a side: an error (LMX_grammar 3.2: `x:=5`, `a-b`)."""
    if source is None:
        return False
    signs = {ATOM.match(x).group(2) for x in expected if ATOM.match(x)} & set(BINARY)
    lines = source.split('\n')
    for sign in signs:
        for m in re.finditer(re.escape(sign), source):
            before = source[m.start() - 1] if m.start() > 0 else ' '
            after = source[m.end()] if m.end() < len(source) else ' '
            if before not in ' \t\n' or after not in ' \t\n':
                return True
            # a binary sign that opens a line deeper than the line before it does not continue the expression at the same level
            # (html/LMX_grammar.en.md:730: the next line stays at the same level), so it is an error
            row = source.count('\n', 0, m.start())
            here = lines[row]
            if here.lstrip().startswith(sign) and row > 0:
                prev = next((l for l in reversed(lines[:row]) if l.strip()), '')
                if len(here) - len(here.lstrip()) > len(prev) - len(prev.lstrip()):
                    return True
    return False


def sign_kinds(source):
    """The kinds that the source gives the signs + and - (see SIGN_KIND)."""
    kinds = {}
    for sign in ('+', '-'):
        seen = set()
        for m in re.finditer(re.escape(sign), source):
            before = source[m.start() - 1] if m.start() > 0 else ' '
            after = source[m.end()] if m.end() < len(source) else ' '
            space_before, space_after = before in ' \t\n', after in ' \t\n'
            if space_before and space_after:
                seen.add('binary')
            elif space_before:
                seen.add('prefix')
            else:
                seen.add('glued')
        kinds[sign] = seen
    return kinds


def separators(source):
    """Which separators the source holds, outside quoted text and backticked names."""
    stripped = re.sub(r'"[^"]*"|\'[^\']*\'|`[^`]*`', '', source or '')
    found = set()
    if ',' in stripped:
        found.add('comma')
    if ';' in stripped:
        found.add('semicolon')
    return found


def refusal_is_right(code, line, col, words, source):
    """A refusal is right when a grammar sentence makes the text an error (LMX_grammar 3.2:730: a binary sign glued to its
    operand, or a binary sign that opens a deeper line), the code is not 99 (not written yet), the words name the operations,
    and the refusal stands at the sign. The place is 1-based line and column."""
    if code == 99 or 'operations' not in words or source is None:
        return False
    lines = source.split('\n')
    places = set()
    for m in re.finditer(r'[+\-*/%<>=&|!:]+', source):
        if m.group(0) in BINARY and sign_kind(source, m) == 'glued':
            places.add((source.count('\n', 0, m.start()) + 1, m.start() - source.rfind('\n', 0, m.start())))
    for row, text in enumerate(lines, start=1):
        for m in re.finditer(r'[+\-*/%<>=&|!:]+', text):
            if m.group(0) in BINARY and text[:m.start()].strip() == '' and row > 1:
                prev = next((l for l in reversed(lines[:row - 1]) if l.strip()), '')
                if len(text) - len(text.lstrip()) > len(prev) - len(prev.lstrip()):
                    places.add((row, m.start() + 1))
    return (line, col) in places


def same_line(a, b):
    """Equal lines, or two atoms whose numerals have the same value: a free numeral is named by its spelling (html/LMX_semantics.en.md:199)."""
    if a == b:
        return True
    ma, mb = ATOM.match(a), ATOM.match(b)
    if not (ma and mb and ma.group(1) == mb.group(1)):
        return False
    try:
        from decimal import Decimal, InvalidOperation
        radix = re.match(r'^0([xXoObB])', ma.group(2)) or re.match(r'^0([xXoObB])', mb.group(2))
        if radix:
            base = {'x': 16, 'o': 8, 'b': 2}[radix.group(1).lower()]
            return int(ma.group(2), base) == int(mb.group(2), base)
        return Decimal(ma.group(2)) == Decimal(mb.group(2))
    except (InvalidOperation, ValueError):
        return False


def judge(expected, read, source=None, refusal=None):
    """('agree' | 'differ' | 'cannot judge' | 'refusal right' | 'refused by the Reader', reason, the grouped tree or None)."""
    global SEPS
    if refusal is not None:
        code, line, col, words = refusal
        if refusal_is_right(code, line, col, words, source):
            return 'refusal right', 'a glued or deeper-line binary sign, LMX_grammar 3.2:730; the words and the place agree', None
        return 'refused by the Reader', 'REFUSED %d %d:%d %s' % (code, line, col, words), None
    if read and read[0].startswith('REFUSED'):
        m = re.match(r'REFUSED (\d+) (\d+):(\d+) (.*)', read[0])
        if m:
            code, line, col, words = int(m.group(1)), int(m.group(2)), int(m.group(3)), m.group(4)
            if refusal_is_right(code, line, col, words, source):
                return 'refusal right', 'a glued or deeper-line binary sign, LMX_grammar 3.2:730; the words and the place agree', None
        return 'refused by the Reader', read[0], None
    tree, _ = parse_dump(expected, 0)
    if source is not None and DOT_SIGN.search(re.sub(r'"[^"]*"|\'[^\']*\'|`[^`]*`', '', source)):
        return 'cannot judge', 'a dot at an operand position or a doubled dot in the source: a sign of a later step', None
    spelled = False
    if source is not None:
        # the flat dump holds the canonical numerals; the Reader names a free numeral by its spelling (html/LMX_semantics.en.md:199),
        # so each numeral takes the spelling the source writes, in order, when the counts agree; otherwise only the values are compared
        spellings = [m.group(0) for m in NUMERAL_TOKEN.finditer(source)]
        slots = [n for n in preorder(tree) if n.kind == 'atom' and NUMBER_LIKE.match(n.text)]
        if len(spellings) == len(slots):
            for node, text in zip(slots, spellings):
                node.text = text
            spelled = True
    if any(n.kind == 'struct' and (n.tag or '').startswith('MIX') for n in preorder(tree)):
        return 'cannot judge', 'a MIX group (a mixed text, not in steps 1-3)', None
    atoms = [n for n in preorder(tree) if n.kind == 'atom' and n.text in ('+', '-')]
    if atoms:
        if source is None:
            return 'cannot judge', 'the source is needed for the spacing of + and -', None
        unquoted = re.sub(r'"[^"\n]*"|\'[^\'\n]*\'|`[^`\n]*`', lambda q: ' ' * len(q.group(0)), source)
        occurrences = {'+': [], '-': []}
        for m in re.finditer(r'[+\-]', unquoted):
            occurrences[m.group(0)].append(sign_kind(unquoted, m))
        for sign in '+-':
            wanted = [a for a in atoms if a.text == sign]
            if len(wanted) != len(occurrences[sign]):
                return 'cannot judge', 'the count of %r differs between the flat dump and the source (positions needed)' % sign, None
            for node, kind in zip(wanted, occurrences[sign]):
                node.hint = kind
        if any(getattr(a, 'hint', '') == 'glued' for a in atoms):
            return 'differ', 'the Reader reads a sign glued to its operand, an error by LMX_grammar 3.2 (x:=5, a-b)', None
    if any(is_question(n) for n in preorder(tree)) and source is not None:
        for m in re.finditer(r'[?]|:(?![=:])', source):
            if sign_kind(source, m) != 'binary':
                return 'cannot judge', 'a ? or a colon glued to its operand in the source: the Frame form of 3.5 (positions needed)', None
    SEPS = separators(source)
    try:
        grouped = process(tree, root=True)
    except Unsupported as why:
        return 'cannot judge', str(why), None
    out = []
    render(grouped, 0, out)
    if not spelled and any(re.search(r'[0-9][A-Za-z]$', n.text) for n in preorder(grouped) if n.kind == 'atom'):
        return 'cannot judge', 'a numeral with a suffix: its spelling is compared only with the source', None
    # (c) the one-element group of a comma's segment goes only where the source says so: without the source it is not judged
    if source is None and any(c.kind == 'struct' and c.tag is None and len(c.children) == 1 for c in grouped.children):
        return 'cannot judge', 'a one-element group at the top: the separators of the source are needed (LMX_grammar 412)', None
    same = (out == read) if spelled else (len(out) == len(read) and all(same_line(a, b) for a, b in zip(out, read)))
    if same:
        return 'agree', '', out
    return 'differ', 'the grouped tree and the read tree differ', out


def reference_paths(path):
    """Record number -> source path, from a reference file (`== record path-bytes expected-bytes ...`, then the path)."""
    data = open(path, 'rb').read()
    pos, paths = 0, {}
    while pos < len(data):
        nl = data.index(b'\n', pos)
        nums = [int(x) for x in data[pos:nl].decode('ascii')[3:].split()]
        start = nl + 1
        paths[nums[0]] = data[start:start + nums[1]].decode('utf-8')
        pos = start + nums[1] + nums[2]
    return paths


DUMP_LINE = re.compile(r'^(\s*)(structure fields=|Square structure fields=|MIX structure fields=|frame head=|atom |PositionalSkip|REFUSED)')


def dump_prefix(lines):
    """The lines of a dump: they stop at the first line that is not a node of a dump (the summary lines follow a dump)."""
    out = []
    for l in lines:
        if l == '':
            if out:
                break
            continue
        if not DUMP_LINE.match(l):
            break
        out.append(l)
    return out


def read_random(path):
    """The blocks of parser_random's output: `parser random mismatch`, then labelled lines (source, expected dump,
    actual dump, or the refusal's code, line, column and message)."""
    lines = open(path, encoding='utf-8', errors='replace', newline='').read().replace('\r\n', '\n').split('\n')
    starts = [k for k, l in enumerate(lines) if l == 'parser random mismatch']
    labels = ('source', 'seed', 'index', 'family of the source', 'expected dump', 'actual dump',
              'refusal code', 'refusal line', 'refusal column', 'refusal message')
    recs = []
    for idx, s in enumerate(starts):
        end = starts[idx + 1] if idx + 1 < len(starts) else len(lines)
        block = []
        for l in lines[s + 1:end]:
            if l.startswith('parser random:'):
                break
            block.append(l)
        reason = block[0] if block else ''
        values, cur = {}, None
        for l in block[1:]:
            if l.rstrip(':') in labels and (l in labels or l.endswith(':')):
                cur = l.rstrip(':')
                values.setdefault(cur, [])
            elif cur is not None:
                values[cur].append(l)
        expected = dump_prefix(values.get('expected dump', []))
        actual = dump_prefix(values.get('actual dump', []))
        source = '\n'.join(values.get('source', []))
        refusal = None
        if 'refusal code' in values:
            def first(key):
                return next((x for x in values.get(key, []) if x != ''), '')
            refusal = (int(first('refusal code') or 0), int(first('refusal line') or 0),
                       int(first('refusal column') or 0), first('refusal message'))
        recs.append({'key': idx, 'reason': reason, 'source': source, 'expected': expected,
                     'read': actual, 'refusal': refusal})
    return recs


def read_random_pairs(path):
    """The per-record pairs of parser_random's output: `@@MISMATCH`, `family N`, `expected:` and `read:` dumps. The generator
    prints a pair and the block of the same source (`source` and `expected dump`): a pair takes the source of the nearest
    block before it whose expected dump is the same text, and no source when no block holds that dump."""
    lines = open(path, encoding='utf-8', errors='replace', newline='').read().replace('\r\n', '\n').split('\n')
    stops = {'seed', 'expected dump', 'actual dump', 'expected:', 'read:', '@@MISMATCH', 'parser random mismatch', 'index',
             'refusal code', 'refusal line', 'refusal column', 'refusal message', 'family of the source'}
    blocks = []
    for s, l in enumerate(lines):
        if l == 'expected dump':
            e = s + 1
            stop_at = next((k for k in range(e, len(lines)) if lines[k] in stops or lines[k] == 'actual dump'), len(lines))
            dump = dump_prefix(lines[e:stop_at])
            src_start = next((k for k in range(s - 1, -1, -1) if lines[k] == 'source'), None)
            source = None
            if src_start is not None:
                text = []
                for x in lines[src_start + 1:s]:
                    if x in ('seed', 'index', 'family of the source', 'expected dump', 'parser random mismatch'):
                        break
                    text.append(x)
                source = '\n'.join(text).rstrip('\n')
            blocks.append((s, dump, source))
    starts = [k for k, l in enumerate(lines) if l == '@@MISMATCH']
    pairs = []
    for idx, s in enumerate(starts):
        end = starts[idx + 1] if idx + 1 < len(starts) else len(lines)
        block = lines[s + 1:end]
        family = next((l.split()[1] for l in block if l.startswith('family ')), '')
        expected, read = [], []
        if 'expected:' in block and 'read:' in block:
            e = block.index('expected:')
            r = block.index('read:')
            expected = dump_prefix(block[e + 1:r])
            read = dump_prefix(block[r + 1:])
        source = None
        for pos, dump, text in reversed(blocks):
            if pos < s and dump == expected and text is not None:
                source = text
                break
        pairs.append({'key': '%s#%d' % (family, idx), 'expected': expected, 'read': read,
                      'source': source, 'refusal': None, 'reason': ''})
    return pairs


def first_difference(expected, read):
    """The kind of the first line where an expected dump and a read dump part."""
    if not read:
        return 'no graph read (refused or empty)'
    for a, b in zip(expected, read):
        if a == b:
            continue
        ma, mb = ATOM.match(a), ATOM.match(b)
        if ma and mb and same_line(a, b):
            return 'numeral spelling'
        if ma and mb:
            return 'atom text'
        if (ma is None) != (mb is None):
            return 'atom against group or frame'
        if 'frame head=' in a and 'frame head=' in b:
            return 'frame head'
        if 'structure fields=' in a and 'structure fields=' in b:
            return 'group field count'
        return 'other shape'
    return 'length only'


def main(argv):
    run_out = argv[1]
    differ_show = int(argv[argv.index('--differ') + 1]) if '--differ' in argv else 0
    reference = argv[argv.index('--reference') + 1] if '--reference' in argv else None
    root = argv[argv.index('--root') + 1] if '--root' in argv else '.'
    paths = reference_paths(reference) if reference else {}
    text = open(run_out, encoding='utf-8', errors='replace', newline='').read().replace('\r\n', '\n')
    items = []
    if '@@MISMATCH' in text:
        items = [(r['key'], r) for r in read_random_pairs(run_out)]
    elif 'parser random mismatch' in text:
        items = [(r['key'], r) for r in read_random(run_out)]
    else:
        for n, (expected, read) in sorted(read_records(run_out).items()):
            source = None
            if paths.get(n):
                try:
                    source = open(root + '/' + paths[n], encoding='utf-8', errors='replace', newline='').read().replace('\r\n', '\n')
                except OSError:
                    source = None
            items.append((n, {'source': source, 'expected': expected, 'read': read, 'refusal': None,
                              'reason': ''}))
    sums = collections.Counter()
    reasons = collections.Counter()
    differ_list = []
    for key, r in items:
        expected = r['expected']
        if not any(ATOM.match(l) and is_operation_atom(ATOM.match(l).group(2)) for l in expected):
            continue
        if r['reason'].startswith('no diagnostic record'):
            sums['cannot judge'] += 1
            reasons['no record of the parser for this source'] += 1
            continue
        verdict, why, out = judge(expected, r['read'], r['source'], r['refusal'])
        if verdict == 'refused by the Reader':
            sums['cannot judge'] += 1
            sums['refused'] += 1
            reasons['refusal not right: ' + why.split(' ', 1)[0] + ' by its words, place or code (see the sentence)'] += 1
            continue
        if verdict == 'cannot judge':
            sums['cannot judge'] += 1
            reasons[why[:90]] += 1
            continue
        sums[verdict] += 1
        if verdict == 'differ':
            differ_list.append((key, why, out, r['read']))
    if '@@MISMATCH' in text:
        print('pairs of the run: %d   operations judged: %d   not judged as operations: %d' % (len(items), sums['agree'] + sums['differ'] + sums['refusal right'] + sums['cannot judge'], len(items) - (sums['agree'] + sums['differ'] + sums['refusal right'] + sums['cannot judge'])))
    print('operation records judged: %d' % (sums['agree'] + sums['differ'] + sums['refusal right'] + sums['cannot judge']))
    print('agree: %d   refusal right: %d   differ: %d   cannot judge: %d' % (
        sums['agree'], sums['refusal right'], sums['differ'], sums['cannot judge']))
    for reason, count in reasons.most_common():
        print('  cannot judge, %d: %s' % (count, reason))
    for key, why, out, read in differ_list[:differ_show]:
        print('--- differ, record %s: %s' % (key, why))
        if out is not None:
            print('oracle:')
            print('\n'.join(out))
        print('read:')
        print('\n'.join(read))


if __name__ == '__main__':
    main(sys.argv)


