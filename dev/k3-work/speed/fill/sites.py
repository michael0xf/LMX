# calls of `Graph cell_asked fill` by the place that calls it, over one run: sites.py IN_C OUT_C ; prints «fill <calls> <function>:<nth call in it>»
import re, sys
s = open(sys.argv[1]).read()
names, out, at, current, nth = [], [], 0, "?", 0
for line in s.split("\n"):
    head = re.match(r"^(?:static )?[A-Za-z_][^(;=]*\b(l_[A-Za-z0-9_]+?)_[0-9a-f]{16}\(.*\)$", line)
    if head:
        current, nth = head[1], 0
    elif line.startswith("    ") and re.search(r"\bl_Graph_cell_asked_fill_[0-9a-f]+\(", line):
        nth += 1
        names.append("%s:%d" % (current[2:], nth))
        line = re.sub(r"\b(l_Graph_cell_asked_fill_[0-9a-f]+)\(", lambda m: "(fc_hit(%d), %s)(" % (len(names) - 1, m[1]), line, count=1)
        # the function pointer form of the comma expression needs the function's name alone, which C allows
    out.append(line)
table = ", ".join('"%s"' % n for n in names)
head = """#include <stdio.h>
#include <stdlib.h>
static long fc_calls[%d];
static const char *fc_names[%d] = {%s};
static void fc_report(void) { for (int i = 0; i < %d; i++) if (fc_calls[i]) fprintf(stderr, "fill %%ld %%s\\n", fc_calls[i], fc_names[i]); }
static void fc_hit(int i) { static int set; if (!set) { set = 1; atexit(fc_report); } fc_calls[i]++; }
""" % (len(names), len(names), table, len(names))
open(sys.argv[2], "w").write(head + "\n".join(out))
