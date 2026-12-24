# order 0 (i): the C of order0.lm2 as the tool writes it, and the same with `one\read` reading from its owner (one `parent` up, one cell down) instead of from the
# root (two cells down). from_owner.py IN_C OUT_C ; the box stands for the callee's Structure: only its `parent` is read
import re, sys
s = open(sys.argv[1]).read()
call = re.search(r"    total = (l_Order0_one_read_[0-9a-f]+)\(lm0_graph, total, &seen\);", s)
assert call
# the one line of the callee that reads: two calls of the same function, from the root down to 707 and then to 1
line = next(l for l in s.splitlines() if l.startswith("    return x + (*") and "(lm0_graph, 707U," in l)
read = re.search(r"(l_Records_owner_index_[a-z_]*input_to_ref__[0-9a-f]+|l_Records_owner_index_[A-Za-z_]+_[0-9a-f]+)\(", line)[1]
two = '%s(%s(lm0_graph, 707U, "", ""), 1U, "", "")' % (read, read)
assert line.count(two) == 1, line
s = s.replace(line, line.replace(two, '%s(lm0_graph->parent, 1U, "", "")' % read))
s = s.replace("    int total = 0;\n    int i = 0;\n    while (i < 100000000) {",
              '    KernelLmx box;\n    box.parent = %s(lm0_graph, 707U, "", "");\n    int total = 0;\n    int i = 0;\n    while (i < 100000000) {' % read)
s = s.replace(call[0], "    total = %s(&box, total, &seen);" % call[1])
open(sys.argv[2], "w").write(s)
