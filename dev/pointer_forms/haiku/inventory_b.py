#!/usr/bin/env python3
"""INVENTORY-B: withdrawn pointer and array forms in the LMX L2 and L1 sources and tests.

Read only: the script reads source and test files and writes INVENTORY-B.tsv and INVENTORY-B.md next to itself.
Run from any directory:  python dev/pointer_forms/haiku/inventory_b.py

Method. Each file is read line by line. String literals are masked (their text cannot be code) and '#' comments are
cut. Every character gets a context from the parentheses of the fn/sub header and of cast: groups: formal, result,
cast, or decl (everything else). Regular expressions then find the pointer and array forms; each occurrence gets one
shape name. The norm is TYPE_DECLARATION_FORMS sections 1, 2 and 6 and L2 section 18; the withdrawn table is design
section 3 (dev/pointer_forms/opus/DESIGN-POINTER-FORMS.md). The classification is textual, not the parser.
"""

import collections
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
SCAN_EXT = ('.lm2', '.lm3', '.lmx', '.lm1')
SCOPES = [
    ('selfbuild/src/l2src', 'selfbuild/src/l2src'),
    ('selfbuild/src/l1src', 'selfbuild/src/l1src'),
    ('selfbuild/tests', 'selfbuild/tests'),
    ('tests', 'tests'),
]
LW_LABEL = 'dev/leaf_writer (L1.2/L1.3 copies)'

# Concrete types (design section 3): the primitive C words the tree uses (an approximation of the profile rows) and the
# c.* door types (c.<Name with a lower-case letter>, c.FILE). A bare word that is neither is a Structure or role name:
# a lower-case one after '@: name' is a value or role (kept); a capitalised one, or any word in a formal, is flagged.
CONCRETE_PRIMS = {
    'int', 'char', 'void', 'size_t', 'unsigned', 'signed', 'long', 'short', 'float', 'double',
    'ulong', 'ullong', 'uint', 'ushort', 'uchar', 'schar', 'llong', 'ssize_t', 'bool',
}
R_DOOR = re.compile(r'^c\.(?:[A-Z][A-Za-z0-9]*[a-z][A-Za-z0-9]*|FILE)$')
CAP_BARE = re.compile(r'^[A-Z]\w*$')
FN_HEAD = re.compile(r'^\s*(?:fn|sub):\s*[A-Za-z_][\w.]*\s*\(')
# Section 9: any fn:/sub: head line, and the ones with a formal group on the same line (a definition).
HEAD_ANY = re.compile(r'^(\s*)(fn|sub):')
DEF_HEAD = re.compile(r'^(\s*)(fn|sub):\s*[A-Za-z_][\w.]*\s*\(')
ARGS_HEAD = re.compile(r'args:\s*$')
CAST_HEAD = re.compile(r'cast:\s*$')
SIZEOF_HEAD = re.compile(r'sizeof\s*\(\s*$')
BS = chr(92)

BRACKET_RUN = r'(?:\[[^\[\]]*\](?:\([^()]*\))?|@(?:\([^()]*\))?)+'
ELEM = r'([A-Za-z_][\w.\\]*|\([^()]*\))'
R_PREFIX_COLON = re.compile(r'(?<![\w.@\]\)])(@+)([A-Za-z_][\w.\\]*)?\s*:(?!=)')
R_PTR_COUNT_COLON = re.compile(r'(?<![\w.@\]\)])@\([^()]*\)\s*(?:[A-Za-z_][\w.\\]*|\([^()]*\))?\s*:(?!=)')
R_PTR_GROUP = re.compile(r'(?<![\w.@\]\)])@\([^()]*\)')
R_PREFIX_TYPE_NOCOLON = re.compile(r'(?<![\w.@\]\)])(@+)([A-Za-z_][\w.\\]*)(?!\s*:)')
R_PREFIX_BARE_NOCOLON = re.compile(r'(?<![\w.@\]\)])(@+)(?![\w.@:\\(])')
R_POSTFIX = re.compile(r'(?<![\w.@\\])([A-Za-z_][\w.]*)(@+)(?![\w])(?!\s*\[)')
R_RUN_COLON = re.compile(r'(?<![\w.\]\)])(' + BRACKET_RUN + r')\s*' + ELEM + r'?\s*:(?!=)')
R_RUN_NOCOLON = re.compile(r'(?<![\w.\]\)])(' + BRACKET_RUN + r')\s*' + ELEM + r'(?!\s*:)')
R_ARR_POSTFIX = re.compile(r'(?<![\w.@\\])([A-Za-z_][\w.]*(?:@+)?)((?:\[[^\[\]]*\])+)')
R_KEYWORD = re.compile(r'(?<![\w.])(c\.)?array\s*:(?!=)')
R_RAW_CARRAY = re.compile(r'(?<![\w.])c\.array\s*:')
R_BARE_TYPE_NAME = re.compile(r'\s*(?:@+\(?[A-Za-z_][\w.]*\)?|[A-Za-z_][\w.]*)\s+\S')
R_BARE_NAME_ONLY = re.compile(r'\s*([A-Za-z_][\w.]*)\s*(?:$|[;)])')


def mask_line(line):
    """Blank the text of string literals (to Q, quotes kept) and cut a '#' comment outside them."""
    out = []
    i = 0
    n = len(line)
    inq = False
    while i < n:
        ch = line[i]
        if inq:
            if ch == BS and i + 1 < n:
                out.append('Q')
                out.append('Q')
                i += 2
                continue
            if ch == '"':
                inq = False
                out.append('"')
            else:
                out.append('Q')
            i += 1
            continue
        if ch == '"':
            inq = True
            out.append('"')
            i += 1
            continue
        if ch == '#':
            out.append(' ' * (n - i))
            break
        out.append(ch)
        i += 1
    return ''.join(out)


def is_concrete(tok):
    return tok in CONCRETE_PRIMS or bool(R_DOOR.match(tok))


def core_name(tok):
    return tok.replace('@', '')


def files_under(rel_root):
    found = []
    base = os.path.join(REPO, rel_root)
    if not os.path.isdir(base):
        return found
    for dp, dn, fn in os.walk(base):
        dn.sort()
        for f in sorted(fn):
            if f.endswith(SCAN_EXT):
                found.append(os.path.relpath(os.path.join(dp, f), REPO).replace(BS, '/'))
    return found


def leaf_writer_dirs():
    out = []
    base = os.path.join(REPO, 'dev', 'leaf_writer')
    for ex in sorted(os.listdir(base)):
        exdir = os.path.join(base, ex)
        if not os.path.isdir(exdir):
            continue
        for name in sorted(os.listdir(exdir)):
            full = os.path.join(exdir, name)
            if os.path.isdir(full) and (name.startswith('l1_2') or name.startswith('l1_3')):
                out.append('dev/leaf_writer/%s/%s' % (ex, name))
    return out


def scope_files():
    for label, rel in SCOPES:
        for p in files_under(rel):
            yield label, p
    for rel in leaf_writer_dirs():
        for p in files_under(rel):
            yield LW_LABEL, p


def read_lines(rel):
    with open(os.path.join(REPO, rel), encoding='utf-8', errors='replace') as fh:
        return fh.read().replace(chr(13), '').split(chr(10))


def context_map(masked_lines):
    """Per line, the context of each character: decl, formal, cast or result (groups tracked across lines)."""
    stack = []
    out = []
    for line in masked_lines:
        ctxs = []
        result_mode = False
        fopen = None
        m = FN_HEAD.match(line)
        if m:
            fopen = m.end() - 1
        for i, ch in enumerate(line):
            if 'C' in stack:
                c = 'cast'
            elif 'F' in stack:
                c = 'formal'
            elif result_mode:
                c = 'result'
            else:
                c = 'decl'
            ctxs.append(c)
            if ch == '(':
                if i == fopen:
                    kind = 'F'
                elif CAST_HEAD.search(line[:i]):
                    kind = 'C'
                elif ARGS_HEAD.search(line[:i]):
                    kind = 'F'
                else:
                    kind = 'O'
                stack.append(kind)
                result_mode = False
            elif ch == ')':
                if stack:
                    kind = stack.pop()
                    if kind == 'F':
                        result_mode = True
        out.append(ctxs)
    return out


def after_colon(masked, end):
    """Words after a pointer colon: (kind, first, word, rem). kind is noname, type_first (a concrete type then a name),
    type_first_cap (a capitalised word then a name), or name (first is the name; word is the second word or None)."""
    s = masked[end:]
    m2 = re.match(r'\s*([A-Za-z_][\w.]*)', s)
    if not m2:
        return ('noname', None, None, '')
    first = m2.group(1)
    m4 = re.match(r'\s+([A-Za-z_]\w*)(?=\s|$|[;)])', s[m2.end():])
    if m4 and is_concrete(first):
        return ('type_first', first, m4.group(1), s[m2.end() + m4.end():])
    if m4 and CAP_BARE.match(first):
        return ('type_first_cap', first, m4.group(1), s[m2.end() + m4.end():])
    rest2 = s[m2.end():]
    m3 = re.match(r'\s+([A-Za-z_][\w.]*)(?=\s|$|[;)])', rest2)
    if not m3:
        return ('name', first, None, rest2)
    return ('name', first, m3.group(1), rest2[m3.end():])


def is_two_arg(rem):
    r = rem.strip()
    return r == '' or r.startswith(';') or r.startswith(')')


def counted_ok(text):
    """A count group @(N) is documented when it is a name, a number or an expression with an operator."""
    m = re.match(r'@\(([^()]*)\)', text)
    inner = m.group(1).strip() if m else ''
    if not inner:
        return False
    if re.fullmatch(r'[A-Za-z_][\w.]*|\d+', inner):
        return True
    return bool(re.search(r'[+\-*/]', inner))


def classify_line(masked, ctxs, lineno, out, is_l1=False):
    n = len(masked)

    def ctx_at(p):
        return ctxs[p] if 0 <= p < n else 'decl'

    def add(shape, pos):
        out.append((shape, lineno, pos))

    # 1. counted pointer with a colon: @(N)T: name (norm, section 6)
    for m in R_PTR_COUNT_COLON.finditer(masked):
        if counted_ok(m.group(0)):
            add('norm/ptr-counted-' + ctx_at(m.start()), m.start())
        else:
            add('other/ptr-group-noncount-' + ctx_at(m.start()), m.start())

    # 2. grouped pointer without a colon, in a result, a cast or sizeof (norm, section 2); in L1 files the @(T) spelling
    for m in R_PTR_GROUP.finditer(masked):
        pos = m.start()
        if masked[m.end():].lstrip().startswith(':'):
            continue
        ctx = ctx_at(pos)
        in_sizeof = bool(SIZEOF_HEAD.search(masked[:pos]))
        if ctx in ('cast', 'result') or in_sizeof:
            if not counted_ok(m.group(0)):
                add('other/ptr-group-noncount-' + ctx, pos)
            elif is_l1:
                add('l1/ptr-grouped-' + ('sizeof' if in_sizeof else ctx), pos)
            elif in_sizeof:
                add('norm/ptr-grouped-sizeof', pos)
            else:
                add('norm/ptr-grouped-' + ctx, pos)
        elif is_l1 and ctx in ('formal', 'decl'):
            add('l1/ptr-grouped-' + ctx, pos)

    # 3. pointer with a colon: @T: name (norm), and the untyped forms in declarations and formals
    for m in R_PREFIX_COLON.finditer(masked):
        pos = m.start()
        ctx = ctx_at(pos)
        if m.group(2):
            add('norm/ptr-typed-' + ctx, pos)
            continue
        if ctx in ('result', 'cast'):
            t = re.match(r'\s*([A-Za-z_][\w.]*)', masked[m.end():])
            if not t:
                add('other/ptr-noname-' + ctx, pos)
            elif is_concrete(t.group(1)):
                add('ptr/2arg-' + ctx, pos)
            else:
                add('review/ptr-offlist-' + ctx, pos)
            continue
        kind, first, word, rem = after_colon(masked, m.end())
        if kind == 'noname':
            add('other/parser-fragment-noname-' + ctx, pos)
        elif kind == 'type_first':
            add('ptr/type-first-' + ctx, pos)
        elif kind == 'type_first_cap':
            add('review/ptr-type-first-offlist-' + ctx, pos)
        elif word is None:
            add('norm/ptr-untyped-' + ctx, pos)
        elif is_concrete(word):
            add('ptr/%s-%s' % ('2arg' if is_two_arg(rem) else '3arg', ctx), pos)
        elif rem.lstrip().startswith(BS):
            add('norm/ptr-untyped-' + ctx + '-path', pos)
        elif ctx == 'formal':
            add('review/ptr-offlist-formal', pos)
        elif CAP_BARE.match(word):
            add('review/ptr-role-or-type-cap-' + ctx, pos)
        elif is_two_arg(rem):
            add('norm/ptr-untyped-' + ctx, pos)
        else:
            add('review/ptr-offlist-3tok-' + ctx, pos)

    # 4. typed prefix without a colon, in a cast, a result or sizeof (norm, section 2)
    for m in R_PREFIX_TYPE_NOCOLON.finditer(masked):
        pos = m.start()
        ctx = ctx_at(pos)
        if ctx in ('cast', 'result'):
            add('norm/ptr-typed-' + ctx, pos)
        elif SIZEOF_HEAD.search(masked[:pos]):
            add('norm/ptr-typed-sizeof', pos)

    # 5. untyped prefix without a colon, in a cast or a result
    for m in R_PREFIX_BARE_NOCOLON.finditer(masked):
        pos = m.start()
        ctx = ctx_at(pos)
        if ctx in ('cast', 'result'):
            add('norm/ptr-untyped-' + ctx, pos)

    # 6. postfix pointer T@ / T@@: withdrawn in every position (design section 3)
    for m in R_POSTFIX.finditer(masked):
        pos = m.start()
        ctx = ctx_at(pos)
        after = masked[m.end():].lstrip()
        has_colon = after.startswith(':') and not after.startswith(':=')
        if has_colon and ctx in ('decl', 'formal'):
            add('ptr/postfix-' + ctx, pos)
        elif ctx in ('cast', 'result'):
            add('ptr/postfix-' + ctx, pos)
        elif SIZEOF_HEAD.search(masked[:pos]):
            add('ptr/postfix-sizeof', pos)
        else:
            add('ptr/postfix-other', pos)

    # 7. a bracket run with a colon: [dims]T: name is the norm; a run with no element type is not
    for m in R_RUN_COLON.finditer(masked):
        pos = m.start()
        ctx = ctx_at(pos)
        run, elem = m.group(1), m.group(2)
        if '[' not in run:
            continue
        if elem:
            add('norm/arr-prefix-' + ctx, pos)
        elif run.endswith('@') and not run.startswith('@'):
            add('norm/arr-prefix-ptr-elem-' + ctx, pos)
        elif run.startswith('@'):
            add('arr/pointer-prefix-bracket-' + ctx, pos)
        else:
            rest = masked[m.end():]
            if R_BARE_TYPE_NAME.match(rest):
                add('arr/bare-colon-type-' + ctx, pos)
            elif R_BARE_NAME_ONLY.match(rest):
                add('arr/bare-colon-name-only-' + ctx, pos)
            else:
                add('other/arr-bare-colon-' + ctx, pos)

    # 8. a bracket run without a colon, in a cast or a result (norm, section 2)
    for m in R_RUN_NOCOLON.finditer(masked):
        pos = m.start()
        ctx = ctx_at(pos)
        if '[' in m.group(1) and ctx in ('cast', 'result'):
            add('norm/arr-prefix-' + ctx, pos)

    # 9. postfix array base[dims]: name is withdrawn; base[i]: v is an element write, not a declaration
    for m in R_ARR_POSTFIX.finditer(masked):
        pos = m.start()
        ctx = ctx_at(pos)
        base = core_name(m.group(1))
        inner = m.group(2)
        after = masked[m.end():].lstrip()
        has_colon = after.startswith(':') and not after.startswith(':=')
        if has_colon and ctx in ('decl', 'formal'):
            if is_concrete(base):
                add('arr/postfix-' + ctx, pos)
            elif CAP_BARE.match(base):
                add('review/arr-postfix-offlist-' + ctx, pos)
            elif inner.replace('[', '').replace(']', '').strip() == '':
                add('review/arr-postfix-empty-lower-' + ctx, pos)
            else:
                add('info/arr-element-colon-write', pos)
        elif ctx in ('cast', 'result'):
            if is_concrete(base):
                add('arr/postfix-' + ctx, pos)
            else:
                add('review/arr-postfix-offlist-' + ctx, pos)

    # 10. c.array and array keyword blocks (not in the norm; c.array gets its own line in the report)
    for m in R_KEYWORD.finditer(masked):
        pos = m.start()
        add('arr/keyword-block-' + ('c.array' if m.group(1) else 'array'), pos)


def run():
    counts = collections.Counter()
    rows = []
    files = []
    raw_carray = []
    defs = {}
    for label, rel in scope_files():
        files.append((label, rel))
        raw_lines = read_lines(rel)
        masked = [mask_line(l) for l in raw_lines]
        ctxmap = context_map(masked)
        if label != LW_LABEL:
            dc = collections.Counter()
            for mline in masked:
                hm = HEAD_ANY.match(mline)
                if not hm:
                    continue
                kind = hm.group(2)
                if DEF_HEAD.match(mline):
                    dc[kind] += 1
                    if not hm.group(1):
                        dc[kind + '0'] += 1
                else:
                    dc[kind + '-noparen'] += 1
            defs[rel] = {'label': label, 'c': dc}
        ext = rel[rel.rfind('.'):]
        for lineno_raw, raw in enumerate(raw_lines, 1):
            mm = R_RAW_CARRAY.search(raw)
            if mm and not R_KEYWORD.search(masked[lineno_raw - 1]):
                hashpos = raw.find('#')
                kind = 'comment' if 0 <= hashpos < mm.start() else 'string literal'
                raw_carray.append((rel, lineno_raw, kind, raw.strip()[:140]))
        for ln, (mline, ctxs) in enumerate(zip(masked, ctxmap), 1):
            if not mline.strip():
                continue
            found = []
            classify_line(mline, ctxs, ln, found, ext == '.lm1')
            for shape, lineno, pos in found:
                counts[shape] += 1
                rows.append((rel, ext, label, lineno, shape, raw_lines[lineno - 1].strip()))
    return {'files': files, 'counts': counts, 'rows': rows, 'raw_carray': raw_carray, 'defs': defs}


def include_tsv(shape):
    return not (shape.startswith('norm/ptr-untyped') or shape.startswith('norm/arr-') or shape.startswith('info/'))


def write_tsv(rows, path):
    with open(path, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('file\tline\tshape\ttext\n')
        for rel, ext, label, ln, shape, text in rows:
            if include_tsv(shape):
                fh.write('%s\t%d\t%s\t%s\n' % (rel, ln, shape, text.replace('\t', ' ')[:160]))


def fam(shape):
    if shape.startswith('ptr/postfix-'):
        return 'postfix'
    if shape.startswith('ptr/3arg-'):
        return '3arg'
    if shape.startswith('ptr/2arg-'):
        return '2arg'
    if shape.startswith('ptr/type-first-'):
        return 'type-first'
    if shape.startswith('arr/postfix-'):
        return 'arr-postfix'
    if shape.startswith('arr/bare-colon-'):
        return 'arr-bare'
    if shape.startswith('arr/pointer-prefix-bracket-'):
        return 'arr-ptr-bracket'
    if shape == 'arr/keyword-block-c.array':
        return 'c.array'
    if shape == 'arr/keyword-block-array':
        return 'array:'
    if shape.startswith('review/'):
        return 'flagged'
    if shape.startswith('other/'):
        return 'other'
    if shape.startswith('norm/ptr-typed-'):
        return 'norm @T:'
    return None


FAMILY_ORDER = ['postfix', '3arg', '2arg', 'type-first', 'arr-postfix', 'arr-bare', 'arr-ptr-bracket',
                'c.array', 'array:', 'flagged', 'other', 'norm @T:']

DESC = {
    'ptr/postfix-decl': 'T@: name value (postfix declaration)',
    'ptr/postfix-formal': 'T@: name in a formal (postfix)',
    'ptr/postfix-cast': '(cast: (T@) x), postfix type in a cast',
    'ptr/postfix-result': 'result T@ (postfix)',
    'ptr/postfix-sizeof': 'sizeof(T@), postfix type in sizeof',
    'ptr/postfix-other': 'T@ in another position (return:, signature notation, parser fragments)',
    'ptr/3arg-decl': '@: name T value, concrete T (design rows 5 and 9; incl. @: name void v)',
    'ptr/2arg-decl': '@: name T, concrete T without a value (design row 6)',
    'ptr/2arg-formal': '(@: name T), concrete T in a formal (design row 7)',
    'ptr/2arg-result': 'result @: T (design row 8)',
    'ptr/2arg-cast': '(cast: (@: T) x), type after the colon in a cast',
    'ptr/type-first-decl': '@: T name value, concrete T before the name (norm is @T: name)',
    'ptr/type-first-formal': '(@: T name), concrete T before the name in a formal',
    'review/ptr-role-or-type-cap-decl': '@: name Cap, capitalised word after the name: a Structure role (kept) or an unlisted type (old)',
    'review/ptr-offlist-3tok-decl': '@: name word value, off-list word followed by a value',
    'review/ptr-offlist-formal': '(@: name word), off-list word in a formal (a formal has no value, so the word is a type)',
    'review/ptr-offlist-result': 'result @: Word, off-list word as result',
    'review/ptr-offlist-cast': '(cast: (@: Word) x), off-list word in a cast',
    'review/ptr-type-first-offlist-decl': '@: Cap name, capitalised word before the name (declaration)',
    'review/ptr-type-first-offlist-formal': '(@: Cap name), as above, in a formal',
    'review/arr-postfix-offlist-decl': 'Cap[...]: name, postfix array of an off-list base',
    'review/arr-postfix-offlist-formal': 'Cap[...]: name in a formal, off-list base',
    'review/arr-postfix-offlist-cast': 'Cap[...] in a cast, off-list base',
    'review/arr-postfix-offlist-result': 'Cap[...] as result, off-list base',
    'review/arr-postfix-empty-lower-decl': 'lower-case[]: name, empty brackets on a lower-case base',
    'arr/postfix-decl': 'T[...]: name, postfix array declaration (concrete T)',
    'arr/postfix-formal': 'T[...]: name in a formal (postfix array)',
    'arr/postfix-cast': '(cast: (T[]) x), postfix array type in a cast',
    'arr/postfix-result': 'result T[] (postfix array)',
    'arr/bare-colon-type-decl': '[...]: T name, element type after the colon',
    'arr/bare-colon-type-formal': '([...]: T name) in a formal, element type after the colon',
    'arr/bare-colon-name-only-decl': '[...]: name, no element type',
    'arr/bare-colon-name-only-formal': '([...]: name) in a formal, no element type',
    'arr/pointer-prefix-bracket-decl': '@[...]: name, pointer to array without an element type',
    'arr/keyword-block-c.array': 'c.array: block (L2 section 19: no entity c.array)',
    'arr/keyword-block-array': 'array: block keyword (not in the norm)',
    'norm/ptr-typed-decl': '@T: name (norm)',
    'norm/ptr-typed-formal': '@T: name in a formal (norm)',
    'norm/ptr-typed-cast': '(cast: (@T) x) (norm)',
    'norm/ptr-typed-result': 'result @T (norm)',
    'norm/ptr-typed-sizeof': 'sizeof(@T) (norm)',
    'norm/ptr-counted-decl': '@(N)T: name (norm, section 6)',
    'norm/ptr-grouped-result': 'result @(T) (norm, section 2)',
    'norm/ptr-grouped-cast': '(cast: (@(T)) x) (norm)',
    'norm/ptr-grouped-sizeof': 'sizeof(@(T)) (norm)',
    'norm/ptr-untyped-decl': '@: name value or @: name (norm, kept)',
    'norm/ptr-untyped-formal': '@: name in a formal (norm, kept)',
    'norm/ptr-untyped-cast': '(cast: (@) x) (norm)',
    'norm/ptr-untyped-result': 'result @ (norm)',
    'norm/ptr-untyped-decl-path': '@: name Box\\x (path value, norm)',
    'norm/arr-prefix-decl': '[dims]T: name, with a value or not (norm, sections 1, 2, 6)',
    'norm/arr-prefix-ptr-elem-decl': '[]@: name (norm, section 2)',
    'norm/arr-prefix-cast': '([]T) x (norm)',
    'norm/arr-prefix-result': 'result []T (norm)',
    'other/ptr-group-noncount-decl': '@(...): with a group that is no count (not classified)',
    'other/ptr-group-noncount-formal': '@(...) in a formal with a group that is no count',
    'other/ptr-group-noncount-cast': '@(...) in a cast with a group that is no count',
    'other/ptr-group-noncount-result': '@(...) as result with a group that is no count',
    'other/parser-fragment-noname-decl': '@: with no name (parser test fragment)',
    'other/ptr-noname-cast': '(@:) in a cast with no type',
    'other/ptr-noname-result': '@: with no type as result',
    'other/arr-bare-colon-decl': '[]: followed by neither a type nor a name (parser fragment)',
    'info/arr-element-colon-write': 'name[i]: v, an element write in colon form (not a declaration)',
    'l1/ptr-grouped-decl': 'L1: @(T) without a colon in a declaration (L1 spelling or address-of)',
    'l1/ptr-grouped-formal': 'L1: (const: @(char a)) formal in the L1 spelling',
    'l1/ptr-grouped-result': 'L1: result @(T), the L1 spelling (L1 section 19 unifies)',
    'l1/ptr-grouped-cast': 'L1: cast @(T)',
    'l1/ptr-grouped-sizeof': 'L1: sizeof(@(T))',
}


def md_table(headers, rows):
    out = ['| ' + ' | '.join(headers) + ' |', '|' + '|'.join(['---'] * len(headers)) + '|']
    for r in rows:
        out.append('| ' + ' | '.join(str(c) for c in r) + ' |')
    return '\n'.join(out)


def unscanned_leaf_writer_dirs():
    out = []
    base = os.path.join(REPO, 'dev', 'leaf_writer')
    for ex in sorted(os.listdir(base)):
        exdir = os.path.join(base, ex)
        if not os.path.isdir(exdir):
            continue
        for name in sorted(os.listdir(exdir)):
            full = os.path.join(exdir, name)
            if not os.path.isdir(full) or name.startswith('l1_2') or name.startswith('l1_3'):
                continue
            n = 0
            for dp, dn, fn in os.walk(full):
                n += sum(1 for f in fn if f.endswith(SCAN_EXT))
            if n:
                out.append('dev/leaf_writer/%s/%s (%d files)' % (ex, name, n))
    return out


def write_md(res, path):
    rows = res['rows']
    counts = res['counts']
    files = res['files']
    per_scope = collections.Counter(label for label, rel in files)
    file_hits = collections.defaultdict(collections.Counter)
    for rel, ext, label, ln, shape, text in rows:
        file_hits[rel][shape] += 1

    def total(prefixes, l1=None):
        t = 0
        for shape, c in counts.items():
            if any(shape.startswith(p) for p in prefixes):
                t += c
        return t

    def total_l1(prefixes):
        t = 0
        for rel, ext, label, ln, shape, text in rows:
            if ext == '.lm1' and any(shape.startswith(p) for p in prefixes):
                t += 1
        return t

    def total_l2(prefixes):
        t = 0
        for rel, ext, label, ln, shape, text in rows:
            if ext != '.lm1' and any(shape.startswith(p) for p in prefixes):
                t += 1
        return t

    old_ptr = ['ptr/']
    old_arr = ['arr/postfix-', 'arr/bare-colon-', 'arr/pointer-prefix-bracket-']
    kw = ['arr/keyword-block-']
    flagged = ['review/']
    others = ['other/']
    norm_typed = ['norm/ptr-typed-', 'norm/ptr-counted-', 'norm/ptr-grouped-']
    norm_arr = ['norm/arr-']
    norm_untyped = ['norm/ptr-untyped-']
    l1_shapes = ['l1/']

    L = []
    L.append('# INVENTORY-B: withdrawn pointer and array forms in the sources and tests')
    L.append('')
    L.append('Haiku, 1 Dec 2026. Request FABLE-OPUS-POINTER-FORMS-20261201-01, part B, with its addition (array forms)')
    L.append('and Fable\'s review 95f59495f (the c.array lines of the kernel sources; the L1 files listed apart).')
    L.append('Read only: no source, test or document was changed. The scanner is `inventory_b.py` in this folder; run')
    L.append('`python dev/pointer_forms/haiku/inventory_b.py` from anywhere to rebuild both files. The rows are in')
    L.append('`INVENTORY-B.tsv` (file, line, shape, text; the norm untyped and the norm array rows are counted here only).')
    L.append('')
    L.append('## 0. Summary')
    L.append('')
    L.append('| what | L2 (.lm2, .lm3, .lmx) | L1 (.lm1) |')
    L.append('|---|---|---|')
    L.append('| withdrawn pointer occurrences (`ptr/*`) | %d | %d |' % (total_l2(old_ptr), total_l1(old_ptr)))
    L.append('| withdrawn array declarations (`arr/*` except keyword blocks) | %d | %d |' % (total_l2(old_arr), total_l1(old_arr)))
    L.append('| `c.array:` blocks | %d | %d |' % (total_l2(['arr/keyword-block-c.array']), total_l1(['arr/keyword-block-c.array'])))
    L.append('| `array:` keyword blocks (not in the norm) | %d | %d |' % (total_l2(['arr/keyword-block-array']), total_l1(['arr/keyword-block-array'])))
    L.append('| flagged for a person (`review/*`) | %d | %d |' % (total_l2(flagged), total_l1(flagged)))
    L.append('| not classified (`other/*`) | %d | %d |' % (total_l2(others), total_l1(others)))
    L.append('| norm `@T:` occurrences (`norm/ptr-typed-*`) | %d | %d |' % (total_l2(['norm/ptr-typed-']), total_l1(['norm/ptr-typed-'])))
    L.append('')
    L.append('Files scanned: %d. Occurrences in all: %d. The norm untyped and norm array occurrences are not listed'
             ' row by row: untyped pointers %d, array norm %d.' % (
                 len(files), len(rows), total(norm_untyped), total(norm_arr)))
    L.append('')
    L.append('## 1. Scope')
    L.append('')
    scope_rows = [
        ('selfbuild/src/l2src', per_scope.get('selfbuild/src/l2src', 0), '.lm2', 'kernel L2 sources'),
        ('selfbuild/src/l1src', per_scope.get('selfbuild/src/l1src', 0), '-', 'does not exist in the tree: 0 files'),
        ('selfbuild/tests (all subfolders)', per_scope.get('selfbuild/tests', 0), '.lm2, .lm3',
         'there is no `all` folder; the whole tree is scanned (graph, dyn, lib, os, os_twins, bits, cdoor, rr2, sha, suite, root files)'),
        ('tests (root)', per_scope.get('tests', 0), '.lm1, .lm2, .lm3, .lmx',
         'includes the L1 files (.lm1: tests/parser/imported/02-lingvamyxa/l1src and tests/l1) and the retired .lmx examples'),
        ('dev/leaf_writer, L1.2 and L1.3 copies', per_scope.get(LW_LABEL, 0), '.lm2',
         'haiku and helper: l1_2_rows, l1_2_sites, l1_3, l1_3_sites; sonnet: l1_2, l1_3'),
    ]
    L.append(md_table(['scope', 'files', 'extensions', 'note'], scope_rows))
    L.append('')
    lw_not = unscanned_leaf_writer_dirs()
    L.append('Not scanned (dev/leaf_writer folders that are not L1.2 or L1.3 by name): ' + ', '.join(lw_not) + '. '
             'Their L2 and L1 files are outside the scope the request gave; Fable can ask for them.')
    L.append('')
    L.append('## 2. The norm and the withdrawn forms used')
    L.append('')
    L.append('- Norm (kept): TYPE_DECLARATION_FORMS section 1 (`@Model: p`, `@int: left`, `[]Model: arr`, `[]int: values [1 2 3]`,'
             ' the anonymous `[]int: [1 2 3]`), section 2 (`@@int`, `[]@int`, `@[]int`, `[][]int`, `[2][5]int`, `[]@`,'
             ' `@[]@int`, grouped `@(Model)`), section 6 (`[](N)T`, `@(N)T`, `[](sizes)T`), and L2 section 18'
             ' (`@Type: name value`, `@: name value`, `@: p Model` with a role).')
    L.append('- Withdrawn: design section 3 (the postfix `T@:`, the casts `(T@)`, `sizeof(T@)`, the result `T@`, `@: name T v`,'
             ' `@: name T`, the formal `(@: p int)`, the result `@: T`, `@: name void v`). Also the type before the name'
             ' (`@: T name`), which is not in the norm (the norm puts the type before the colon).')
    L.append('- Concrete types: the primitive C words the tree uses (int, char, void, size_t, unsigned, and the other C'
             ' primitives in the scanner, an approximation of the profile rows to check against the profile table) and the'
             ' c.* door types (`c.LmxArena`, `c.FILE`, `c.L2Tm`; a `c.` name with a lower-case letter). A bare word that is'
             ' neither is off-list.')
    L.append('- Off-list words (author rule: "a word not on the list is flagged for a person, never guessed"): after `@: name`,'
             ' a lower-case off-list word in a declaration is a value or role (norm, kept); a capitalised one is flagged;'
             ' in a formal, any off-list word is flagged (a formal has no value, so the word must be a type); in a result or'
             ' cast, an off-list word is flagged.')
    L.append('- Arrays: the norm is `[dims]T: name` with `dims` any run of `[]`, `[N]`, `[](N)`, `[](sizes)`, `@` (sections 1, 2, 6)'
             ' and the anonymous `[]T: [ ... ]`. Old: the postfix `T[...]: name`; `[]: T name` (type after the colon); `[]: name`'
             ' (no element type); `@[]: name` (no type); `c.array:` and `array:` blocks. `name[i]: v` is an element write, not a'
             ' declaration, and is counted as info only.')
    L.append('- Context: formal (the parentheses after `fn:`/`sub:` and `args:`), result (after the formal group), cast (the group'
             ' after `cast:`), decl (the rest). A `sub:` header whose group holds body declarations counts those as formals.')
    L.append('- Masking: string literals are blanked and `#` comments are cut before matching. The generated L2 text inside'
             ' string literals (for example the kernel\'s code generators) is therefore not counted.')
    L.append('')
    L.append('## 3. Counts by shape (all scanned files)')
    L.append('')
    shape_rows = []
    for shape in sorted(counts):
        if not (shape.startswith('ptr/') or shape.startswith('arr/') or shape.startswith('review/')
                or shape.startswith('other/') or shape.startswith('norm/') or shape.startswith('info/')
                or shape.startswith('l1/')):
            continue
        l2 = sum(1 for r in rows if r[4] == shape and r[1] != '.lm1')
        l1 = sum(1 for r in rows if r[4] == shape and r[1] == '.lm1')
        shape_rows.append((shape, counts[shape], l2, l1, DESC.get(shape, '')))
    L.append(md_table(['shape', 'total', 'L2 files', 'L1 files', 'meaning'], shape_rows))
    L.append('')
    L.append('The `norm/ptr-untyped-*`, `norm/arr-*` and `info/*` shapes are counted in this table but are not in the TSV.')
    L.append('')
    L.append('## 4. c.array blocks (the kernel sources, each file:line)')
    L.append('')
    kern = [(r[0], r[3], r[5]) for r in rows if r[4] == 'arr/keyword-block-c.array' and r[0].startswith('selfbuild/src/l2src')]
    kern_raw = [x for x in res['raw_carray'] if x[0].startswith('selfbuild/src/l2src')]
    L.append('Kernel sources (`selfbuild/src/l2src`): **%d** `c.array:` blocks. The text `c.array:` occurs %d times there as raw text,'
             ' none of them a block (each is a comment or a string literal, listed below).' % (len(kern), len(kern_raw)))
    L.append('')
    L.append(md_table(['file', 'line', 'where', 'text'], kern_raw) if kern_raw else 'No raw occurrence in the kernel.')
    L.append('')
    L.append('All `c.array:` blocks in scope (none in the kernel; the rest are in the L1 tests and one L2 test):')
    L.append('')
    all_ca = [(r[0], r[3], r[5][:120]) for r in rows if r[4] == 'arr/keyword-block-c.array']
    L.append(md_table(['file', 'line', 'text'], all_ca) if all_ca else 'none')
    L.append('')
    per_ca = collections.Counter(r[0] for r in rows if r[4] == 'arr/keyword-block-c.array')
    L.append('Count per file: ' + (', '.join('%s %d' % (f, c) for f, c in sorted(per_ca.items())) if per_ca else 'none') + '.')
    L.append('')
    L.append('## 5. L1 files (.lm1), listed apart')
    L.append('')
    L.append('The L1 files are in `tests/parser/imported/02-lingvamyxa`: `l1src/make.lm1` (the only `l1src` folder in the'
             ' tree) and `tests/l1/*.lm1`. The L1 spelling (`@: T name`, `@(T)`) is the one the unified spelling of L1 section 19'
             ' replaces (`@int: p`); the rules above are applied to them as they are, so the shapes below are candidates.')
    L.append('')
    l1_counts = collections.Counter()
    l1_files = collections.Counter()
    for rel, ext, label, ln, shape, text in rows:
        if ext == '.lm1':
            l1_counts[shape] += 1
            l1_files[rel] += 1
    l1_rows = [(s, c, DESC.get(s, '')) for s, c in sorted(l1_counts.items())]
    L.append(md_table(['shape', 'count', 'meaning'], l1_rows) if l1_rows else 'none')
    L.append('')
    L.append('L1 files: %d, with occurrences in %d of them.' % (
        sum(1 for lab, rel in files if rel.endswith('.lm1')), len(l1_files)))
    L.append('')
    l1_per = []
    for rel in sorted(l1_files):
        fam_counts = collections.Counter()
        for r in rows:
            if r[0] == rel:
                f = fam(r[4])
                if f:
                    fam_counts[f] += 1
                elif r[4].startswith('l1/'):
                    fam_counts['l1 spelling'] += 1
                else:
                    fam_counts['other shapes'] += 1
        l1_per.append([rel] + [fam_counts.get(f, 0) for f in FAMILY_ORDER] + [fam_counts.get('l1 spelling', 0)])
    L.append(md_table(['file'] + FAMILY_ORDER + ['l1 spelling'], l1_per) if l1_per else 'none')
    L.append('')
    L.append('The `@: T name` (type before the name) rows of the L1 files are the `ptr/type-first-*` shape in the TSV, with file:line.')
    L.append('')
    L.append('## 6. Per file (L2 files: .lm2, .lm3, .lmx), files with an occurrence in an old, flagged or other shape')
    L.append('')
    per_file = []
    for rel in sorted(file_hits):
        if rel.endswith('.lm1'):
            continue
        fam_counts = collections.Counter()
        for shape, c in file_hits[rel].items():
            f = fam(shape)
            if f:
                fam_counts[f] += c
        if not any(fam_counts.get(f, 0) for f in FAMILY_ORDER if f != 'norm @T:'):
            continue
        per_file.append([rel] + [fam_counts.get(f, 0) for f in FAMILY_ORDER])
    L.append(md_table(['file'] + FAMILY_ORDER, per_file) if per_file else 'none')
    L.append('')
    L.append('Files in scope with no occurrence of these families: %d.' % (
        sum(1 for lab, rel in files if not rel.endswith('.lm1') and rel not in file_hits and not any(
            fam(s) for s in file_hits.get(rel, {})))))
    L.append('')
    L.append('## 7. Per directory (the first three path parts)')
    L.append('')
    dir_counts = collections.defaultdict(collections.Counter)
    dir_files = collections.Counter()
    for lab, rel in files:
        key = '/'.join(rel.split('/')[:3])
        dir_files[key] += 1
    for rel, ext, label, ln, shape, text in rows:
        key = '/'.join(rel.split('/')[:3])
        f = fam(shape)
        if f:
            dir_counts[key][f] += 1
    dir_rows = []
    for key in sorted(dir_files):
        dc = dir_counts.get(key, collections.Counter())
        dir_rows.append([key, dir_files[key]] + [dc.get(f, 0) for f in FAMILY_ORDER])
    L.append(md_table(['directory', 'files'] + FAMILY_ORDER, dir_rows))
    L.append('')
    L.append('## 8. What Fable and Opus must decide')
    L.append('')
    L.append('- The flagged rows (`review/*`): a capitalised word after `@: name`, any off-list word in a formal, and the'
             ' capitalised bases of postfix arrays. A Structure role is norm; an unlisted type is old. The list of concrete'
             ' types decides; the scanner does not guess.')
    L.append('- The concrete list: the primitive words are the C words in use (`double`, `float`, `long`, `short` among them).'
             ' If a word is not a profile row, its rows move from old to flagged.')
    L.append('- `ptr/2arg-cast` (`(cast: (@: T) x)`) is old by analogy with the result rule `@: T` to `@T` (design section 3,'
             ' row 8); the design table lists only the result, so Opus should confirm the cast.')
    L.append('- `ptr/postfix-other` (return:, `::` signature notation, parser fragments) and `other/*` are not classified further.')
    L.append('- The kernel has no `c.array:` block; the `array:` and `c.array:` blocks in tests are for the parser tests.')
    L.append('- Limits: the classification is textual. The parenthesised group after `sub:` may hold body declarations, which are'
             ' then counted as formals. Declarations split over several lines are matched line by line.')
    L.append('')
    defs = res['defs']
    L.append('## 9. fn: and sub: definitions, kept apart (Fable review 7712636f3, point 3)')
    L.append('')
    L.append('A definition is a line whose head is `fn:` or `sub:`, followed by a name and a formal group on the same line,'
             ' after string literals and comments are masked. Scope: the kernel sources (`selfbuild/src/l2src`) and the tests'
             ' (`selfbuild/tests`, `tests`); the copies under `dev/leaf_writer` are not counted. `fn col 0` and `sub col 0`'
             ' count the definitions that start at column 0; `no formal group` counts the heads without a formal group on the'
             ' same line. The L1 files (.lm1) are listed apart.')
    L.append('')
    for title, exts in (('### L2 files (.lm2, .lm3, .lmx)', ('.lm2', '.lm3', '.lmx')), ('### L1 files (.lm1)', ('.lm1',))):
        rows9 = []
        tot = collections.Counter()
        nfiles = 0
        for lab, rel in sorted(res['files'], key=lambda x: x[1]):
            if lab == LW_LABEL or not rel.endswith(exts):
                continue
            nfiles += 1
            c = defs.get(rel, {}).get('c', collections.Counter())
            tot.update(c)
            if c['fn'] or c['sub'] or c['fn-noparen'] or c['sub-noparen']:
                rows9.append([rel, c['fn'], c['sub'], c['fn0'], c['sub0'], c['fn-noparen'] + c['sub-noparen']])
        L.append(title)
        L.append('')
        L.append(md_table(['file', 'fn', 'sub', 'fn col 0', 'sub col 0', 'no formal group'], rows9) if rows9 else 'none')
        L.append('')
        L.append('Total: fn %d, sub %d (col 0: fn %d, sub %d; no formal group %d); files in scope %d, with a head %d.' % (
            tot['fn'], tot['sub'], tot['fn0'], tot['sub0'], tot['fn-noparen'] + tot['sub-noparen'], nfiles, len(rows9)))
        L.append('')
    text = '\n'.join(L) + '\n'
    with open(path, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(text)


def main():
    res = run()
    write_tsv(res['rows'], os.path.join(HERE, 'INVENTORY-B.tsv'))
    write_md(res, os.path.join(HERE, 'INVENTORY-B.md'))
    total_rows = len(res['rows'])
    print('files', len(res['files']), 'occurrences', total_rows)
    for shape, c in sorted(res['counts'].items(), key=lambda kv: (-kv[1], kv[0])):
        print('%8d  %s' % (c, shape))


if __name__ == '__main__':
    main()
