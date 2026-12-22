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

ATOM = re.compile(r'^(\s*)atom "(.*)"$')
FRAME = re.compile(r'^(\s*)frame head="(.*)" body=structure fields=(\d+)$')
STRUCT = re.compile(r'^(\s*)(Square |MIX )?structure fields=(\d+)$')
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
        node, count = Node('struct', tag=m.group(2)), int(m.group(3))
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
    if t.kind == 'struct' and t.tag is None and len(t.children) == 1 and t.children[0].kind == 'atom':
        t = t.children[0]  # an operand group that holds one atom is its atom (EXPRESSION_GROUPING.md:157-167); a group holding a frame stays
    if t.kind == 'atom' and is_glued_unary(t.text):
        return glued_pointer(t.text), i + 1
    if t.kind == 'atom' and t.text in UNARY and getattr(t, 'hint', '') == 'prefix' or t.kind == 'atom' and t.text == '!':
        return prefix(tokens, i)
    if is_sign(t):
        raise Unsupported('the sign %r stands where an operand is: a unary or postfix sign (step 2)' % t.text)
    return t, i + 1


def glued_pointer(text):
    """`@x` is the prefix `@` on x; `x@` is the postfix `@` on x, the head `var@` (read of parser-set records 242, 926, 1100)."""
    if text.startswith('@'):
        name = text.lstrip('@')
        node = Node('atom', name)
        for _ in range(len(text) - len(name)):
            node = Node('frame', '@', children=[node])
        return node
    if text.endswith('@'):
        return Node('frame', 'var@', children=[Node('atom', text.rstrip('@'))])
    raise Unsupported('a pointer sign glued to a name, %r' % text)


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


def make_binary(op, left, right):
    if left.kind == 'atom' and right.kind == 'atom' and NUMBER.match(left.text) and NUMBER.match(right.text):
        if op in ('+', '-', '*'):
            return Node('atom', str(fold(op, int(left.text), int(right.text))))
        raise Unsupported('a known operation %r on numbers is not in step 1' % op)
    node = Node('frame', op)
    node.children = [left, right]
    return node


def parse_expr(tokens, i, minprec):
    left, i = operand(tokens, i)
    while i < len(tokens) and is_binary(tokens[i]) and BINARY[tokens[i].text][0] >= minprec:
        op = tokens[i].text
        prec, assoc, _ = BINARY[op]
        right, i = parse_expr(tokens, i + 1, prec if assoc == 'right' else prec + 1)
        left = make_binary(op, left, right)
    return left, i


def group_values(tokens):
    values, i = [], 0
    while i < len(tokens):
        node, i = parse_expr(tokens, i, 0)
        values.append(node)
    return values


def process(node):
    """Group the flat fields of every structure and frame; the groups inside are grouped first."""
    if node.kind in ('atom', 'other'):
        return node
    # a pointer sign glued to its name is the unary or postfix operation it spells (step 2): `@y`, `p@`
    node.children = [glued_pointer(c.text) if c.kind == 'atom' and is_glued_unary(c.text) else c for c in node.children]
    node.children = [process(c) if c.kind in ('struct', 'frame') else c for c in node.children]
    if any(is_sign(c) for c in node.children):
        if node.tag is not None:
            raise Unsupported('a sign inside a %s group (step 3)' % node.tag.strip())
        for c in node.children:
            if is_sign(c) and c.text not in BINARY and c.text not in UNARY:
                raise Unsupported('the sign %r is not in step 1 or 2' % c.text)
        node.children = group_values(node.children)
    if node.kind == 'frame':
        # a one-element group in the body of a frame is unwrapped in some records (arguments) and kept in others (an index
        # `x[...]`, a block on a continuation line, segments split by `;`): the flat dump does not tell which, so it is not judged
        if any(c.kind == 'struct' and c.tag is None and len(c.children) == 1 for c in node.children):
            raise Unsupported('a one-element group in the body of a frame: unwrapped or kept by the layout (sentence needed)')
    return node


def read_records(path):
    """Expected and read blocks of each marked record of the parser-set section."""
    lines = open(path, encoding='utf-8', errors='replace').read().split('\n')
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


def judge(expected, read, source=None):
    """('agree' | 'differ' | 'cannot judge' | 'refused by the Reader', reason, the grouped tree in the dump's form)."""
    if read and read[0].startswith('REFUSED'):
        return 'refused by the Reader', read[0], None
    tree, _ = parse_dump(expected, 0)
    atoms = [n for n in preorder(tree) if n.kind == 'atom' and n.text in ('+', '-')]
    if atoms:
        if source is None:
            return 'cannot judge', 'the source is needed for the spacing of + and -', None
        occurrences = {'+': [], '-': []}
        for m in re.finditer(r'[+\-]', source):
            occurrences[m.group(0)].append(sign_kind(source, m))
        for sign in '+-':
            wanted = [a for a in atoms if a.text == sign]
            if len(wanted) != len(occurrences[sign]):
                return 'cannot judge', 'the count of %r differs between the flat dump and the source (positions needed)' % sign, None
            for node, kind in zip(wanted, occurrences[sign]):
                node.hint = kind
        if any(getattr(a, 'hint', '') == 'glued' for a in atoms):
            return 'differ', 'the Reader reads a sign glued to its operand, an error by LMX_grammar 3.2 (x:=5, a-b)', None
    try:
        grouped = process(tree)
    except Unsupported as why:
        return 'cannot judge', str(why), None
    # a statement line whose one value is a named assignment with a name on the left is that assignment (the read of parser-set
    # record 1100); a group on the left (a group assignment, record 397) keeps its wrapper, and a group holding an atom keeps it (record 33)
    # OBSERVED in the reads, not yet a sentence: it holds for records with several statement lines (1100), not for a single one (406)
    grouped.children = [c.children[0] if len(grouped.children) > 1 and c.kind == 'struct' and c.tag is None and len(c.children) == 1
                        and c.children[0].kind == 'frame' and c.children[0].text == ':=' and c.children[0].children[0].kind != 'struct'
                        else c for c in grouped.children]
    out = []
    render(grouped, 0, out)
    if out == read:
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


def main(argv):
    run_out = argv[1]
    differ_show = int(argv[argv.index('--differ') + 1]) if '--differ' in argv else 0
    reference = argv[argv.index('--reference') + 1] if '--reference' in argv else None
    root = argv[argv.index('--root') + 1] if '--root' in argv else '.'
    paths = reference_paths(reference) if reference else {}
    recs = read_records(run_out)
    sums = collections.Counter()
    reasons = collections.Counter()
    refusals = collections.Counter()
    differ_list, unjudged, groupable, consistent = [], [], [], []
    for n in sorted(recs):
        expected, read = recs[n]
        if not any(ATOM.match(l) and is_sign(Node('atom', ATOM.match(l).group(2))) for l in expected):
            continue
        source = None
        if paths.get(n):
            try:
                source = open(root + '/' + paths[n], encoding='utf-8', errors='replace').read()
            except OSError:
                source = None
        verdict, why, out = judge(expected, read, source)
        sums[verdict] += 1
        if verdict == 'refused by the Reader':
            refusals[why.split(' ')[1]] += 1
            if glued_binary(expected, source):
                consistent.append(n)
            else:
                try:
                    process(parse_dump(expected, 0)[0])
                    groupable.append((n, why, paths.get(n)))
                except Unsupported:
                    pass
        elif verdict == 'cannot judge':
            reasons[why.split(' (')[0][:70]] += 1
            unjudged.append((n, why))
        elif verdict == 'differ':
            differ_list.append((n, why, out, read))
    total = sum(sums.values())
    print('operation records judged: %d' % total)
    print('agree: %d   differ: %d   refused by the Reader: %d   cannot judge: %d' % (sums['agree'], sums['differ'], sums['refused by the Reader'], sums['cannot judge']))
    for reason, count in reasons.most_common():
        print('  cannot judge, %d: %s' % (count, reason))
    for code, count in refusals.most_common():
        print('  refused by the Reader, %d: code %s' % (count, code))
    print('refused with a glued binary sign in the source (an error, LMX_grammar 3.2): %d' % len(consistent))
    print('refused, but the flat dump is a step 1 shape the oracle groups: %d' % len(groupable))
    for n, why, path in groupable[:int(argv[argv.index('--refusals') + 1]) if '--refusals' in argv else 0]:
        print('   record %d %s: %s' % (n, path, why[:80]))
    for n, why, out, read in differ_list[:differ_show]:
        print('--- differ, record %d: %s' % (n, why))
        if out is not None:
            print('oracle:')
            print('\n'.join(out))
        print('read:')
        print('\n'.join(read))


if __name__ == '__main__':
    main(sys.argv)
