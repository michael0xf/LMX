#!/usr/bin/env python3
# told_patch.py SRC DST (helper, 27 December 2026; opus: a name's TYPE is the TYPE of its place for every caller of told; an assignment `A := B`
# takes the TYPE of A, told from its left side). Edits the interpreter's told in a copy. The source has mixed line endings (CRLF and LF), so each
# line keeps its own ending; a new line takes the ending of the first line it replaces. Each old block must occur exactly once.
import sys

SRC, DST = sys.argv[1], sys.argv[2]
raw = open(SRC, 'rb').read().decode('utf-8')
parts = raw.split('\n')
last = parts.pop()                      # text after the final newline ('' when the file ends with one)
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


OLD_ATOM = """                if: what = Printer\\field\\atom || what = Printer\\field\\literal
                    if: Interpreter\\state_slot_to_int\\computed(state slot) != Interpreter\\flows\\next
                        return: 0
                    value :@StaticValue state\\answer
"""

NEW_ATOM = """                if: what = Printer\\field\\atom || what = Printer\\field\\literal
                    if: Interpreter\\state_slot_to_int\\computed(state slot) != Interpreter\\flows\\next
                        # a name the flow did not reach (the other branch of a conditional): its TYPE is the TYPE of its place (opus, 27 December)
                        if: what != Printer\\field\\atom
                            return: 0
                        unreached_name :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                        if: unreached_name = 0
                            return: 0
                        unreached_place :@@ Interpreter\\state_name_to_ref_ref\\visible(state unreached_name)
                        if: unreached_place = 0
                            return: 0
                        return: Records\\value\\type_of((cast: (@byte) unreached_place@))
                    value :@StaticValue state\\answer
"""

OLD_FRAME = """                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                word :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) holder))
                cells :@@ (cast: (@@) holder\\storage)
                if: word = 0
                    return: 0
"""

NEW_FRAME = """                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                word :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) holder))
                cells :@@ (cast: (@@) holder\\storage)
                # `A := B`, a cell named := over the two cells of its place and its value: its TYPE is the TYPE of A, told from the left side (opus, 27 December)
                assign_name :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: assign_name != 0 && length(holder) = 2U && Printer\\arena_name_word\\equals(arena assign_name ":=") != 0
                    return: Interpreter\\state_slot_to_ref_lmx\\told(state cells)
                if: word = 0
                    return: 0
"""

replace_block(OLD_ATOM, NEW_ATOM)
replace_block(OLD_FRAME, NEW_FRAME)
out = ''.join(c + e for c, e in zip(content, eol))
open(DST, 'wb').write(out.encode('utf-8'))
print('written', DST, 'lines', len(content))
