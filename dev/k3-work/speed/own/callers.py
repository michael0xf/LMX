# who calls a method, call site by call site, and how often. callers.py IN_C OUT_C NAME (NAME as in the C, without l_ and the hash)
import re, sys
s = open(sys.argv[1]).read()
fn = re.search(r"\bl_" + sys.argv[3] + r"_[0-9a-f]{16}\b", s)[0]
names, cur, out = [], "?", []
for line in s.split("\n"):
    head = re.match(r"^static [^;=]*?\bl_([A-Za-z0-9_]+?)_[0-9a-f]{16}\(.*\)$", line)
    if head:
        cur = head[1]
    elif fn + "(" in line and not line.startswith("static"):
        parts = line.split(fn + "(")
        line = parts[0]
        for p in parts[1:]:
            line += "(cs_on(), cs_n[%d]++, %s)(" % (len(names), fn) + p
            names.append(cur)
    out.append(line)
head = """#include <stdio.h>
#include <stdlib.h>
static unsigned long long cs_n[%d];
static const char *cs_name[] = {%s};
static void cs_say(void) { for (int i = 0; i < %d; i++) if (cs_n[i]) fprintf(stderr, "calls %%llu %%d %%s\\n", cs_n[i], i, cs_name[i]); }
static int cs_set; static void cs_on(void) { if (!cs_set) { cs_set = 1; atexit(cs_say); } }
""" % (len(names), ", ".join('"%s"' % n for n in names), len(names))
open(sys.argv[2], "w").write(head + "\n".join(out))
