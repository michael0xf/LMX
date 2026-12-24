# calls of the character readers in the product's start: every function named Text_, Scan_ or Reader_ counts its entries. count.py IN_C OUT_C
import re, sys
s = open(sys.argv[1]).read()
names = []
def put(m):
    names.append(m[2])
    return m[0] + "    cn_hit(%d);\n" % (len(names) - 1)
s = re.sub(r"^static [^\n;=]*?\b(l_(Text|Scan|Reader)_[A-Za-z0-9_]+)\([^\n]*\)\n\{\n", lambda m: (names.append(m[1]), m[0] + "    cn_hit(%d);\n" % (len(names) - 1))[1], s, flags=re.M)
head = """#include <stdio.h>
#include <stdlib.h>
static unsigned long cn[%d]; static const char *cn_name[] = {%s};
static void cn_say(void) { for (int i = 0; i < %d; i++) if (cn[i]) fprintf(stderr, "calls %%lu %%s\\n", cn[i], cn_name[i]); }
static void cn_hit(int i) { static int set; if (!set) { set = 1; atexit(cn_say); } cn[i]++; }
""" % (len(names), ", ".join('"%s"' % n[2:] for n in names), len(names))
open(sys.argv[2], "w").write(head + s)
