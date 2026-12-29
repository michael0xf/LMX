#!/usr/bin/env python3
# p7e_patch.py SRC DST (helper, 27 December 2026; item 7 for 228, opus: `length(doc\Row)` is the length of the Structure, every cell counted, comments and
# Mix marks included). On the interpreter the length of a plain path (its steps are atoms) was computed first, and `computed` refuses a path that names a
# block of declarations (a block that has no value: "a named block that has no value stands where a value is due"), so the branch that measures a path to
# a Structure (p7d) was never reached. The candidate measures that path before `computed`: when the path is plain, is reached, and its target is a
# Structure, the length is the number of its cells (length of the record, every cell counted). Every other path keeps its road. It edits SRC (the 228 interpreter,
# interp-p1d) into DST and keeps each line's ending; the old block must occur exactly once.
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


OLD = r"""                    asked :int Interpreter\state_slot_to_int\computed(state measured_cell)
"""

NEW = r"""                    # a plain path that names a Structure (a block of declarations has no value, and `computed` refuses it) has the length of that Structure, every cell
                    # counted, comments and marks included (DECISIONS: length counts every cell; helper, 27 December)
                    if: Printer\arena_place\field(arena measured_cell) = Printer\field\frame && Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena measured_cell) "\\") != 0
                        named_plain :int 1
                        named_at :size_t 0U
                        named_steps :@@ (cast: (@@) (cast: (@KernelLmx) measured_cell@)\storage)
                        while: named_plain != 0 && named_at < length((cast: (@KernelLmx) measured_cell@))
                            if: Printer\arena_place\field(arena named_steps + named_at) != Printer\field\atom
                                named_plain := 0
                            named_at := named_at + 1U
                        if: named_plain != 0 && Interpreter\state_holder_to_int\reached(state (cast: (@KernelLmx) measured_cell@)) = Interpreter\flows\next && state\target != 0 && Records\value\type_of(state\target) = Types\arena_to_ref_lmx\structure(arena)
                            named_counted :@StaticValue state\answer
                            named_counted\state := Static\states\known
                            named_counted\negative := 0
                            named_counted\floating := 0
                            named_counted\exponent := 0
                            named_counted\type := Interpreter\state_word_to_ref_lmx\typed(state Names\arena_bytes_count\intern(arena "size_t" 6U))
                            named_counted\magnitude := (cast: (ulonglong) length((cast: (@KernelLmx) state\target)))
                            return: Interpreter\flows\next
                    asked :int Interpreter\state_slot_to_int\computed(state measured_cell)
"""

replace_block(OLD, NEW)
out = ''.join(c + e for c, e in zip(content, eol))
open(DST, 'wb').write(out.encode('utf-8'))
print('written', DST, 'lines', len(content))
