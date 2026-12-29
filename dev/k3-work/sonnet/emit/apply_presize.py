#!/usr/bin/env python3
# apply_presize.py TREE (over 233D or the builder's version): the tables of Emit's walk are made once, by the allocations the builder's arena served (a record is about
# half of them: measured 1.98 to 2.35 on the kernel's 15 Emits), so that nothing is doubled or rehashed; `widened` and `rehashed` stay for more. Memory: not above the doubling.
import pathlib
import sys

path = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/kernel/emit.lm2"
raw = path.read_bytes().decode("utf-8")
newline = "\r\n" if "\r\n" in raw else "\n"
text = raw.replace("\r\n", "\n")


def once(old, new):
    global text
    assert text.count(old) == 1, (text.count(old), old)
    text = text.replace(old, new)


once("""                if: emit\\spellings != 0
                    Emit\\emit_value_to_int\\met(emit (cast: (@byte) root))
""", """                if: emit\\spellings != 0
                    Emit\\emit_to_int\\sized(emit)
                    Emit\\emit_value_to_int\\met(emit (cast: (@byte) root))
""")
once("""            # the table of the numbers by address made twice as large, every record put again. 0, or 1 where memory is short
            rehashed:
""", """            # the tables of the walk made once for the records the builder's arena holds (about half of its allocations): no doubling and no rehash, `widened` and
            # `rehashed` stay for more. 0 always: where memory is short nothing is made here and the tables grow as before
            sized:
                most :size_t emit\\from\\allocated
                most := most / 2U + most / 16U + 64U
                room :size_t 8192U
                while: room < 2U * most
                    room := 2U * room
                met :@@ (cast: (@@) Memory\\count_size\\allocate(most sizeof(@)))
                made :@@ (cast: (@@) Memory\\count_size\\allocate(most sizeof(@)))
                names :@@ (cast: (@@) Memory\\count_size\\allocate(most sizeof(@)))
                base :@uint (cast: (@uint) Memory\\count_size\\allocate(most sizeof(uint)))
                word :@uint (cast: (@uint) Memory\\count_size\\allocate(most sizeof(uint)))
                slots :@uint (cast: (@uint) Memory\\count_size\\allocate(room sizeof(uint)))
                if: met = 0 || made = 0 || names = 0 || base = 0 || word = 0 || slots = 0
                    Memory\\address\\free(met)
                    Memory\\address\\free(made)
                    Memory\\address\\free(names)
                    Memory\\address\\free(base)
                    Memory\\address\\free(word)
                    Memory\\address\\free(slots)
                    return: 0
                emit\\met := met
                emit\\made := made
                emit\\names := names
                emit\\base := base
                emit\\word := word
                emit\\made_room := most
                emit\\slots := slots
                emit\\slots_room := room
                return: 0
            # the table of the numbers by address made twice as large, every record put again. 0, or 1 where memory is short
            rehashed:
""")
path.write_bytes(text.replace("\n", newline).encode("utf-8"))
print("applied presize: Emit's tables are made once by the builder's allocations")
