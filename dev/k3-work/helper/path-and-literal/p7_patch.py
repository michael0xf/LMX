#!/usr/bin/env python3
# p7_patch.py SRC DST (helper, 27 December 2026; opus, item 7 of finder's sheets: a path that names no one value through a pointer). The candidate:
# the step that is the last name of a path matches a field of the base that is a group (a Structure written by its header, `Row:`) as well as a record.
# It edits SRC (the interpreter with the conditional patch) into DST and keeps each line's ending; the old block must occur exactly once.
import sys

SRC, DST = sys.argv[1], sys.argv[2]
raw = open(SRC, 'rb').read().decode('utf-8')
parts = raw.split('\n')
last = parts.pop()
content, eol = [], []
for p in parts:
    if p.endswith('\r'):
        content.append(p[:-1])
        eol.append('\r\n')
    else:
        content.append(p)
        eol.append('\n')
if last != '':
    content.append(last)
    eol.append('')


def replace_block(old_text, new_text):
    old = old_text.rstrip('\n').split('\n')
    new = new_text.rstrip('\n').split('\n')
    n = len(old)
    hits = [i for i in range(len(content) - n + 1) if content[i:i + n] == old]
    assert len(hits) == 1, (len(hits), old[0][:90])
    i = hits[0]
    ending = eol[i] or '\n'
    content[i:i + n] = new
    eol[i:i + n] = [ending] * len(new)


OLD = """                    while: at < length(base)
                        if: group_head = 0
                            if: Printer\\arena_place\\field(arena cells + at) = Printer\\field\\record && Names\\arena_slot\\lookup(arena cells + at) = last
                                found := cells + at
                                count := count + 1U
"""

NEW = """                    while: at < length(base)
                        if: group_head = 0
                            # a Structure written by its header (`Row:`) is a group as well as a record: the last name of a path finds either (helper, 27 December)
                            if: (Printer\\arena_place\\field(arena cells + at) = Printer\\field\\record || Printer\\arena_place\\field(arena cells + at) = Printer\\field\\group) && Names\\arena_slot\\lookup(arena cells + at) = last
                                found := cells + at
                                count := count + 1U
"""

replace_block(OLD, NEW)
out = ''.join(c + e for c, e in zip(content, eol))
open(DST, 'wb').write(out.encode('utf-8'))
print('written', DST, 'lines', len(content))
