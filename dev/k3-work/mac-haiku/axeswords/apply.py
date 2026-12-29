#!/usr/bin/env python3
# mac-haiku, axeswords (mac-numbers' request for kernel 233): the refusal words of the axes' order in kernel/walk.lm2.
#
# Run from the root of the kernel-3 tree (the folder that holds kernel/ and tests/). It changes the three places where the
# translator refuses an Array with admits = 1 and the old words "takes exactly the count of its extents":
#   place 1  state_slot_indent_text_to_int_chosen  the choice of two Arrays of TYPE kind (receiver kind, source taken)
#   place 2  state_slot_indent_text_to_int         a declaration from an Array (receiver kind, source given_array)
#   place 3  state_slot_binding_text_to_int        an actual of a formal (receiver wanted_array, source had_array)
# Rule: if the products of the written axes of the receiver and of the source are equal, and neither has an open axis
# (Arrays\arena_description_product_unknown\read with @unknown = 0U on both), the refusal gives the words
# "the Array does not take that shape: its written extents and the source's differ"; otherwise the old words stay.
#
#   python3 apply.py            check only: counts the places, prints the change, writes nothing
#   python3 apply.py --write    writes kernel/walk.lm2 once every check passes; a second run finds the change and stops
#
# Every check asserts a count: the three anchors once each, the old line three times, each with its guard above it in
# the place's group, and the new variable names absent. A mismatch stops the script before any write.
import pathlib
import re
import sys

PATH = pathlib.Path('kernel/walk.lm2')
OLD_WORDS = 'an Array of a written shape takes exactly the count of its extents'
NEW_WORDS = "the Array does not take that shape: its written extents and the source's differ"
MARK = 'recv_product := 0U'
NAMES = ('recv_product', 'recv_unknown', 'src_product', 'src_unknown')
OLD_LINE = re.compile(
    r'^(?P<ind>[ ]*)return: Walk\\state_rule_to_int\\refuse\(state "' + re.escape(OLD_WORDS) + r'"\)$', re.M)
# (group anchor, guard that must be among the three lines above the old line, receiver, source)
PLACES = [
    ('        state_slot_indent_text_to_int_chosen:\n', 'if: admitted = 1', 'kind', 'taken'),
    ('        state_slot_indent_text_to_int:\n', 'if: admitted_here = 1', 'kind', 'given_array'),
    ('        state_slot_binding_text_to_int:\n', 'if: admitted_given = 1', 'wanted_array', 'had_array'),
]


def block(ind, recv, src):
    """The new check, at the indentation of the old line; the old refusal stays after it as the other case."""
    return (
        f'{ind}size_t: recv_product := 0U, recv_unknown := 1U, src_product := 0U, src_unknown := 1U\n'
        f'{ind}if: Arrays\\arena_description_product_unknown\\read(arena {recv} @recv_product @recv_unknown) = 0 && '
        f'Arrays\\arena_description_product_unknown\\read(arena {src} @src_product @src_unknown) = 0 && '
        f'recv_unknown = 0U && src_unknown = 0U && recv_product = src_product\n'
        f'{ind}    return: Walk\\state_rule_to_int\\refuse(state "{NEW_WORDS}")\n'
        f'{ind}return: Walk\\state_rule_to_int\\refuse(state "{OLD_WORDS}")'
    )


def main():
    write = '--write' in sys.argv[1:]
    if not PATH.exists():
        sys.exit('no kernel/walk.lm2 here: run this from the root of the kernel-3 tree')
    text = PATH.read_text(encoding='utf-8')
    if MARK in text:
        print('already applied: nothing to do')
        return
    for name in NAMES:
        if re.search(r'\b' + name + r'\b', text):
            sys.exit('the name %r already exists in walk.lm2: choose other names first' % name)
    anchors = []
    for anchor, _, _, _ in PLACES:
        n = text.count(anchor)
        if n != 1:
            sys.exit('anchor %r found %d times, expected once' % (anchor.strip(), n))
        anchors.append(text.index(anchor))
    matches = list(OLD_LINE.finditer(text))
    if len(matches) != 3:
        sys.exit('old words found %d times, expected 3' % len(matches))
    edits = []
    for k, m in enumerate(matches):
        # the place is the last group anchor before the old line; it must be place k
        before = [i for i, pos in enumerate(anchors) if pos < m.start()]
        if not before or before[-1] != k:
            sys.exit('old line %d lies in place %s, expected place %d' % (k, before[-1] + 1 if before else 0, k + 1))
        anchor, guard, recv, src = PLACES[k]
        above = text[:m.start()].split('\n')[-4:-1]
        if not any(guard in line for line in above):
            sys.exit('guard %r is not above the old line of place %d' % (guard, k + 1))
        edits.append((m.start(), m.end(), block(m.group('ind'), recv, src)))
        print('place %d: line %d' % (k + 1, text.count('\n', 0, m.start()) + 1))
    new = text
    for start, end, repl in reversed(edits):
        new = new[:start] + repl + new[end:]
    if not write:
        print('check passed: %d places would change; run with --write to change kernel/walk.lm2' % len(edits))
        return
    PATH.write_text(new, encoding='utf-8')
    print('written: %d places changed in %s' % (len(edits), PATH))


if __name__ == '__main__':
    main()
