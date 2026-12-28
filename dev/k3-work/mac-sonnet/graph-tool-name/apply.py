# apply.py KERNELFOLDER: the second program that tests/graph_tool.lm2 writes closes its source by the module `Document` (the name it has since the parser left the
# kernel), not by `Parser`, which no module of the kernel is
import pathlib, sys
p = pathlib.Path(sys.argv[1]) / 'tests/graph_tool.lm2'
s = p.read_bytes().decode('utf-8')
old, new = 'Parser\\\\document\\\\close', 'Document\\\\document\\\\close'
if s.count(old) != 1:
    sys.exit('graph_tool.lm2: %d places, 1 expected' % s.count(old))
p.write_bytes(s.replace(old, new).encode('utf-8'))
print('graph_tool name mended')
