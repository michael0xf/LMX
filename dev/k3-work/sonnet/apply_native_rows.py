#!/usr/bin/env python3
# The bind of the native rows at a start (kernel/native_rows.lm2, mac-sonnet): `reached` asked the slot of each cell for its name up to five times a turn of its loop,
# 6.19 million lookups at the tool's start (about 0.6 G instructions of 14). The name is looked up once a cell. usage: python3 -I apply_native_rows.py TREE
import pathlib
import sys

path = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/kernel/native_rows.lm2"
data = path.read_bytes()
nl = "\r\n" if b"\r\n" in data else "\n"
text = data.decode("utf-8").replace("\r\n", "\n")


def once(old, new):
    global text
    assert text.count(old) == 1, (text.count(old), old)
    text = text.replace(old, new)


once("""                    if: Names\\arena_slot\\lookup(arena cells + each) = word && cells[each] != 0 && Records\\value\\type_of((cast: (@byte) cells[each])) = Types\\arena_to_ref_lmx\\structure(arena)
""", """                    said :@KernelLmx Names\\arena_slot\\lookup(arena cells + each)
                    if: said = word && cells[each] != 0 && Records\\value\\type_of((cast: (@byte) cells[each])) = Types\\arena_to_ref_lmx\\structure(arena)
""")
once("""                    if: cells[each] != 0 && Names\\arena_slot\\lookup(arena cells + each) != 0 && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena cells + each) "immutable") != 0""",
     """                    if: cells[each] != 0 && said != 0 && Printer\\arena_name_word\\equals(arena said "immutable") != 0""")
once("""                    if: cells[each] != 0 && Names\\arena_slot\\lookup(arena cells + each) != 0 && Printer\\arena_name_word\\equals(arena Names\\arena_slot\\lookup(arena cells + each) "os") != 0""",
     """                    if: cells[each] != 0 && said != 0 && Printer\\arena_name_word\\equals(arena said "os") != 0""")
path.write_bytes(text.replace("\n", nl).encode("utf-8"))
print("applied native rows")
