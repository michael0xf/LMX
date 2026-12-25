# every method entry of a product counted. calls.py IN_C OUT_C; the product writes "calls N name" lines to the file of CALLS_OUT
import re, sys
s = open(sys.argv[1]).read()
names = []
def note(m):
    names.append(re.sub(r"_[0-9a-f]{16}$", "", m[1])[2:])
    return m[0] + "    cc_n[%d]++;\n" % (len(names) - 1)
s = re.sub(r"^static [^\n;=]*?\b(l_[A-Za-z0-9_]+_[0-9a-f]{16})\([^\n]*\)\n\{\n", note, s, flags=re.M)
head = """#include <stdio.h>
#include <stdlib.h>
static unsigned long long cc_n[%d]; static const char *cc_name[] = {%s};
static void cc_say(void) { const char *to = getenv("CALLS_OUT"); FILE *f = to ? fopen(to, "w") : 0; if (!f) return; for (int i = 0; i < %d; i++) if (cc_n[i]) fprintf(f, "%%llu %%s\\n", cc_n[i], cc_name[i]); fclose(f); }
""" % (len(names), ", ".join('"%s"' % n for n in names), len(names))
m = re.search(r"^int main\([^\n]*\)\n\{\n", s, re.M)
s = s[:m.end()] + "    atexit(cc_say);\n" + s[m.end():]
open(sys.argv[2], "w").write(head + s)
