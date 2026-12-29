#!/usr/bin/env python3
"""Exact-line edits of graph_transfer.lm2: a refused graph copy says why it refuses.

Usage: python3 apply.py KERNELFOLDER

KERNELFOLDER is the folder that holds graph_transfer.lm2, for example
.../lmx-dev/kernel-3/kernel. Each edit names a 1-based line number and the exact
text of that line. If the line is not that text, nothing is written and the script
exits 2 with a message. If an edit's new lines are already in the file, that edit
is skipped, so a second run changes nothing and exits 0. A file with some edits in
and some not exits 3 and is not written. Only prints are added; the one change of a
value is that repair records code 4 in the error field before its return 1.
"""
import os
import sys

FILE = 'graph_transfer.lm2'
IND = ' ' * 20           # the indentation of a block directly inside a public entry's `if:`
DASH = IND + '---'       # the fence that closes that block
CODE4_LINE = r'(fields\error)@ := 4'

# the five words, by the code the error field holds (the owner's texts, unchanged)
CODE_TEXTS = [
    (1, 'the graph copy is refused: no memory or a record could not be taken'),
    (2, 'the graph copy is refused: an Array of Structures, strings or TYPEs cannot be copied'),
    (3, 'the graph copy is refused: a body of a method or its native row cannot be carried'),
    (4, 'the graph copy is refused: a pointer of the copied graph leads into the source arena to nothing the copy holds'),
    (5, 'the graph copy is refused: a shared branch under `independent` and `immutable` is not sound'),
]


def warn_block(var):
    """One `if:` block per code, each with one Platform\\text\\warn line; var names the TransferFields."""
    lines = []
    for code, text in CODE_TEXTS:
        lines.append(IND + 'if: result = 0 && (' + var + r'\error)@ = ' + str(code))
        lines.append(IND + '    Platform\\text\\warn("' + text + '")')
        lines.append(DASH)
    return lines


# (line number, exact old line, new lines that replace it; the old line is kept among them)
EDITS = [
    # 1. env\context_source_destination\repair: its only `return: 1` records code 4 first
    (661, r'                            return: 1',
     [r'                            ' + CODE4_LINE, r'                            return: 1']),
    # 2. source_destination_graph_eternal_roots\copy: the TransferFields of the context, read after the failed call
    (1289, r'                    result := (cast: (@KernelLmx) context_value\copy(context, (cast: (@byte) graph) 0))',
     [r'                    copy_fields :@TransferFields (cast: (@TransferFields) context\storage)',
      r'                    result := (cast: (@KernelLmx) context_value\copy(context, (cast: (@byte) graph) 0))']),
    # 3. copy: one line per code after the env\pointers check (the field is copy_fields, line 1289)
    (1292, DASH, [DASH] + warn_block('copy_fields')),
    # 4. source_destination_graph_list\merged: one line per code (held_fields is declared at 1250)
    (1259, DASH, [DASH] + warn_block('held_fields')),
    # 5. source_destination_graph_eternal_roots\copy_free: one line per code (of_thread is declared at 1318)
    (1332, DASH, [DASH] + warn_block('of_thread')),
]


def find_block(lines, block):
    """Index where the block of lines stands whole, or -1."""
    size = len(block)
    for start in range(len(lines) - size + 1):
        if lines[start:start + size] == block:
            return start
    return -1


def main(argv):
    if len(argv) != 2:
        sys.stderr.write('usage: python3 apply.py KERNELFOLDER\n')
        return 2
    path = os.path.join(os.path.abspath(argv[1]), FILE)
    if not os.path.isfile(path):
        sys.stderr.write('refused: no file ' + path + '\n')
        return 2
    with open(path, 'rb') as handle:
        text = handle.read().decode('utf-8')
    if '\r' in text:
        sys.stderr.write('refused: ' + path + ' has CR line ends; the anchors are LF lines\n')
        return 2
    lines = text.split('\n')

    states = {}
    problems = []
    for number, old, new in EDITS:
        if find_block(lines, new) >= 0:
            states[number] = 'in'
        elif number - 1 < len(lines) and lines[number - 1] == old:
            states[number] = 'out'
        else:
            found = lines[number - 1] if number - 1 < len(lines) else '(no such line)'
            problems.append('line %d: expected %r, found %r' % (number, old, found))
    if problems:
        for problem in problems:
            sys.stderr.write('refused: ' + problem + '\n')
        return 2

    code4_count = sum(1 for line in lines if line.strip() == CODE4_LINE)
    kinds = set(states.values())
    if kinds == {'in'}:
        if code4_count != 1:
            sys.stderr.write('refused: %d lines hold %s; expected 1\n' % (code4_count, CODE4_LINE))
            return 2
        print('already applied: %s unchanged' % path)
        return 0
    if kinds != {'out'}:
        sys.stderr.write('refused: some of the edits are in the file and some are not; nothing written\n')
        return 3
    if code4_count != 0:
        sys.stderr.write('refused: %s already exists in the file\n' % CODE4_LINE)
        return 2

    # bottom-up, so the line numbers of the edits above stay valid
    for number, old, new in sorted(EDITS, key=lambda edit: edit[0], reverse=True):
        lines[number - 1:number] = new
    with open(path, 'wb') as handle:
        handle.write('\n'.join(lines).encode('utf-8'))
    print('applied %d edits to %s (now %d lines)' % (len(EDITS), path, len(lines) - 1))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
