"""The copy for `sys.thread` reads of a declaration only its value (the rest of 9a5ee6e52, over kernel 226).

Its head is a TYPE and its name is its own: scanning them made every declaring body ask the whole root for a name it
never reads. 226 holds `apply_threadfree.py` as of fc2291e67, which scans heads only where they read.

Usage: python3 -I apply_threadvalue.py TREE
"""
import pathlib
import sys

tree = pathlib.Path(sys.argv[1])
p = tree / 'lmx-dev/kernel-3/kernel/graph_transfer.lm2'
b = p.read_bytes()
s = b.decode('utf-8').replace('\r\n', '\n')
old = '''                    if: label != 0 && (kind = Printer\\field\\atom || GraphTransfer\\free_name\\reading(arena label) != 0) && GraphTransfer\\free_name\\noted(arena label stack stacked free found) != 0
'''
assert s.count(old) == 1, s.count(old)
new = '''                    # of a declaration only the value reads: its head is a TYPE and its name is its own
                    if: kind = Printer\\field\\declaration
                        parts :@KernelLmx (cast: (@KernelLmx) (cells + at)@)
                        if: parts != 0 && Records\\value\\type_of((cast: (@byte) parts)) = Types\\arena_to_ref_lmx\\structure(arena) && length(parts) >= 3U
                            valued :@@ (cast: (@@) parts\\storage) + (length(parts) - 1U)
                            if: Printer\\arena_place\\field(arena valued) = Printer\\field\\atom
                                if: Names\\arena_slot\\lookup(arena valued) != 0 && GraphTransfer\\free_name\\noted(arena Names\\arena_slot\\lookup(arena valued) stack stacked free found) != 0
                                    return: 1
                            else:
                                if: GraphTransfer\\free_scan\\names(arena (cast: (@KernelLmx) valued@) stack stacked free found depth + 1U) != 0
                                    return: 1
                        at := at + 1U
                        continue
''' + old
s = s.replace(old, new)
p.write_bytes(s.replace('\n', '\r\n' if b'\r\n' in b else '\n').encode('utf-8'))
print('applied threadvalue')
