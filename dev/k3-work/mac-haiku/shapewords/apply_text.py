#!/usr/bin/env python3
# shapewords, text anchors (mac-haiku, 29 December 2026; mac-numbers' request), re-anchored on 233D (30 December 2026).
# The base is 7a222fa51 with opus's patch dev/k3-work/opus/base233/233D-over-7a222fa51.patch applied (233D).
# Each site is taken by its text: the old call, the method that holds it, and the index of the occurrence inside that method.
# Every old call of the two files must be listed once: as a site (applied here), as held (not decided here), or as new in 233D
# (not applied: its owner decides). The count of all old calls in each file is asserted.
#
#   python3 apply_text.py <root>            dry run: checks every anchor, prints the plan, writes nothing
#   python3 apply_text.py <root> --write    writes kernel/walk.lm2 and kernel/interpreter.lm2 under <root>
#
# <root> is the folder with kernel/ (lmx-dev/kernel-3 of the tree).
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
OLD_SHAPE = "the Array does not take that shape: its written extents and the source's differ"
OLD_COUNT = 'an Array of a written shape takes exactly the count of its extents'
HEADER = re.compile(r'^        ([A-Za-z_][A-Za-z0-9_]*):\s*$')

# (file, method, index of the occurrence of this old call inside the method, receiver, source, old words, line in the 233D base)
SITES = [
    ('walk', 'state_array_text_to_int', 0, 'into', 'from', OLD_SHAPE, 4414),
    ('walk', 'state_slot_indent_text_to_int_chosen', 0, 'kind', 'taken', OLD_COUNT, 7762),
    ('walk', 'state_slot_indent_text_to_int', 0, 'kind', 'given_array', OLD_COUNT, 13360),
    ('walk', 'state_type_value_name_to_int_elements', 0, 'into', 'from', OLD_SHAPE, 18380),
    ('walk', 'state_slot_binding_text_to_int', 0, 'wanted_array', 'had_array', OLD_COUNT, 39630),
    ('interp', 'state_type_slot_object_to_int', 0, 'type', 'Records\\value\\type_of(source)', OLD_SHAPE, 3898),
    ('interp', 'state_slot_to_int', 0, 'type', 'Records\\value\\type_of((cast: (@byte) written_array))', OLD_SHAPE, 8275),
    ('interp', 'state_slot_kind_same_position_from_count_to_int', 0, 'kind', 'answer\\type', OLD_SHAPE, 11332),
    ('interp', 'state_slot_same_position_from_count_to_int', 0, 'type', 'answer\\type', OLD_SHAPE, 11401),
    ('interp', 'state_slot_same_position_from_count_to_int', 1, 'kind', 'given\\type', OLD_SHAPE, 11489),
]
# old calls kept as they are (a TYPE here, or not decided): (file, method, index, old words, note)
HELD_NOTE = 'held: not a TYPE here or not decided'
HELD = [
    ('walk', 'state_array_list_to_int', 0, OLD_SHAPE, HELD_NOTE),
    ('walk', 'state_array_text_to_int', 1, OLD_SHAPE, HELD_NOTE),
    ('walk', 'state_many_size_text_to_int', 0, OLD_SHAPE, HELD_NOTE),
    ('walk', 'state_many_size_text_to_int', 1, OLD_SHAPE, HELD_NOTE),
    ('walk', 'state_mapped_product_text_to_int', 0, OLD_SHAPE, HELD_NOTE),
    ('walk', 'state_slot_indent_text_to_int', 0, OLD_SHAPE, HELD_NOTE),
    ('walk', 'state_slot_indent_text_to_int', 1, OLD_SHAPE, HELD_NOTE),
    ('walk', 'state_field_array_to_int', 0, OLD_SHAPE, HELD_NOTE),
    ('interp', 'state_type_slot_to_int', 1, OLD_SHAPE, HELD_NOTE),
    ('interp', 'state_type_model_slot_to_int', 0, OLD_SHAPE, HELD_NOTE),
    ('interp', 'state_target_value_broadcast_to_int_slice', 0, OLD_SHAPE, HELD_NOTE),
    ('interp', 'state_value_record_element_from_count_step_to_int_listed', 0, OLD_SHAPE, HELD_NOTE),
]
# old calls that are new in 233D (opus's patch): not applied; the owner decides. Five in walk and the interpreter call at 4202 come from
# examples' group-expand work (plan 65, apply_cells.py: lines 383, 433, 438, 443, 492 and 810). The interpreter call at 4207 is an old
# call of the 232N base (held), not theirs.
NEW_NOTE = 'new in 233D, not applied: examples, group-expand (plan 65), apply_cells.py'
NEW_233D = [
    ('walk', 'state_list_row_to_int', 0, OLD_SHAPE, NEW_NOTE + ', line 3941'),
    ('walk', 'state_list_row_to_int', 1, OLD_SHAPE, NEW_NOTE + ', line 3991'),
    ('walk', 'state_list_row_to_int', 2, OLD_SHAPE, NEW_NOTE + ', line 3996'),
    ('walk', 'state_list_row_to_int', 3, OLD_SHAPE, NEW_NOTE + ', line 4001'),
    ('walk', 'state_list_slot_to_ref_ref', 0, OLD_SHAPE, NEW_NOTE + ', line 4050'),
    ('interp', 'state_type_slot_to_int', 0, OLD_SHAPE, NEW_NOTE + ', line 4202 (after if: laid = 0)'),
]
# the count of every old call in the file, listed ones included: a different count means the tree is not the base
EXPECTED_TOTAL = {('walk', OLD_SHAPE): 15, ('walk', OLD_COUNT): 3, ('interp', OLD_SHAPE): 10}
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
    # every old call of the file is listed exactly once: as a site, as held, or as new
    found = sorted((kind, m, k, words) for words in (OLD_SHAPE, OLD_COUNT) for (i, m, k) in occurrences(lines, kind, words))
    listed = [(s[0], s[1], s[2], s[5]) for s in SITES] + [(h[0], h[1], h[2], h[3]) for h in HELD] + [(x[0], x[1], x[2], x[3]) for x in NEW_233D]
    listed = sorted(key for key in listed if key[0] == kind)
    assert found == listed, ('%s: listed calls differ from the calls in the file' % kind,
                             [f for f in found if f not in listed][:3], [x for x in listed if x not in found][:3])
    # every target is found before any line changes: a replaced call is no longer an old call for the next site
    targets = []
    for s in [s for s in SITES if s[0] == kind]:
        _, method, index, recv, src, words, line233 = s
        hits = [(i, m, k) for (i, m, k) in occurrences(lines, kind, words) if m == method and k == index]
        assert len(hits) == 1, ('site %s in %s[%d] found %d times' % (line233, method, index, len(hits)),)
        targets.append((hits[0][0], s))
    done = []
    for i, s in targets:
        _, method, index, recv, src, words, line233 = s
        old = call_old(kind, words)
        lines[i] = lines[i].replace(old, call_new(kind, recv, src, words), 1)
        done.append((i + 1, method, index, line233, recv, src))
    helper = (HERE / HELPER[kind]).read_text(encoding='utf-8')
    lines = insert_helper(lines, ANCHOR[kind], helper)
    new = '\n'.join(lines)
    assert new.count('state_shape_words_to_int:') == 1, 'the helper must be defined once'
    for d in done:
        print('  %s line %d (233D %d) in %s[%d]: %s <- %s' % (kind, d[0], d[3], d[1], d[2], d[4], d[5]))
    for h in HELD:
        if h[0] == kind:
            print('  held: %s in %s[%d]' % (kind, h[1], h[2]))
    for x in NEW_233D:
        if x[0] == kind:
            print('  %s in %s[%d]: %s' % (kind, x[1], x[2], x[4]))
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
