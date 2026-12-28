#!/usr/bin/env python3
# For 230 (opus, 28 December; g1138): a frame headed by a TYPE word whose one cell is a declaration or a record (`int: value :int 8`) was taken by the writer for the
# prefix operation of that word (a conversion), whose operand a declaration cannot be: sys.toLmx refused the graph, and the tool walked the whole kernel and ended 13.
# Such a frame is no operation: it is written as a block headed by the word. usage: python3 -I apply_writer_int.py TREE (over join229)
import sys, pathlib

p = pathlib.Path(sys.argv[1]) / "lmx-dev/kernel-3/kernel/writer.lm2"
b = p.read_bytes()
nl = "\r\n" if b"\r\n" in b else "\n"
s = b.decode("utf-8").replace("\r\n", "\n")
old = '''                if: shape = 2 && (row\\uses & Operand\\uses\\prefix) = 0
                    return: 0
                return: shape
'''
new = '''                if: shape = 2 && (row\\uses & Operand\\uses\\prefix) = 0
                    return: 0
                # a TYPE word heads a conversion of one operand, and a declaration or a record is no operand: the frame is a block headed by the word
                if: shape = 2 && length(node) = 1U && Types\\arena_bytes_description\\get(arena (cast: (@char) name\\storage) length(name)) != 0
                    only :int Printer\\arena_place\\field(arena (cast: (@@) node\\storage))
                    if: only = Printer\\field\\declaration || only = Printer\\field\\record
                        return: 0
                return: shape
'''
assert s.count(old) == 1, s.count(old)
p.write_bytes(s.replace(old, new).replace("\n", nl).encode("utf-8"))
print("applied writer int")
