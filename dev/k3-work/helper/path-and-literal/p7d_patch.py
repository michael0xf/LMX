#!/usr/bin/env python3
# p7d_patch.py SRC DST (helper, 27 December 2026; item 7 for 228, opus: `length(doc\Row)` is the length of the Structure from its header; every cell counts,
# comments and Mix marks included). The candidate adds one branch to the length of a plain path that names a Structure: after the branch of an element
# of an Array, a target whose TYPE is a Structure gives length((cast: (@KernelLmx) state\target)). It edits SRC (the interpreter with the conditional and
# the path changes) into DST and keeps each line's ending; the old block must occur exactly once.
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


OLD = """                        if: plain_path != 0 && Interpreter\\state_holder_to_int\\reached(state (cast: (@KernelLmx) by_path@)) = Interpreter\\flows\\next
                            if: state\\target != 0 && Interpreter\\state_type_to_ref_lmx\\element(state Records\\value\\type_of(state\\target)) != 0
                                counted := state\\answer
                                counted\\state := Static\\states\\known
                                counted\\negative := 0
                                counted\\floating := 0
                                counted\\exponent := 0
                                counted\\type := Interpreter\\state_word_to_ref_lmx\\typed(state Names\\arena_bytes_count\\intern(arena "size_t" 6U))
                                counted\\magnitude := (cast: (ulonglong) length((cast: (@KernelLmx) state\\target)))
                                return: Interpreter\\flows\\next
"""

NEW = """                        if: plain_path != 0 && Interpreter\\state_holder_to_int\\reached(state (cast: (@KernelLmx) by_path@)) = Interpreter\\flows\\next
                            if: state\\target != 0 && Interpreter\\state_type_to_ref_lmx\\element(state Records\\value\\type_of(state\\target)) != 0
                                counted := state\\answer
                                counted\\state := Static\\states\\known
                                counted\\negative := 0
                                counted\\floating := 0
                                counted\\exponent := 0
                                counted\\type := Interpreter\\state_word_to_ref_lmx\\typed(state Names\\arena_bytes_count\\intern(arena "size_t" 6U))
                                counted\\magnitude := (cast: (ulonglong) length((cast: (@KernelLmx) state\\target)))
                                return: Interpreter\\flows\\next
                            # a path that names a Structure: its length is the number of its cells, comments and marks included (DECISIONS: length counts every cell)
                            if: state\\target != 0 && Records\\value\\type_of(state\\target) = Types\\arena_to_ref_lmx\\structure(arena)
                                counted := state\\answer
                                counted\\state := Static\\states\\known
                                counted\\negative := 0
                                counted\\floating := 0
                                counted\\exponent := 0
                                counted\\type := Interpreter\\state_word_to_ref_lmx\\typed(state Names\\arena_bytes_count\\intern(arena "size_t" 6U))
                                counted\\magnitude := (cast: (ulonglong) length((cast: (@KernelLmx) state\\target)))
                                return: Interpreter\\flows\\next
"""

replace_block(OLD, NEW)
out = ''.join(c + e for c, e in zip(content, eol))
open(DST, 'wb').write(out.encode('utf-8'))
print('written', DST, 'lines', len(content))
