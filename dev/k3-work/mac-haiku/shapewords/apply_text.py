#!/usr/bin/env python3
# shapewords, text anchors (mac-haiku, 29 December 2026; mac-numbers' request). apply.py takes sites by line number of 232K and
# stops on 232N (the walk lines moved by +8 after line 14145). This version takes each site by its text: the old call, the
# method that holds it, and the index of the occurrence inside that method. The count of all old calls in each file is asserted.
#
#   python3 apply_text.py <root>            dry run: checks every anchor, prints the plan, writes nothing
#   python3 apply_text.py <root> --write    writes kernel/walk.lm2 and kernel/interpreter.lm2 under <root>
#
# <root> is the folder with kernel/ (lmx-dev/kernel-3 of the tree). Base: c2409cf9d with 232.patch applied (232N).
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
OLD_SHAPE = "the Array does not take that shape: its written extents and the source's differ"
OLD_COUNT = 'an Array of a written shape takes exactly the count of its extents'
HEADER = re.compile(r'^        ([A-Za-z_][A-Za-z0-9_]*):\s*$')

# (file, method, index of the occurrence of this old call inside the method, receiver, source, old words, 232K line)
SITES = [
    ('walk', 'state_array_text_to_int', 0, 'into', 'from', OLD_SHAPE, 4240),
    ('walk', 'state_slot_indent_text_to_int_chosen', 0, 'kind', 'taken', OLD_COUNT, 7367),
    ('walk', 'state_slot_indent_text_to_int', 0, 'kind', 'given_array', OLD_COUNT, 12936),
    ('walk', 'state_type_value_name_to_int_elements', 0, 'into', 'from', OLD_SHAPE, 17956),
    ('walk', 'state_slot_binding_text_to_int', 0, 'wanted_array', 'had_array', OLD_COUNT, 39180),
    ('interp', 'state_type_slot_object_to_int', 0, 'type', 'Records\\value\\type_of(source)', OLD_SHAPE, 3878),
    ('interp', 'state_slot_to_int', 0, 'type', 'Records\\value\\type_of((cast: (@byte) written_array))', OLD_SHAPE, 8197),
    ('interp', 'state_slot_kind_same_position_from_count_to_int', 0, 'kind', 'answer\\type', OLD_SHAPE, 11255),
    ('interp', 'state_slot_same_position_from_count_to_int', 0, 'type', 'answer\\type', OLD_SHAPE, 11324),
    ('interp', 'state_slot_same_position_from_count_to_int', 1, 'kind', 'given\\type', OLD_SHAPE, 11412),
]
# the count of every old call in the file, held sites included: a different count means the tree is not the base
EXPECTED_TOTAL = {('walk', OLD_SHAPE): 10, ('walk', OLD_COUNT): 3, ('interp', OLD_SHAPE): 9}
FILES = {'walk': 'kernel/walk.lm2', 'interp': 'kernel/interpreter.lm2'}
HELPER = {'walk': 'helper_walk.txt', 'interp': 'helper_interp.txt'}
ANCHOR = {'walk': '        state_type_value_name_to_int_elements:', 'interp': '        state_type_shape_to_int:'}
NAME = {'walk': 'Walk', 'interp': 'Interpreter'}


def call_old(kind, words):
    return NAME[kind] + '\\state_rule_to_int\\refuse(state "' + words + '")'


def call_new(kind, recv, src, words):
    return NAME[kind] + '\\state_shape_words_to_int\\refuse(state ' + recv + ' ' + src + ' "' + words + '")'


def occurrences(lines, kind, words):
    """(line index, enclosing method, index inside that method) of every old call with these words."""
    old = call_old(kind, words)
    out, method, seen = [], '?', {}
    for i, line in enumerate(lines):
        m = HEADER.match(line)
        if m:
            method = m.group(1)
        if line.count(old):
            k = seen.get(method, 0)
            seen[method] = k + 1
            out.append((i, method, k))
    return out


def insert_helper(lines, anchor, text):
    hits = [i for i, line in enumerate(lines) if line.rstrip() == anchor]
    assert len(hits) == 1, ('anchor found %d times' % len(hits), anchor)
    at = hits[0]
    while at > 0 and lines[at - 1].lstrip().startswith('#'):
        at -= 1
    return lines[:at] + text.rstrip('\n').split('\n') + lines[at:]


def process(root, kind, write):
    path = root / FILES[kind]
    lines = path.read_text(encoding='utf-8').split('\n')
    for (k, words), n in EXPECTED_TOTAL.items():
        if k == kind:
            got = len(occurrences(lines, kind, words))
            assert got == n, ('%s: %d old calls, expected %d' % (kind, got, n), words[:40])
    # every target is found before any line changes: a replaced call is no longer an old call for the next site
    targets = []
    for s in [s for s in SITES if s[0] == kind]:
        _, method, index, recv, src, words, line232 = s
        hits = [(i, m, k) for (i, m, k) in occurrences(lines, kind, words) if m == method and k == index]
        assert len(hits) == 1, ('site %s in %s[%d] found %d times' % (line232, method, index, len(hits)),)
        targets.append((hits[0][0], s))
    done = []
    for i, s in targets:
        _, method, index, recv, src, words, line232 = s
        old = call_old(kind, words)
        lines[i] = lines[i].replace(old, call_new(kind, recv, src, words), 1)
        done.append((i + 1, method, index, line232, recv, src))
    helper = (HERE / HELPER[kind]).read_text(encoding='utf-8')
    lines = insert_helper(lines, ANCHOR[kind], helper)
    new = '\n'.join(lines)
    assert new.count('state_shape_words_to_int:') == 1, 'the helper must be defined once'
    for d in done:
        print('  %s line %d (232K %d) in %s[%d]: %s <- %s' % (kind, d[0], d[3], d[1], d[2], d[4], d[5]))
    if write:
        path.write_text(new, encoding='utf-8')
        print('  written: %s' % path)
    else:
        print('  dry run: %s, %d sites, helper before %s' % (FILES[kind], len(done), ANCHOR[kind].strip()))


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    write = '--write' in sys.argv[1:]
    if not args:
        sys.exit('usage: python3 apply_text.py <root> [--write]')
    root = pathlib.Path(args[0])
    for kind in ('walk', 'interp'):
        if not (root / FILES[kind]).exists():
            sys.exit('missing %s under %s' % (FILES[kind], root))
    for kind in ('walk', 'interp'):
        print('== %s' % FILES[kind])
        process(root, kind, write)


if __name__ == '__main__':
    main()
