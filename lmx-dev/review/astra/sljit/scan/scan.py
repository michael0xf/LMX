#!/usr/bin/env python3
"""Enumerate calls on both sides of a C operator or in sibling arguments."""
import argparse
from collections import Counter, defaultdict
import ctypes as c
from ctypes.util import find_library
from hashlib import sha256
from itertools import combinations, product
import os
import re
from pathlib import Path


class Cursor(c.Structure):
    _fields_ = [('kind', c.c_int), ('extra', c.c_int), ('data', c.c_void_p * 3)]


class Location(c.Structure):
    _fields_ = [('data', c.c_void_p * 2), ('index', c.c_uint)]


class String(c.Structure):
    _fields_ = [('data', c.c_void_p), ('private_flags', c.c_uint)]


def bind(name, ret, *args):
    fn = getattr(lib, 'clang_' + name)
    fn.argtypes, fn.restype = args, ret
    return fn


def string(s):
    try:
        return (get_string(s) or b'').decode()
    finally:
        dispose_string(s)


def children(cursor):
    result = []
    visit(cursor, collect, result)
    return result


def position(cursor):
    line, col = c.c_uint(), c.c_uint()
    expansion(location(cursor), None, c.byref(line), c.byref(col), None)
    return line.value, col.value


def parse(source, args):
    index = bind('createIndex', ptr, integer, integer)(0, 0)
    load = bind('parseTranslationUnit', ptr, ptr, charp, c.POINTER(charp), integer,
                ptr, integer, integer)
    flags = (charp * len(args))(*(os.fsencode(a) for a in args))
    tu = load(index, os.fsencode(source), flags, len(flags), None, 0, 0)
    if not tu:
        raise SystemExit('libclang could not parse the source')
    error = False
    for n in range(bind('getNumDiagnostics', integer, ptr)(tu)):
        diag = bind('getDiagnostic', ptr, ptr, integer)(tu, n)
        if bind('getDiagnosticSeverity', integer, ptr)(diag) >= 3:
            print(string(bind('formatDiagnostic', String, ptr, integer)(diag, 3)))
            error = True
        bind('disposeDiagnostic', None, ptr)(diag)
    if error:
        raise SystemExit('C errors, no counts')
    return index, tu


def scan(cursor, owner, sites, stats):
    # CXCursorKind values from clang-c/Index.h. Ignore unevaluated sizeof and
    # alignof. Never combine statements, the branches of ?: or the two sides
    # of &&, || and comma. Propagate each branch's calls to outer expressions.
    kind = cursor.kind
    if kind == 136 or 106 <= kind <= 110 or kind in (101, 43):
        return []
    groups = [calls for child in children(cursor)
              if (calls := scan(child, owner, sites, stats))]
    calls = [call for group in groups for call in group]
    if len(groups) > 1 and kind in (103, 113, 114, 115):
        op = {103: 'args', 113: '[]'}.get(kind)
        if not op:
            op = string(operator(binary(cursor)))
            if not op:
                raise ValueError(position(cursor))
        if op not in ('&&', '||', ','):
            pairs = Counter(tuple(sorted(pair)) for a, b in combinations(groups, 2)
                            for pair in product(a, b))
            sites.append((*position(cursor), owner, op, pairs))
    if kind == 103:  # CallExpr. Its own evaluation follows its operands.
        stats['calls'] += 1
        calls.append(string(spelling(cursor)) or '<indirect>')
    return calls


# This manual review refers only to one exact output, never to a line
# in a different translation. Locations are checked against both callees.
REFERENCE = '6d50b33067c2ebd78022fa32772593e9cd5d396ec6e41bb06736351b09b7e9c4'
REVIEW = {
    171172: ('diagnostic', '!=', 'Walk_state_many_slot_to_size_t_shaped',
             'Walk_state_many_slot_to_size_t_shaped'),
    107253: ('arena', 'args', 'Unit_state_holder_to_ref_lmx_printed',
             'Unit_state_holder_to_ref_lmx_printed'),
    139627: ('cache?', '+', 'Walk_state_holder_name_to_size_t_occurre',
             'Walk_state_holder_name_to_size_t_occurre'),
    172123: ('intern?', 'args', 'Walk_state_place_name_to_ref_lmx_of',
             'Walk_state_slot_to_ref_lmx_array_typed'),
}


def category(line, op, pairs):
    if line in REVIEW:
        label, expected, a, b = REVIEW[line]
        if op != expected or not any(x.startswith('l_' + a + '_') and
                                     y.startswith('l_' + b + '_') for x, y in pairs):
            raise SystemExit(f'review out of date at line {line}')
        return label
    checked = 'l_Records_owner_index_input_to_ref_read_'
    if any(x.startswith(checked) and y.startswith(checked) for x, y in pairs):
        return 'graph?'
    return 'other'


def alternatives(source):
    # Audit the exact source branches skipped in the Linux run. This is
    # lexical, before expanding platform headers. In this output each
    # statement fits on one line. Include ')(' and '](' for indirect calls,
    # even though all such hits here turn out to be casts.
    branch = None
    count, hits = Counter(), []
    for i, line in enumerate(source.read_text().splitlines(), 1):
        if line.startswith('#if defined(_WIN32)'):
            branch = 'windows'
        elif line.startswith('#elif defined(__APPLE__)'):
            branch = 'mac'
        elif line.startswith(('#else', '#endif')):
            branch = None
        elif branch:
            count[branch] += 1
            if not line.strip() or line.startswith(('#include', 'static ', '/*')):
                continue
            if not line.endswith((';', '{', '}')) or line.count('(') != line.count(')'):
                raise SystemExit(f'check multiline statement at {i}')
            words = re.findall(r'(\b\w+|[)\]])\s*\(', line)
            if sum(w not in ('if', 'while', 'return', 'sizeof', 'offsetof') for w in words) > 1:
                hits.append(i)
    print('additional source lines', dict(count), 'reviewed lines', *hits)
    if count != {'windows': 442, 'mac': 53} or hits != [
            20975, 21071, 21090, 21765, 21770, 21785, 21833, 21913, 21939, 22087, 22093]:
        raise SystemExit('the review of alternative branches needs updating')


def report(sites, stats, args):
    digest = sha256(args.source.read_bytes()).hexdigest()
    print('sha256', digest)
    print('functions', stats['functions'], 'calls', stats['calls'])
    nlines = len({s[0] for s in sites})
    methods = len({s[2] for s in sites})
    print('sites', len(sites), 'lines', nlines, 'methods', methods)
    operators = Counter(s[3] for s in sites)
    print('operators', dict(operators.most_common()))
    review = defaultdict(list)
    pairs = Counter()
    for line, col, owner, op, seen in sorted(sites):
        pairs.update(seen)
        label = category(line, op, seen) if digest == REFERENCE else 'unreviewed'
        review[label].append(line)
        if args.sites:
            print(f'{line}:{col}', label, owner, op,
                  *(f'{x}/{y}*{count}' for (x, y), count in sorted(seen.items())))
    print('call pairs', sum(pairs.values()), 'distinct name pairs', len(pairs))
    for label, lines in sorted(review.items()):
        print(label, len(lines), *([] if label in ('other', 'unreviewed') else lines))
    if digest == REFERENCE:
        alternatives(args.source)
    if args.check:
        if (digest != REFERENCE or stats != {'functions': 4087, 'calls': 36787}
                or (nlines, methods, sum(pairs.values()), len(pairs)) != (688, 463, 19628, 111)
                or operators != {'args': 57, '==': 319, '!=': 318, '+': 3,
                                 '>=': 3, '>': 3, '^': 2, '<': 2, '=': 1}
                or any(review.get(row[0]) != [line] for line, row in REVIEW.items())
                or len(review['graph?']) != 17):
            raise SystemExit('different input or result from 234cm')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('--sites', action='store_true', help='print one row per site')
    parser.add_argument('--check', action='store_true', help='require the 234cm counts and digest')
    parser.add_argument('flags', nargs='*')
    args = parser.parse_args()
    name = os.getenv('LIBCLANG') or find_library('clang-19') or find_library('clang')
    if not name:
        raise SystemExit('Set LIBCLANG to the path of libclang 17 or later')
    lib = c.CDLL(name)
    ptr, integer, charp = c.c_void_p, c.c_int, c.c_char_p
    visitor = c.CFUNCTYPE(integer, Cursor, Cursor, c.py_object)
    visit = bind('visitChildren', c.c_uint, Cursor, visitor, c.py_object)

    @visitor
    def collect(child, parent, result):
        result.append(child)
        return 1  # CXChildVisit_Continue

    get_string = bind('getCString', charp, String)
    dispose_string = bind('disposeString', None, String)
    location = bind('getCursorLocation', Location, Cursor)
    expansion = bind('getExpansionLocation', None, Location, ptr, ptr, ptr, ptr)
    in_file = bind('Location_isFromMainFile', integer, Location)
    spelling = bind('getCursorSpelling', String, Cursor)
    definition = bind('isCursorDefinition', integer, Cursor)
    binary = bind('getCursorBinaryOperatorKind', integer, Cursor)
    operator = bind('getBinaryOperatorKindSpelling', String, integer)
    flags = ['-std=gnu11', *args.flags]
    index, tu = parse(args.source, flags)
    root = bind('getTranslationUnitCursor', Cursor, ptr)(tu)
    functions = [d for d in children(root)
                 if d.kind == 8 and in_file(location(d)) and definition(d)]
    sites, stats = [], Counter(functions=len(functions))
    for method in functions:
        scan(method, string(spelling(method)), sites, stats)
    report(sites, stats, args)
    bind('disposeTranslationUnit', None, ptr)(tu)
    bind('disposeIndex', None, ptr)(index)
