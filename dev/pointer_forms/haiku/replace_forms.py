#!/usr/bin/env python3
"""Phase B of FABLE-OPUS-POINTER-FORMS-20261201-01: the mass replacement of the withdrawn
pointer forms by the norm (haiku, 1 Dec 2026). It runs on a DRY copy only.

The rules, the lists and the decisions are in REPLACE-FORMS-README.md next to this file.
A line changes only when every type word it names is on the concrete list. Any other word is a
flag, grouped by the word, for a person to decide. Nothing is guessed.

  python -I dev/pointer_forms/haiku/replace_forms.py --selftest
  python -I dev/pointer_forms/haiku/replace_forms.py            (writes build2/haiku-pf-dry)

Writes go only to --dst (inside build2/, which .gitignore covers; it is removed and rebuilt on
each run), to --report-dir (inside dev/pointer_forms/) and to --lines (inside build2/).
The tracked files of the repository are read through git only.
"""
import argparse
import collections
import csv
import os
import re
import shutil
import subprocess
import sys
import threading

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, '..', '..', '..'))
REV = 'main'
DOCS = ('docs/',)
DEV = ('dev/',)
DERIVED = ('tests/doc_examples/', 'tests/spec_revision_examples/', 'tests/draft_examples/')
FROZEN = ('steps/handoff/', 'steps/witnesses/')  # frozen records; steps/witnesses are HISTORY (Opus, 1 Dec)
HIST = re.compile(r'(^|/)history', re.I)
OVERLAY = re.compile(r'(^|/)(overlay|live)[^/]*/', re.I)

# The void type and C's void are the universal base (Opus, 1 Dec): a type of these kinds leaves only its marks.
VOIDS = ('void', 'c.void')
TY = r'[A-Za-z_]\w*(?:\.\w+)*'
PFX = r'(@+|\[\d*\])'
# any count of marks (Opus, 1 Dec: one rule at any depth)
POST = re.compile(r'(?<![\w.@])(' + TY + r')(@+)(?![\w@])')
PREF = re.compile(r'(?<![\w.@])(@+):(\s*)(' + TY + r')(?:(\s+)(' + TY + r'))?')
# @(N)T with N a digit: N marks in front of T (Opus, 1 Dec)
DEPTH = re.compile(r'(?<![\w.])@\((\d+)\)(' + TY + r')(?![\w.])')
HEAD_DECL = re.compile(r'(?<![\w.@])(' + TY + r')(@{0,2}):\s*([A-Za-z_]\w*)')
VOID_VAL = re.compile(r'(?<![\w.@])(@+):(\s*)([A-Za-z_]\w*)(\s+)(?:void|c\.void)(\s+)([A-Za-z_]\w*)(?![\w.:])')
VOID_NAME = re.compile(r'(?<![\w.@])(@+):(\s*)(?:void|c\.void)(\s+)([A-Za-z_]\w*)(?![\w.:])(?:(\s+)([A-Za-z_]\w*)(?![\w.:]))?')
# a c.X word in a type position is a C door type (Opus (8)): postfix, cast, type after a name, result of a head
C_TYPE_POS = (re.compile(r'(?<![\w.])c\.(\w+)@+'), re.compile(r'\(cast:\s*\(\s*(?:const:\s*)?c\.(\w+)(?![\w.(])'),
              re.compile(r'@+:\s*[A-Za-z_]\w*\s+c\.(\w+)(?![\w.(\[\\:])'),
              re.compile(r'^(?:fn|sub):.*\)\s*(?:const:\s*)?c\.(\w+)(?![\w.(])'),
              # Opus (b), 1 Dec: a group after a mark only ever counts; the old form holding only the type, or the type
              # and a name, converts to the base, so the C door type in it joins the list
              re.compile(r'(?<![\w.])@+\(\s*c\.(\w+)(?:\s+\w+)?\s*\)'),
              # a group before a mark holding only the type converts to the base (R10): (c.X)@: p
              re.compile(r'\(\s*c\.(\w+)\s*\)(?=@+\s*:)'))
CALL_C = re.compile(r'(?<![\w.])(c\.\w+)\(')


def is_name_word(w):
    """A plain identifier (no dots) that can be a declared name."""
    return re.fullmatch(r'[A-Za-z_]\w*', w) is not None
GROUP_AFTER = re.compile(r'(?<![\w.])' + PFX + r'\((' + TY + r'|\d+)\)')
GROUP_BEFORE = re.compile(r'\((' + TY + r')\)' + PFX + r'(?=\s*:)')
GROUP_NAMED = re.compile(r'(?<![\w.])' + PFX + r'\((' + TY + r')\s+(\w+)((?:\s+[^()]+)?)\)(?!\w)')
GROUP_OTHER = re.compile(r'(?<![\w.])' + PFX + r'\(([^()]+)\)')
ARITH = re.compile(r'[\d\s+\-*/]+')
# the type of a cast, at any nesting of type groups: (cast: (const: (T@)) x) (Opus, 1 Dec: the postfix-cast rule applies at any depth)
CAST_CTX = re.compile(r'\(cast:\s*(?:\((?:const:\s*)?)+$')
SIZEOF_CTX = re.compile(r'sizeof\($')
HEAD = re.compile(r'\s*(fn|sub):')
VALUE_NEXT = ('(', '[', '\\')

# The lists. CONCRETE is filled by build_lists from git; the others are fixed here.
CONCRETE = {}
REMOVED_CALLED = []
ROLE = {
    'value': 'design section 3: "@: name value" is kept',
    'Model': 'TYPE_DECLARATION_FORMS section 3: "@: model Model", Model supplies the target',
    'Resource': 'TYPE_DECLARATION_FORMS section 3: "@: resource Resource", Resource supplies the target',
}
ROLE_TYPES = {'Model', 'Resource'}   # requirement names that stand for a type in a group, cast or result
SIZE_WORDS = {
    'N': 'TYPE_DECLARATION_FORMS section 6: [](N)T and @(N)T, a dynamic count',
    'sizes': 'TYPE_DECLARATION_FORMS section 6: [](sizes)T, a sizes form',
}

# The withdrawn spellings are described in words here and in reports; the norm forms are written in code.
RULE_TABLE = [
    ('R1', 'postfix mark on the type of a declaration moves to the front of the type: `@T: name v`, `@@T: name v` (a double mark gives `@@T`)', 'design section 3, row 1'),
    ('R2', 'postfix mark on a type inside a cast moves to the front: `(cast: (@T) x)`; also inside a constant-qualified cast', 'design section 3, row 2'),
    ('R2b', 'two-argument cast: the type moves to the norm form, void is dropped: `(cast: (@T) x)`, `(cast: (@) x)`, `(cast: (@@T) x)`', 'Opus decision 1'),
    ('R3', 'postfix mark on a type inside sizeof moves to the front: `sizeof(@T)`', 'design section 3, row 3 (after R1)'),
    ('R4', 'postfix mark on a function result type (paren depth 0 of a fn: or sub: head) moves to the front: `@T`', 'design section 3, row 4; Opus decision 3'),
    ('R5', 'a type after the name, followed by a value, moves in front of the name: `@T: name v` (T on the list)', 'design section 3, row 5'),
    ('R6', 'a type after the name at statement end moves in front of the name: `@T: name` (T on the list)', 'design section 3, row 6'),
    ('R7', 'a formal with a type after the name, inside a group: `(@T: p)` (T on the list)', 'design section 3, row 7'),
    ('R8', 'a result type at paren depth 0 of a head moves to the norm form: `@T`; void gives `@`', 'design section 3, row 8; Opus decision 1'),
    ('R9', 'void after the name is dropped, the value stays: `@: name v`', 'design section 3, row 9'),
    ('R10', 'no grouped base: a type in parentheses before a mark, or in a group after a prefix, moves to the norm form: `@@T: n`, `[]T: n`, `@T`, `[]T`, `@`', 'Opus decision 0'),
    ('R11', 'a group after a prefix holding a type and a name moves to the norm form: `@T: n`, `[]T: n`', 'Opus decision 0'),
    ('R12', 'type before the name, single prefix: `@T: name v` (T on the list)', 'Opus (a)'),
    ('R12v', 'void before the name, single prefix: `@: name v`; the value after the name is held from the type rules', 'Opus (a), (b)'),
    ('R5d', 'R5 for the double prefix: `@@T: name v` (T on the list); the same mechanism as R5', 'the same rule as R5 (Opus to confirm)'),
    ('R6d', 'R6 for the double prefix: `@@T: name` (T on the list)', 'the same rule as R6 (Opus to confirm)'),
    ('R7d', 'R7 for the double prefix: `(@@T: p)` (T on the list)', 'the same rule as R7 (Opus to confirm)'),
    ('R9d', 'R9 for the double prefix: void after the name dropped: `@@: name v`', 'the same rule as R9 (Opus to confirm)'),
    ('R12d', 'type before the name, double prefix: `@@T: name v` (T on the list)', 'Opus (b)'),
    ('R12dv', 'void before the name, double prefix: `@@: name v`', 'Opus (b)'),
    ('R13', 'a digit count after a single mark (a depth count in a group after the mark) becomes N marks: `@@T` for N = 2', 'Opus, 1 Dec (depth is a count of marks)'),
]

R_POST_TRIPLE = 'postfix mark, three marks on a type (not in the table)'
R_POST_OTHER = 'postfix mark in another context (not in the table)'
R_POST_NOTLIST = 'postfix type not on the concrete list'
R_DOUBLE = 'double prefix, word after the name not on the list'
R_TRIPLE = 'triple prefix (not in the table)'
R_DEPTH_NOTLIST = 'depth count after a mark, type not on the list (not changed)'
R_CAST2 = '2-argument cast, word not on the list (not changed)'
R_RESULT_NOTLIST = 'result type in a head, word not on the list (not changed)'
R_TBN = 'type before the name, no name follows it (not changed)'
R_CAPNAME = 'capitalised word first (a name or a type?): type or role?'
R_CNOT = 'c.X word not on the concrete list'
R_CAPWORD = 'capitalised word after the name, not on the list: type or role?'
R_GROUP_NOTLIST = 'group after or before a prefix: word not on the list and not a size word'
K_ROLE = 'role word after the name (value, Model, Resource)'
K_CALL = 'value expression after the name (call, path or index)'
K_LOWER = 'lowercase word after the name: value (inventory-B rule)'
K_UNTYPED = 'untyped reference @: name or @@: name'
K_RANK = 'rank or depth digits in a count group (an array count, or a depth count left unchanged)'
K_SIZE = 'size word in a group: [](N)T, [](sizes)T'
K_GROUP_NAME = 'lowercase name in a group after a mark: a compact Frame or a count name (Opus (c), 1 Dec)'
K_UNIVERSAL = 'a reference named by a type-like word, a value or nothing after it: the universal form (Opus (d), 1 Dec)'
H_CARRAY = 'c.array line (decided after the inventory)'
R_GROUP_LEFT = 'line left unchanged: a group after a prefix that is not a count would remain'
CAPITAL_REASONS = (R_POST_NOTLIST, R_CAPWORD, R_CAPNAME, R_CNOT, R_CAST2, R_RESULT_NOTLIST, R_DOUBLE, R_TBN,
                   R_GROUP_NOTLIST)


def code_spans(line):
    """Spans of a line outside string literals and outside a # comment."""
    spans = []
    i, n, start = 0, len(line), 0
    while i < n:
        ch = line[i]
        if ch == '"':
            if i > start:
                spans.append((start, i))
            j = i + 1
            while j < n and line[j] != '"':
                j += 2 if line[j] == '\\' else 1
            i = j + 1
            start = min(i, n)
            continue
        if ch == '#':
            if i > start:
                spans.append((start, i))
            return spans
        i += 1
    if start < n:
        spans.append((start, n))
    return spans


def paren_depth(text):
    total = 0
    for a, b in code_spans(text):
        seg = text[a:b]
        total += seg.count('(') - seg.count(')')
    return total


GROUP_OPEN = re.compile(r'(?<![\w.])(@@|@|\[\d*\])\(')


def group_spans(text):
    """Each group after a prefix in the text, as (index after its open parenthesis, index of its close or None)."""
    spans = []
    for m in GROUP_OPEN.finditer(text):
        i, depth, j = m.end(), 1, m.end()
        while j < len(text) and depth:
            if text[j] == '(':
                depth += 1
            elif text[j] == ')':
                depth -= 1
            j += 1
        spans.append((i, j - 1 if depth == 0 else None))
    return spans


def group_is_count(body):
    """A group after a prefix is kept only as a count: a number or arithmetic, a size word, or one path token
    (an address such as A\\x). Opus (e): converted output never keeps any other group after a prefix."""
    c = body.strip()
    if c.isdigit() or ARITH.fullmatch(c) or c in SIZE_WORDS or re.fullmatch(r'[\w.]+(?:\\[\w\[\].]+)+', c):
        return True
    # a lowercase name first, not a call: the compact Frame or a count name (Opus (c), 1 Dec)
    if re.match(r'[a-z_]\w*(?![\w.(])', c):
        return True
    # a count expression: a name, or a call with no arguments, possibly in parentheses (Opus (3), 1 Dec)
    if re.fullmatch(r'\(*\s*[a-z_]\w*(?:\(\))?\s*\)*', c):
        return True
    # a nested count group, such as the inner group of an array of a count name
    return re.fullmatch(r'(?:@+|\[\d*\])\(\s*[a-z_]\w*\s*\)', c) is not None


def group_problem(text):
    """True when code in the text has a group after a prefix that is not a count, at any nesting."""
    for a, b in code_spans(text):
        seg = text[a:b]
        for i, close in group_spans(seg):
            if close is None or not group_is_count(seg[i:close]):
                return True
    return False


def count_forms(line):
    total = 0
    for a, b in code_spans(line):
        seg = line[a:b]
        total += len(POST.findall(seg)) + len(PREF.findall(seg))
    return total


def one_pass(seg, depth0, is_head):
    flags, keeps, fired = [], [], []

    def depth_at(s, pos):
        return depth0 + s[:pos].count('(') - s[:pos].count(')')

    def group_after_cb(m):
        pfx, cont = m.group(1), m.group(2)
        if cont.isdigit():
            keeps.append((K_RANK, cont))
            return m.group(0)
        if cont in VOIDS:
            fired.append('R10')
            return pfx
        if cont in CONCRETE or cont in ROLE_TYPES:
            fired.append('R10')
            return pfx + cont
        if cont in SIZE_WORDS:
            keeps.append((K_SIZE, cont))
            return m.group(0)
        if re.fullmatch(r'[a-z_]\w*', cont):
            keeps.append((K_GROUP_NAME, cont))
            return m.group(0)
        flags.append((R_GROUP_NOTLIST, cont))
        return m.group(0)

    def group_before_cb(m):
        cont, pfx = m.group(1), m.group(2)
        if cont in VOIDS:
            fired.append('R10')
            return pfx
        if cont in CONCRETE or cont in ROLE_TYPES:
            fired.append('R10')
            return pfx + cont
        if re.fullmatch(r'[a-z_]\w*', cont):
            keeps.append((K_GROUP_NAME, cont))
            return m.group(0)
        flags.append((R_GROUP_NOTLIST, cont))
        return m.group(0)

    def group_named_cb(m):
        # a type and a name, and a value after the name when there is one (the value is kept as it is)
        pfx, typ, name, rest = m.group(1), m.group(2), m.group(3), m.group(4)
        if typ in CONCRETE or typ in ROLE_TYPES:
            fired.append('R11')
            return pfx + typ + ': ' + name + rest
        flags.append((R_GROUP_NOTLIST, typ))
        return m.group(0)

    def post_cb(m):
        t, ats = m.group(1), m.group(2)
        s = m.string
        after = s[m.end():]
        if after.startswith(':'):
            rule = 'R1'
        elif SIZEOF_CTX.search(s[:m.start()]):
            rule = 'R3'
        elif CAST_CTX.search(s[:m.start()]):
            rule = 'R2'
        elif is_head and depth_at(s, m.start()) == 0:
            rule = 'R4'
        else:
            flags.append((R_POST_OTHER, t + ' (postfix, %d marks)' % len(ats)))
            return m.group(0)
        if t in VOIDS:
            fired.append(rule)
            return ats
        if t not in CONCRETE:
            flags.append((R_POST_NOTLIST, t))
            return m.group(0)
        fired.append(rule)
        return ats + t

    def cast_or_result(name, marks, rule, reason, m):
        if name in VOIDS:
            fired.append(rule)
            return marks
        if name in CONCRETE or name in ROLE_TYPES:
            fired.append(rule)
            return marks + name
        flags.append((reason, name))
        return m.group(0)

    def pref_cb(m):
        marks = m.group(1)
        dbl = len(marks) >= 2
        ws2, name, w2 = m.group(2), m.group(3), m.group(5)
        s = m.string
        if w2 is None:
            if CAST_CTX.search(s[:m.start()]):
                return cast_or_result(name, marks, 'R2b', R_CAST2, m)
            if is_head and depth_at(s, m.start()) == 0:
                return cast_or_result(name, marks, 'R8', R_RESULT_NOTLIST, m)
            keeps.append((K_UNTYPED, marks + ': ' + name))
            return m.group(0)
        nx_w2 = s[m.end():m.end() + 1]
        name_w2 = is_name_word(w2) and nx_w2 not in VALUE_NEXT and w2 not in VOIDS and w2 not in CONCRETE
        if dbl:
            if name_w2 and name not in VOIDS and name in CONCRETE:
                fired.append('R12d')
                return marks + name + ':' + ws2 + w2
            if name_w2 and name in VOIDS:
                fired.append('R12dv')
                return marks + ':' + ws2 + w2
            if name in CONCRETE or name in VOIDS:
                flags.append((R_TBN, name + ' ' + w2))
                return m.group(0)
            if name[:1].isupper() and name not in ROLE:
                flags.append((R_CAPNAME, name))
                return m.group(0)
            nx = s[m.end():m.end() + 1]
            if w2 in VOIDS:
                fired.append('R9d')
                return marks + ':' + ws2 + name
            if w2 in CONCRETE:
                if nx in VALUE_NEXT:
                    keeps.append((K_CALL, w2))
                    return m.group(0)
                rest = s[m.end():].strip()
                if rest.startswith((')', ';')) and depth_at(s, m.start()) > 0:
                    rule = 'R7d'
                elif rest == '' or rest.startswith(';'):
                    rule = 'R6d'
                else:
                    rule = 'R5d'
                fired.append(rule)
                return marks + w2 + ':' + ws2 + name
            if w2 in ROLE:
                keeps.append((K_ROLE, w2))
                return m.group(0)
            if nx in VALUE_NEXT:
                keeps.append((K_CALL, w2))
                return m.group(0)
            if w2.startswith('c.'):
                flags.append((R_CNOT, w2))
                return m.group(0)
            if w2[:1].isupper():
                flags.append((R_DOUBLE, w2))
                return m.group(0)
            keeps.append((K_LOWER, w2))
            return m.group(0)
        if name_w2 and name in CONCRETE:
            fired.append('R12')
            return marks + name + ':' + ws2 + w2
        if name_w2 and name in VOIDS:
            fired.append('R12v')
            return marks + ':' + ws2 + w2
        if name in CONCRETE or name in VOIDS:
            if w2 in CONCRETE or nx_w2 in VALUE_NEXT:
                # Opus (d), 1 Dec: a reference named by a type-like word, with a value or nothing after it
                keeps.append((K_UNIVERSAL, name))
                return m.group(0)
            flags.append((R_TBN, name + ' ' + w2))
            return m.group(0)
        if name[:1].isupper() and name not in ROLE:
            flags.append((R_CAPNAME, name))
            return m.group(0)
        nx = s[m.end():m.end() + 1]
        if w2 in VOIDS:
            fired.append('R9')
            return marks + ':' + ws2 + name
        if w2 in CONCRETE:
            if nx in VALUE_NEXT:
                keeps.append((K_CALL, w2))
                return m.group(0)
            rest = s[m.end():].strip()
            if rest.startswith((')', ';')) and depth_at(s, m.start()) > 0:
                rule = 'R7'
            elif rest == '' or rest.startswith(';'):
                rule = 'R6'
            else:
                rule = 'R5'
            fired.append(rule)
            return marks + w2 + ':' + ws2 + name
        if w2 in ROLE:
            keeps.append((K_ROLE, w2))
            return m.group(0)
        if nx in VALUE_NEXT:
            keeps.append((K_CALL, w2))
            return m.group(0)
        if w2.startswith('c.'):
            flags.append((R_CNOT, w2))
            return m.group(0)
        if w2[:1].isupper():
            flags.append((R_CAPWORD, w2))
            return m.group(0)
        keeps.append((K_LOWER, w2))
        return m.group(0)

    def depth_cb(m):
        # @(N)T with N a digit: N marks in front of T (Opus, 1 Dec); other counts stay
        n, t = int(m.group(1)), m.group(2)
        if n < 1 or n > 9:
            return m.group(0)
        if t in VOIDS:
            fired.append('R13')
            return '@' * n
        if t in CONCRETE or t in ROLE_TYPES:
            fired.append('R13')
            return '@' * n + t
        flags.append((R_DEPTH_NOTLIST, t))
        return m.group(0)

    new = DEPTH.sub(depth_cb, seg)
    new = GROUP_BEFORE.sub(group_before_cb, new)
    new = GROUP_NAMED.sub(group_named_cb, new)
    new = GROUP_AFTER.sub(group_after_cb, new)
    # every group after a prefix that is still not a count is flagged, nested or not (balanced parentheses)
    for i, close in group_spans(new):
        body = new[i:close] if close is not None else new[i:i + 40]
        if close is None or not group_is_count(body):
            flags.append((R_GROUP_NOTLIST, (body.split() or [''])[0]))
    new = POST.sub(post_cb, new)
    new = PREF.sub(pref_cb, new)
    return new, fired, flags, keeps


def protect_void_values(seg, fired, held):
    """A word after a removed void type is a value (void is the universal base; Opus (a), (b)). It is held out of
    the type rules while the span is rewritten, so the next pass does not read it as a type after the name."""
    if 'vzprot' in seg:
        return seg

    def hold(word):
        if word[:1].isupper() and word not in CONCRETE:
            held.append(word)
            return 'vzprot%dq' % (len(held) - 1)
        return word

    def val_cb(m):
        # groups: 1 prefix, 2 space after the colon, 3 name, 4 space before void, 5 space after void, 6 value
        fired.append('R9' if len(m.group(1)) == 1 else 'R9d')
        return m.group(1) + ':' + m.group(2) + m.group(3) + m.group(5) + hold(m.group(6))

    def name_cb(m):
        # groups: 1 prefix, 2 space after the colon, 3 space after void, 4 name, 5 space before value, 6 value
        fired.append('R12v' if len(m.group(1)) == 1 else 'R12dv')
        tail = m.group(5) + hold(m.group(6)) if m.group(6) is not None else ''
        return m.group(1) + ':' + m.group(2) + m.group(4) + tail

    seg = VOID_VAL.sub(val_cb, seg)
    return VOID_NAME.sub(name_cb, seg)


def restore_void_values(seg, held):
    return re.sub(r'vzprot(\d+)q', lambda m: held[int(m.group(1))], seg)


def transform_span(seg, depth0, is_head):
    """Rewrite one code span to its fixpoint. Flags and keeps come from the last pass,
    where the span no longer changes, so they describe the final text."""
    fired_all = []
    held = []
    seg = protect_void_values(seg, fired_all, held)
    for _ in range(8):
        new, fired, flags, keeps = one_pass(seg, depth0, is_head)
        fired_all.extend(fired)
        if new == seg:
            return restore_void_values(seg, held), fired_all, flags, keeps
        seg = new
    raise RuntimeError('no fixpoint within 8 passes: ' + seg[:100])


def handle_line(line):
    """Return (new_line, info). info is None for comments and plain lines."""
    if line.lstrip().startswith('#'):
        return line, None
    if 'c.array' in line:
        return line, {'held': 'c.array', 'forms': count_forms(line)}
    is_head = HEAD.match(line) is not None
    pieces, pos = [], 0
    fired, flags, keeps = [], [], []
    for a, b in code_spans(line):
        pieces.append(line[pos:a])
        depth0 = paren_depth(''.join(pieces))
        new, f, fl, kp = transform_span(line[a:b], depth0, is_head)
        pieces.append(new)
        pos = b
        fired.extend(f)
        flags.extend(fl)
        keeps.extend(kp)
    pieces.append(line[pos:])
    new_line = ''.join(pieces)
    if new_line != line and group_problem(new_line):
        # Opus (e): converted output never keeps a group after a prefix that is not a count. Such a line stays.
        return line, {'held': None, 'head': is_head, 'fired': [], 'flags': flags + [(R_GROUP_LEFT, 'line')],
                      'keeps': keeps}
    return new_line, {'held': None, 'head': is_head, 'fired': fired, 'flags': flags, 'keeps': keeps}


def folder_of(path):
    parts = path.split('/')
    if parts[0] in ('dev', 'steps', 'selfbuild', 'tests', 'tools', 'l2src', 'docs', 'lm1'):
        return '/'.join(parts[:2]) if len(parts) > 2 else parts[0]
    return parts[0]


class Stats:
    def __init__(self):
        self.files = 0
        self.files_changed = 0
        self.lines_changed = 0
        self.lines_flagged = 0
        self.head_lines = 0
        self.head_lines_changed = 0
        self.rule_lines = collections.Counter()
        self.rule_apps = collections.Counter()
        self.samples = collections.defaultdict(list)
        self.flag = collections.Counter()
        self.flag_keys = collections.defaultdict(collections.Counter)
        self.flag_example = {}
        self.keep = collections.Counter()
        self.keep_keys = collections.defaultdict(collections.Counter)
        self.held = collections.Counter()
        self.held_forms = collections.Counter()
        self.folder = collections.defaultdict(collections.Counter)


CAP_DECISIONS = {}
VALUE_DECISIONS = {}


def load_cap_decisions():
    """Opus (c) and (7): the per-file decisions on capitalised words after a single name (CAPWORD-DECISIONS.tsv) and
    first in a line (CAPNAME-DECISIONS.tsv), with their evidence. A decided word is a type in its file only.
    A decided 'value' word is a name or a place in its file (haiku, 1 Dec): kept there as a role word, not flagged.
    TYPEPOS decisions are not read as values."""
    CAP_DECISIONS.clear()
    VALUE_DECISIONS.clear()
    for name in ('CAPWORD-DECISIONS.tsv', 'CAPNAME-DECISIONS.tsv', 'TYPEPOS-DECISIONS.tsv'):
        with open(os.path.join(REPO, 'dev', 'pointer_forms', 'haiku', name), encoding='utf-8') as fh:
            for row in csv.DictReader(fh, delimiter='\t'):
                if row['decision'] == 'type':
                    CAP_DECISIONS.setdefault(row['path'], set()).add(row['word'])
                elif row['decision'] == 'value' and name != 'TYPEPOS-DECISIONS.tsv':
                    VALUE_DECISIONS.setdefault(row['path'], set()).add(row['word'])


def process_text(text, path, st, rows):
    extra = [w for w in sorted(CAP_DECISIONS.get(path, ())) if w not in CONCRETE]
    for w in extra:
        CONCRETE[w] = 'per-file decision (Opus (c)) in ' + path
    values = [w for w in sorted(VALUE_DECISIONS.get(path, ())) if w not in ROLE]
    for w in values:
        ROLE[w] = 'per-file value decision (haiku, 1 Dec) in ' + path
    try:
        return process_text_lines(text, path, st, rows)
    finally:
        for w in extra:
            CONCRETE.pop(w, None)
        for w in values:
            ROLE.pop(w, None)


def process_text_lines(text, path, st, rows):
    out = []
    f = st.folder[folder_of(path)]
    for lineno, line in enumerate(text.split('\n'), 1):
        new, info = handle_line(line)
        out.append(new)
        if info is None:
            continue
        if info.get('held'):
            st.held[info['held']] += 1
            st.held_forms[info['held']] += info.get('forms', 0)
            f['held lines'] += 1
            continue
        fired = info['fired']
        if info['head'] and (fired or info['flags']):
            st.head_lines += 1
        if new != line:
            st.lines_changed += 1
            f['changed lines'] += 1
            if info['head']:
                st.head_lines_changed += 1
            for r in set(fired):
                st.rule_lines[r] += 1
                if len(st.samples[r]) < 3:
                    st.samples[r].append((path, lineno, line, new))
            if rows is not None:
                rows.append(('changed', path, lineno, ','.join(sorted(set(fired))), line, new))
        for r in fired:
            st.rule_apps[r] += 1
        if info['flags']:
            st.lines_flagged += 1
            f['flagged lines'] += 1
        for reason, key in info['flags']:
            st.flag[reason] += 1
            st.flag_keys[reason][key] += 1
            st.flag_example.setdefault((reason, key), '%s:%d' % (path, lineno))
            if rows is not None:
                rows.append(('flagged', path, lineno, reason, key, line))
        for kind, key in info['keeps']:
            st.keep[kind] += 1
            st.keep_keys[kind][key] += 1
    return '\n'.join(out)


def run_apply(dst, files, st, rows):
    for path, _sha, _size in files:
        target = os.path.join(dst, *path.split('/'))
        with open(target, 'rb') as fh:
            text = fh.read().decode('utf-8', 'surrogateescape')
        new_text = process_text(text, path, st, rows)
        st.files += 1
        if new_text != text:
            st.files_changed += 1
            st.folder[folder_of(path)]['changed files'] += 1
            with open(target, 'wb') as fh:
                fh.write(new_text.encode('utf-8', 'surrogateescape'))


def git(args):
    return subprocess.run(['git', '-C', REPO] + args, capture_output=True).stdout


def git_text(path):
    return git(['show', REV + ':' + path]).decode('utf-8', 'surrogateescape').replace('\r', '')


def git_paths(directory):
    return git(['ls-tree', '-r', '--name-only', REV, '--', directory]).decode('utf-8', 'replace').splitlines()


def scope():
    kept, excl = [], collections.Counter()
    overlay = []
    for line in git(['ls-tree', '-r', '-l', REV]).decode('utf-8', 'replace').splitlines():
        meta, path = line.split('\t', 1)
        parts = meta.split()
        if not path.endswith(('.lm2', '.lm3')):
            continue
        if path.startswith(DEV):
            excl['dev/ (out: Opus decision 4)'] += 1
        elif path.startswith(DOCS):
            excl['docs/ (documents; spec examples go through their registrars)'] += 1
        elif path.startswith(DERIVED):
            excl['tests/*examples (derived from docs/, through their registrars)'] += 1
        elif path.startswith(FROZEN):
            excl['steps/handoff (frozen hand-over snapshots) and steps/witnesses (HISTORY, Opus 1 Dec)'] += 1
        elif HIST.search(path):
            excl['history-named paths'] += 1
        else:
            kept.append((path, parts[2], int(parts[3]) if parts[3].isdigit() else 0))
            if OVERLAY.search(path):
                overlay.append(path)
    if overlay:
        sys.exit('refused: overlay or live folders in the scope (Opus decision 4): ' + ', '.join(overlay[:5]))
    return kept, excl


def build_lists():
    CONCRETE.clear()
    inrows = False
    for line in git_text('selfbuild/src/l2src/primitive.lm2').split('\n'):
        s = line.strip()
        if s.startswith('rows:'):
            inrows = True
            continue
        if s.startswith('end:'):
            break
        if inrows and s and not s.startswith('#'):
            name = s.split()[0]
            if name not in ('None', 'void'):
                CONCRETE.setdefault(name, 'primitive.lm2 profile row')
    for p in git_paths('selfbuild/src'):
        if not p.endswith('.lm2'):
            continue
        for line in git_text(p).split('\n'):
            if line.lstrip().startswith('#'):
                continue
            for a, b in code_spans(line):
                for m in POST.finditer(line[a:b]):
                    CONCRETE.setdefault(m.group(1), 'postfix type in the kernel L2 sources')
                for m in HEAD_DECL.finditer(line[a:b]):
                    if m.group(1).startswith('c.'):
                        CONCRETE.setdefault(m.group(1), 'declaration head c.X in the kernel L2 sources')
                for m in re.finditer(r'\bc\.sizeof\((c\.[A-Za-z_]\w*)\)', line[a:b]):
                    CONCRETE.setdefault(m.group(1), 'sizeof type in the kernel L2 sources')
    for p in git_paths('l1src') + git_paths('l2src'):
        if '/tests/' in p or not (p.endswith('.h') or p.endswith('.h.lm1')):
            continue
        text = git_text(p)
        for name in re.findall(r'^struct:\s*([A-Za-z_]\w*)', text, re.M) + re.findall(r'typedef struct (\w+)', text) + re.findall(r'\bstruct (\w+) *\{', text):
            CONCRETE.setdefault(name, 'kernel header struct: ' + p)
            CONCRETE.setdefault('c.' + name, 'c.X door type of a kernel header struct')
    # Declaration heads of the in-scope L2 sources: `T: name` and `T@: name` with T capitalised or c.X are
    # types (MainLetter: m; c.LmxArena: a). `Name: (...)` is a constructor call and is not matched (the head
    # needs a name after the colon). Lowercase heads are not types here (got:, class:, count: are fields,
    # keywords or table columns), and the role words are never added (Model stays a requirement).
    files, _excl = scope()
    called = set()
    for (_path, _sha, _size), (_s, data) in zip(files, iter_blobs([x[1] for x in files])):
        for line in data.decode('utf-8', 'surrogateescape').split('\n'):
            if line.lstrip().startswith('#'):
                continue
            for a, b in code_spans(line):
                seg = line[a:b]
                for m in CALL_C.finditer(seg):
                    called.add(m.group(1))
                for m in HEAD_DECL.finditer(seg):
                    w = m.group(1)
                    if w in ROLE or seg[m.end(3):m.end(3) + 1] == '.':
                        continue
                    camel = w[2:3].isupper() if w.startswith('c.') else w[:1].isupper()
                    if camel:
                        CONCRETE.setdefault(w, 'declaration head T: name in the L2 sources (capitalised or c.X)')
                for rx in C_TYPE_POS:
                    for m in rx.finditer(seg):
                        w = 'c.' + m.group(1)
                        if w not in VOIDS:
                            CONCRETE.setdefault(w, 'c.X word in a type position in the L2 sources (Opus (8))')
    for v in VOIDS:
        CONCRETE.pop(v, None)  # void and C's void are the universal base, not list words (Opus (6))
    # A name that the sources call as a function is not a type (the kernel's c.CloseHandle calls stay values).
    REMOVED_CALLED[:] = sorted(n for n in called if n in CONCRETE)
    for n in REMOVED_CALLED:
        del CONCRETE[n]


def iter_blobs(shas):
    proc = subprocess.Popen(['git', '-C', REPO, 'cat-file', '--batch'], stdin=subprocess.PIPE, stdout=subprocess.PIPE)

    def feed():
        try:
            for s in shas:
                proc.stdin.write((s + '\n').encode())
                proc.stdin.flush()
            proc.stdin.close()
        except OSError:
            pass
    t = threading.Thread(target=feed, daemon=True)
    t.start()
    for s in shas:
        hdr = proc.stdout.readline().decode().split()
        size = int(hdr[2])
        data = proc.stdout.read(size)
        proc.stdout.read(1)
        yield s, data
    t.join()
    proc.wait()


def snapshot(dst, files):
    shas = [sha for _, sha, _ in files]
    for (path, _sha, _size), (_s, data) in zip(files, iter_blobs(shas)):
        target = os.path.join(dst, *path.split('/'))
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, 'wb') as fh:
            fh.write(data)


def inside(path, root):
    path = os.path.normcase(os.path.realpath(path))
    root = os.path.normcase(os.path.realpath(root))
    return path == root or path.startswith(root + os.sep)


def check_targets(dst, report_dir, lines_path):
    """Writes are allowed only into the dry copy, the report folder and the lines file."""
    if inside(dst, REPO) and not inside(dst, os.path.join(REPO, 'build2')):
        sys.exit('refused: --dst inside the repository outside build2/: ' + dst)
    if not inside(report_dir, os.path.join(REPO, 'dev', 'pointer_forms')):
        sys.exit('refused: --report-dir outside dev/pointer_forms/: ' + report_dir)
    if inside(lines_path, REPO) and not inside(lines_path, os.path.join(REPO, 'build2')):
        sys.exit('refused: --lines inside the repository outside build2/: ' + lines_path)


def reset_dst(dst):
    if os.path.lexists(dst):
        if not (inside(dst, os.path.join(REPO, 'build2')) and os.path.basename(dst).endswith('haiku-pf-dry')):
            sys.exit('refused: will not remove ' + dst)
        shutil.rmtree(dst)
    os.makedirs(dst)


def tsv_clean(value):
    return str(value).replace('\t', ' ').replace('\n', ' ').replace('\r', ' ')


def write_reports(report_dir, excl, files, st1, st2, types_rows, flag_rows, rows_path, rows, commit):
    os.makedirs(report_dir, exist_ok=True)
    with open(os.path.join(report_dir, 'REPLACE-FORMS-TYPES.tsv'), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('name\tsource\n')
        for name, src in types_rows:
            fh.write('%s\t%s\n' % (tsv_clean(name), tsv_clean(src)))
    with open(os.path.join(report_dir, 'REPLACE-FORMS-FLAGGED.tsv'), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('reason\tword\toccurrences\tfirst example\n')
        for reason, key, count, example in flag_rows:
            fh.write('%s\t%s\t%d\t%s\n' % (tsv_clean(reason), tsv_clean(key), count, tsv_clean(example)))
    with open(rows_path, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('kind\tpath\tline\trules_or_reason\tkey\ttext\tnew_text\n')
        for row in rows:
            fh.write('\t'.join(tsv_clean(x) for x in row) + '\n')
    lines = []
    w = lines.append
    w('# REPLACE-FORMS-REPORT: phase B dry run, rerun with heads, casts, groups (haiku, 1 Dec 2026)')
    w('')
    w('Request: FABLE-OPUS-POINTER-FORMS-20261201-01, phase B (Opus decisions 0-4). Rules and decisions: REPLACE-FORMS-README.md.')
    w('Run on a dry copy only (build2/haiku-pf-dry/, ignored by git). The tracked tree is not changed.')
    w('Source: %s (commit %s). Script: replace_forms.py.' % (REV, commit))
    w('')
    w('## 1. Scope')
    w('')
    w('In scope: %d tracked .lm2 and .lm3 files. Excluded (count):' % len(files))
    w('')
    for reason, count in excl.most_common():
        w('- %s: %d' % (reason, count))
    w('')
    w('## 2. Rules: changed lines and applications')
    w('')
    w('| rule | meaning | lines changed | applications |')
    w('|---|---|---:|---:|')
    for rid, meaning, _src in RULE_TABLE:
        w('| %s | %s | %d | %d |' % (rid, meaning, st1.rule_lines[rid], st1.rule_apps[rid]))
    w('')
    w('Lines changed (any rule): %d in %d files. Lines flagged: %d. Head lines (fn:/sub:) changed: %d of %d with a form.' % (
        st1.lines_changed, st1.files_changed, st1.lines_flagged, st1.head_lines_changed, st1.head_lines))
    w('')
    w('## 3. Flags: not changed, for a person (grouped by reason)')
    w('')
    w('| reason | occurrences | distinct words | most frequent words (count) |')
    w('|---|---:|---:|---|')
    for reason, count in st1.flag.most_common():
        top = ', '.join('%s (%d)' % (k, v) for k, v in st1.flag_keys[reason].most_common(8))
        w('| %s | %d | %d | %s |' % (reason, count, len(st1.flag_keys[reason]), top))
    w('')
    w('Full grouped list: REPLACE-FORMS-FLAGGED.tsv. Every flagged line: the --lines file (build2, not versioned).')
    w('')
    w('## 4. Kept by rule (not changed, not flagged)')
    w('')
    w('| kept as | occurrences | most frequent words (count) |')
    w('|---|---:|---|')
    for kind, count in st1.keep.most_common():
        top = ', '.join('%s (%d)' % (k, v) for k, v in st1.keep_keys[kind].most_common(8))
        w('| %s | %d | %s |' % (kind, count, top))
    w('')
    w('## 5. Held by scope (not changed)')
    w('')
    w('- c.array lines: %d lines (decided after the inventory, per Fable 3).' % st1.held['c.array'])
    w('')
    w('## 6. Per folder (run 1)')
    w('')
    w('| folder | files | files changed | changed lines | flagged lines | held lines |')
    w('|---|---:|---:|---:|---:|---:|')
    per_folder = collections.Counter()
    for path, _sha, _size in files:
        per_folder[folder_of(path)] += 1
    for folder, count in per_folder.most_common():
        c = st1.folder[folder]
        w('| %s | %d | %d | %d | %d | %d |' % (folder, count, c['changed files'], c['changed lines'], c['flagged lines'], c['held lines']))
    w('')
    w('## 7. Sample diff per rule (first three changed lines per rule)')
    w('')
    for rid, _meaning, _src in RULE_TABLE:
        for path, lineno, _before, after in st1.samples[rid][:3]:
            # the withdrawn text is not written in reports (Opus, 1 Dec): the line is at path:lineno in main
            w('- %s `%s:%d`' % (rid, path, lineno))
            w('  - after:  `%s`' % after.strip()[:160])
    w('')
    w('## 8. Idempotence')
    w('')
    w('- Run 1 (apply to the snapshot of %s): %d lines changed in %d files.' % (REV, st1.lines_changed, st1.files_changed))
    w('- Run 2 (apply again to the run-1 output): %d lines changed in %d files. %s' % (
        st2.lines_changed, st2.files_changed, 'PASS: a second run changes nothing.' if st2.lines_changed == 0 and st2.files_changed == 0 else 'FAIL.'))
    w('')
    w('## 9. Lists')
    w('')
    w('- Concrete type words: %d (REPLACE-FORMS-TYPES.tsv, with the source of each word).' % len(types_rows))
    w('- Role words kept: %s.' % ', '.join(sorted(ROLE)))
    w('- Size words kept in groups: %s.' % ', '.join(sorted(SIZE_WORDS)))
    w('')
    w('## 10. Remaining capitalised words and c.X words (the real questions)')
    w('')
    w('Each word is flagged, not changed. A type is added to the list only from the kernel declarations (section 9).')
    w('')
    w('| word | flagged occurrences | reasons |')
    w('|---|---:|---|')
    caps = collections.Counter()
    reasons = collections.defaultdict(set)
    for reason, key, count, _example in flag_rows:
        if reason in CAPITAL_REASONS and (key[:1].isupper() or key.startswith('c.')):
            head = key.split(' ')[0] if reason == R_TBN else key
            caps[head] += count
            reasons[head].add(reason)
    for word, count in caps.most_common(80):
        w('| %s | %d | %s |' % (word, count, '; '.join(sorted(reasons[word]))))
    w('')
    with open(os.path.join(report_dir, 'REPLACE-FORMS-REPORT.md'), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('\n'.join(lines) + '\n')


SELFTEST_CONCRETE = {'int': 't', 'char': 't', 'size_t': 't', 'c.LmP0Node': 't', 'c.LmxArena': 't', 'c.Lmx': 't',
                     'Alias': 't', 'S': 't', 'R': 't'}
SELFTEST_CASES = [
    ('    char@@: names 0', '    @@char: names 0', {'R1'}, []),
    ('    int@: cursor', '    @int: cursor', {'R1'}, []),
    ('    h (cast: (c.LmP0Node@) y)', '    h (cast: (@c.LmP0Node) y)', {'R2'}, []),
    ('    v (cast: (const: char@) s)', '    v (cast: (const: @char) s)', {'R2'}, []),
    ('    z := sizeof(char@)', '    z := sizeof(@char)', {'R3'}, []),
    ('    @: p int 0', '    @int: p 0', {'R5'}, []),
    ('    @: p int', '    @int: p', {'R6'}, []),
    ('    h (@: p int)', '    h (@int: p)', {'R7'}, []),
    ('    @: head void item', '    @: head item', {'R9'}, []),
    ('    @: p void c.LmxArena 0', '    @c.LmxArena: p 0', {'R9', 'R5'}, []),
    ('    @: sh Model', '    @: sh Model', set(), []),
    ('    @: slot value', '    @: slot value', set(), []),
    ('    @: add5 makeAdder(5)', '    @: add5 makeAdder(5)', set(), []),
    ('    @: point Point', '    @: point Point', set(), [R_CAPWORD]),
    ('    @: Long shared', '    @: Long shared', set(), [R_CAPNAME]),
    ('    @: p q', '    @: p q', set(), []),
    ('    k (cast: (@: int) v)', '    k (cast: (@int) v)', {'R2b'}, []),
    ('    k (cast: (@: void) v)', '    k (cast: (@) v)', {'R2b'}, []),
    ('    k (cast: (@@: void) v)', '    k (cast: (@@) v)', {'R2b'}, []),
    ('    k (cast: (@: Zed) v)', '    k (cast: (@: Zed) v)', set(), [R_CAST2]),
    ('    @@: p int 0', '    @@int: p 0', {'R5d'}, []),
    ('    @@@: p char', '    @@@char: p', {'R6d'}, []),
    ('    int@@@: p', '    @@@int: p', {'R1'}, []),
    ('    c.void@: p', '    @: p', {'R1'}, []),
    ('    c.void@@: p', '    @@: p', {'R1'}, []),
    ('    c.LmP0Node@@@: x', '    @@@c.LmP0Node: x', {'R1'}, []),
    ('    @(2)int: p', '    @@int: p', {'R13'}, []),
    ('    @(2)zz: p', '    @(2)zz: p', set(), [R_DEPTH_NOTLIST]),
    ('    @(char label 0)', '    @char: label 0', {'R11'}, []),
    ('    k [](grid) int', '    k [](grid) int', set(), []),
    ('    @@(phase_cell char (x))', '    @@(phase_cell char (x))', set(), []),
    ('    @: Alias S', '    @: Alias S', set(), []),
    ('    @: R merge(A; B)', '    @: R merge(A; B)', set(), []),
    ('    x := (cast: (const: (c.LmP0Node@)) y)', '    x := (cast: (const: (@c.LmP0Node)) y)', {'R2'}, []),
    ('    k [](getSizes())int', '    k [](getSizes())int', set(), []),
    ('    p @(getDepth())int: pointer', '    p @(getDepth())int: pointer', set(), []),
    ('    q []((initSizes))int', '    q []((initSizes))int', set(), []),
    ('    # int@: p is a comment', '    # int@: p is a comment', set(), []),
    ('    s := "int@: p in a string"', '    s := "int@: p in a string"', set(), []),
    ('fn: f (int: a) int@', 'fn: f (int: a) @int', {'R4'}, []),
    ('fn: f (int@: s) c.Lmx@', 'fn: f (@int: s) @c.Lmx', {'R1', 'R4'}, []),
    ('fn: f (@: p int) @: int', 'fn: f (@int: p) @int', {'R7', 'R8'}, []),
    ('fn: f (x) @: void', 'fn: f (x) @', {'R8'}, []),
    ('fn: text () const: @(char)', 'fn: text () const: @char', {'R10'}, []),
    ('sub: g (@: p int; int: n)', 'sub: g (@int: p; int: n)', {'R7'}, []),
    ('    c.array: x', '    c.array: x', set(), []),
    ('    @: p c.Zz 0', '    @: p c.Zz 0', set(), [R_CNOT]),
    ('    @: void b 0', '    @: b 0', {'R12v'}, []),
    ('    @: char kind', '    @char: kind', {'R12'}, []),
    ('    @: char kind 0', '    @char: kind 0', {'R12'}, []),
    ('    @: char c.foo(1)', '    @: char c.foo(1)', set(), []),
    ('    @: Model p', '    @: Model p', set(), []),
    ('    @@: int q 1', '    @@int: q 1', {'R12d'}, []),
    ('    @@: void q', '    @@: q', {'R12dv'}, []),
    ('    @@@: void q 0', '    @@@: q 0', {'R12dv'}, []),
    ('    @: z00 void ZeroX', '    @: z00 ZeroX', {'R9'}, []),
    ('    @: void p Point 0', '    @: p Point 0', {'R12v'}, []),
    ('    @: z00 void Point(1)', '    @: z00 Point(1)', {'R9'}, []),
    ('    @@: slot void 0', '    @@: slot 0', {'R9d'}, []),
    ('    @@: quote char 0', '    @@char: quote 0', {'R5d'}, []),
    ('    @@: quote char', '    @@char: quote', {'R6d'}, []),
    ('    @@: x Point 0', '    @@: x Point 0', set(), [R_DOUBLE]),
    ('    @@: void p Point 0', '    @@: p Point 0', {'R12dv'}, []),
    ('    @@: Long shared', '    @@: Long shared', set(), [R_CAPNAME]),
    ('    const: @@(phase_cell char (cast: (const: @@(char)) (@ c.phase)))',
     '    const: @@(phase_cell char (cast: (const: @@char) (@ c.phase)))', {'R10'}, []),
    ('    []int: a', '    []int: a', set(), []),
    ('    @: p', '    @: p', set(), []),
    ('    (Model)@@: p', '    @@Model: p', {'R10'}, []),
    ('    (int)[]: arr', '    []int: arr', {'R10'}, []),
    ('    [](Model): p', '    []Model: p', {'R10'}, []),
    ('    @@(int): q', '    @@int: q', {'R10'}, []),
    ('    [](2)int: x', '    [](2)int: x', set(), []),
    ('    [](N)int: x', '    [](N)int: x', set(), []),
    ('    [](sizes)int: x', '    [](sizes)int: x', set(), []),
    ('    h @(name): x', '    h @(name): x', set(), []),
    ('    (Zed)@@: p', '    (Zed)@@: p', set(), [R_GROUP_NOTLIST]),
    ('    h (const: @(char source); size_t: length)', '    h (const: @char: source; size_t: length)', {'R11'}, []),
    ('    h (const: @(p int))', '    h (const: @(p int))', set(), [R_GROUP_NOTLIST]),
    ('    h @(A\\x)', '    h @(A\\x)', set(), []),
    ('    [](1 + 1)int: x', '    [](1 + 1)int: x', set(), []),
    ('    h (const: @(char label 0))', '    h (const: @char: label 0)', {'R11'}, []),
]


def selftest():
    saved = dict(CONCRETE)
    CONCRETE.clear()
    CONCRETE.update(SELFTEST_CONCRETE)
    failures = 0
    for inp, exp, want_rules, want_flags in SELFTEST_CASES:
        new, info = handle_line(inp)
        got_rules = set(info.get('fired', [])) if info and not info.get('held') else set()
        got_flags = sorted(set(r for r, _k in info.get('flags', []))) if info and not info.get('held') else []
        ok = (new == exp and got_rules == want_rules and got_flags == sorted(set(want_flags)))
        new2, info2 = handle_line(exp)
        ok2 = new2 == exp and not (info2 and info2.get('fired'))
        if not (ok and ok2):
            failures += 1
            print('FAIL: %r -> %r rules %s flags %s (want %r rules %s flags %s); idempotence %s' % (
                inp, new, sorted(got_rules), got_flags, exp, sorted(want_rules), want_flags, ok2))
    print('selftest: %d cases, %d failures' % (len(SELFTEST_CASES), failures))
    CONCRETE.clear()
    CONCRETE.update(saved)
    return failures


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--dst', default='build2/haiku-pf-dry')
    ap.add_argument('--report-dir', default='dev/pointer_forms/haiku')
    ap.add_argument('--lines', default='build2/haiku-pf-lines.tsv')
    ap.add_argument('--selftest', action='store_true')
    args = ap.parse_args()
    if args.selftest:
        sys.exit(1 if selftest() else 0)
    dst = args.dst if os.path.isabs(args.dst) else os.path.join(REPO, args.dst)
    report_dir = args.report_dir if os.path.isabs(args.report_dir) else os.path.join(REPO, args.report_dir)
    lines_path = args.lines if os.path.isabs(args.lines) else os.path.join(REPO, args.lines)
    check_targets(dst, report_dir, lines_path)
    if selftest():
        sys.exit('selftest failed; nothing written')
    commit = git(['rev-parse', REV]).decode().strip()
    build_lists()
    load_cap_decisions()
    files, excl = scope()
    reset_dst(dst)
    snapshot(dst, files)
    rows = []
    st1 = Stats()
    run_apply(dst, files, st1, rows)
    st2 = Stats()
    run_apply(dst, files, st2, None)
    flag_rows = []
    for reason, keys in st1.flag_keys.items():
        for key, count in keys.items():
            flag_rows.append((reason, key, count, st1.flag_example.get((reason, key), '')))
    flag_rows.sort(key=lambda r: (r[0], -r[2]))
    types_rows = sorted(CONCRETE.items())
    types_rows += [(r, 'role: ' + src) for r, src in sorted(ROLE.items())]
    types_rows += [(n, 'REMOVED: the in-scope sources call it as a function, so it is not a type (Opus (d))')
                   for n in REMOVED_CALLED]
    types_rows += [(w, 'per-file decision (Opus (c)) in ' + p)
                   for p in sorted(CAP_DECISIONS) for w in sorted(CAP_DECISIONS[p])]
    write_reports(report_dir, excl, files, st1, st2, types_rows, flag_rows, lines_path, rows, commit)
    print('files %d; run 1: lines changed %d in %d files, flagged %d, heads changed %d; run 2: lines changed %d in %d files'
          % (len(files), st1.lines_changed, st1.files_changed, st1.lines_flagged, st1.head_lines_changed,
             st2.lines_changed, st2.files_changed))


if __name__ == '__main__':
    main()
