# the callers of one function by place: sites.py IN_C OUT_C name-part ; the product prints «from <calls> <function>:<place>»
import re, sys
s = open(sys.argv[1]).read()
fn = re.search(r"\bl_" + sys.argv[3] + r"_[0-9a-f]{16}\b", s)[0]
names, current, place, out = [], "?", 0, []
for line in s.split("\n"):
    head = re.match(r"^static [^;=]*?\b(l_[A-Za-z0-9_]+?)_[0-9a-f]{16}\(.*\)$", line)
    if head:
        current, place = head[1][2:], 0
    elif fn + "(" in line and line.startswith("    "):
        def put(m):
            global place
            names.append("%s:%d" % (current, place))
            place += 1
            return "(sc[%d]++, %s)(" % (len(names) - 1, fn)
        line = re.sub(re.escape(fn) + r"\(", put, line)
    out.append(line)
head = """#include <stdio.h>
#include <stdlib.h>
static unsigned long sc[%d]; static const char *sc_name[] = {%s};
static void sc_say(void) { for (int i = 0; i < %d; i++) if (sc[i]) fprintf(stderr, "from %%lu %%s\\n", sc[i], sc_name[i]); }
""" % (len(names), ", ".join('"%s"' % n for n in names), len(names))
s = "\n".join(out)
s = re.sub(r"^(int main\([^\n]*\)\n\{\n)", lambda m: m[1] + "    atexit(sc_say);\n", s, count=1, flags=re.M)
open(sys.argv[2], "w").write(head + s)
