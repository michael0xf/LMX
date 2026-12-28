#!/usr/bin/env python3
# For 230 (opus, 28 December; g1138): a frame headed by a TYPE word whose one cell is a record of that TYPE (`int: value :int 8`) is, to the writer, a typed
# assignment (Printer\arena_wrapper\assigned); that form said it holds no record, so sys.toLmx refused the whole graph (code 7, alone) and the tool walked the
# whole kernel and ended 13. The one cell of a typed assignment is its record: the form holds it. usage: python3 -I apply_writer_int.py TREE (over 229)
import sys, pathlib

p = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/kernel/writer.lm2"
b = p.read_bytes()
nl = "\r\n" if b"\r\n" in b else "\n"
s = b.decode("utf-8").replace("\r\n", "\n")
old = '''                if: role = Writer\\role\\operation || role = Writer\\role\\assigned
                    return: 0
                return: form\\written = length(form\\node)
'''
new = '''                # a typed assignment's one cell is its record, written on the line of its TYPE
                if: role = Writer\\role\\assigned
                    return: 1
                if: role = Writer\\role\\operation
                    return: 0
                return: form\\written = length(form\\node)
'''
assert s.count(old) == 1, s.count(old)
p.write_bytes(s.replace(old, new).replace("\n", nl).encode("utf-8"))
print("applied writer int")
