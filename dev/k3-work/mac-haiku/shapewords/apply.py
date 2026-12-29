#!/usr/bin/env python3
# mac-haiku, shapewords (mac-numbers' request, 29 December 2026): the same-count words on both roads.
#
# An Array given to a place of another shape: where the two TYPEs have equal element counts, the refusal names both TYPEs
# ("a [3][2]int Array is given to [1][3][2]int"); where the counts differ or are unknown, the words given stand as before.
# One helper per road (helper_walk.txt for walk.lm2, helper_interp.txt for interpreter.lm2) is inserted, and the sites with a
# receiver and a source TYPE in scope call it. The other sites are held (see HELD below): their source is not a TYPE here.
#
#   python3 apply.py <root>            dry run: checks every anchor and site, prints the plan, writes nothing
#   python3 apply.py <root> --write    writes kernel/walk.lm2 and kernel/interpreter.lm2 under <root>
#
# <root> is the root of the kernel-3 tree (the folder with kernel/). Every check asserts a count; a mismatch stops before any write.
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
OLD_SHAPE = "the Array does not take that shape: its written extents and the source's differ"
OLD_COUNT = 'an Array of a written shape takes exactly the count of its extents'

# (file, line in the 232K copy, receiver, source, the old words)
SITES = [
    ('walk', 4240, 'into', 'from', OLD_SHAPE),
    ('walk', 7367, 'kind', 'taken', OLD_COUNT),
    ('walk', 12936, 'kind', 'given_array', OLD_COUNT),
    ('walk', 17956, 'into', 'from', OLD_SHAPE),
    ('walk', 39180, 'wanted_array', 'had_array', OLD_COUNT),
    ('interp', 3878, 'type', 'Records\\value\\type_of(source)', OLD_SHAPE),
    ('interp', 8197, 'type', 'Records\\value\\type_of((cast: (@byte) written_array))', OLD_SHAPE),
    ('interp', 11255, 'kind', 'answer\\type', OLD_SHAPE),
    ('interp', 11324, 'type', 'answer\\type', OLD_SHAPE),
    ('interp', 11412, 'kind', 'given\\type', OLD_SHAPE),
]

# held, not changed: walk 3946 (a written list has no source TYPE), 4247 (another reason), 5117 and 5126 (not decided),
# 8088 (another statement is needed), 13045 (no source TYPE), 14145 (the source is a call, not decided), 18070 (kept as it is);
# interp 4178 (no source TYPE), 4216 (a holder, a list), 4882 (no declared source TYPE), 4937 (not decided).

FILES = {'walk': 'kernel/walk.lm2', 'interp': 'kernel/interpreter.lm2'}
HELPER = {'walk': 'helper_walk.txt', 'interp': 'helper_interp.txt'}
ANCHOR = {'walk': '        state_type_value_name_to_int_elements:', 'interp': '        state_type_shape_to_int:'}
NAME = {'walk': 'Walk', 'interp': 'Interpreter'}


def call_old(kind, words):
    return NAME[kind] + '\\state_rule_to_int\\refuse(state "' + words + '")'


def call_new(kind, recv, src, words):
    return NAME[kind] + '\\state_shape_words_to_int\\refuse(state ' + recv + ' ' + src + ' "' + words + '")'


def insert_helper(lines, anchor, text):
    hits = [i for i, line in enumerate(lines) if line.rstrip() == anchor]
    assert len(hits) == 1, ('anchor found %d times' % len(hits), anchor)
    at = hits[0]
    while at > 0 and lines[at - 1].lstrip().startswith('#'):
        at -= 1
    return lines[:at] + text.rstrip('\n').split('\n') + lines[at:]


def process(root, kind, write):
    path = root / FILES[kind]
    text = path.read_text(encoding='utf-8')
    lines = text.split('\n')
    sites = sorted([s for s in SITES if s[0] == kind], key=lambda s: -s[1])
    for _, line_no, recv, src, words in sites:
        i = line_no - 1
        old = call_old(kind, words)
        assert lines[i].count(old) == 1, ('site %s line %d does not carry the old call' % (kind, line_no), lines[i][:120])
        lines[i] = lines[i].replace(old, call_new(kind, recv, src, words), 1)
        print('  %s line %d: %s <- %s' % (kind, line_no, recv, src))
    helper = (HERE / HELPER[kind]).read_text(encoding='utf-8')
    lines = insert_helper(lines, ANCHOR[kind], helper)
    new = '\n'.join(lines)
    assert new.count('state_shape_words_to_int:') == 1, 'the helper must be defined once'
    if write:
        path.write_text(new, encoding='utf-8')
        print('  written: %s' % path)
    else:
        print('  dry run: %s would change (%d sites, helper inserted before %s)' % (path, len(sites), ANCHOR[kind].strip()))


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    write = '--write' in sys.argv[1:]
    if not args:
        sys.exit('usage: python3 apply.py <root> [--write]')
    root = pathlib.Path(args[0])
    for kind in ('walk', 'interp'):
        if not (root / FILES[kind]).exists():
            sys.exit('missing %s under %s' % (FILES[kind], root))
    for kind in ('walk', 'interp'):
        print('== %s' % FILES[kind])
        process(root, kind, write)


if __name__ == '__main__':
    main()
