"""The copy of a Structure for a made Thread carries the Structures of its ancestors that its code names, not only their fields:
`free_carry` (graph_transfer.lm2) took a cell of an ancestor only where it is a record or a declaration, so a path `Shared\\k` found no
`Shared` in the made Thread (copied-rows/copied_reads).

Usage: python3 -I apply.py KERNELFOLDER
"""
import pathlib
import sys

p = pathlib.Path(sys.argv[1]) / 'graph_transfer.lm2'
b = p.read_bytes()
s = b.decode('utf-8').replace('\r\n', '\n')
old = 'if: form = Printer\\field\\record || form = Printer\\field\\declaration\n                                its :@KernelLmx'
assert s.count(old) == 1, s.count(old)
s = s.replace(old, 'if: form = Printer\\field\\record || form = Printer\\field\\declaration || form = Printer\\field\\frame\n                                its :@KernelLmx')
# what is carried is scanned in its turn for the names it reads and does not declare (fable_pc: 14.3.3, the complete used graph)
old2 = """                                    if: fields[cell] != 0 && GraphTransfer\\context_value\\copy(context (cast: (@byte) fields[cell]) 0) = 0
                                        failed := 1
"""
assert s.count(old2) == 1, s.count(old2)
s = s.replace(old2, old2 + """                                    if: failed = 0 && form = Printer\\field\\frame && fields[cell] != 0 && GraphTransfer\\free_scan\\names(arena (cast: (@KernelLmx) fields[cell]) stack @stacked free @found 0U) != 0
                                        failed := 1
""")
p.write_bytes(s.replace('\n', '\r\n' if b'\r\n' in b else '\n').encode('utf-8'))
