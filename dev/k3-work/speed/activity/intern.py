# who asks Names intern, how often, and for how many different texts. intern.py IN_C OUT_C
import re, sys
s = open(sys.argv[1]).read()
fn = re.search(r"\bl_%s[a-z_]*?_[0-9a-f]{16}\b" % (sys.argv[3] if len(sys.argv) > 3 else "Names_arena_bytes_count_intern"), s)[0]
names = []; parts = re.split(r"(?m)^(?=static [^\n;=]*\([^\n]*\)\n\{\n)", s)
for k, p in enumerate(parts):
    head = re.match(r"static [^\n(]*?\b(l_[A-Za-z0-9_]+)\(", p)
    if not head or head[1] == fn:
        continue
    body_at = p.index("{\n")
    if fn + "(" not in p[body_at:]:
        continue
    i = len(names); names.append(re.sub(r"_[0-9a-f]{16}$", "", head[1])[2:])
    parts[k] = p[:body_at] + p[body_at:].replace(fn + "(", "(in_n[%d]++, %s)(" % (i, fn))
s = "".join(parts)
top = """#include <stdio.h>
#include <stdlib.h>
static unsigned long long in_n[%d]; static const char *in_name[] = {%s}; static int in_set;
static void in_say(void) { unsigned long long all = 0; for (int i = 0; i < %d; i++) { all += in_n[i]; if (in_n[i] > 20000) fprintf(stderr, "intern %%llu %%s\\n", in_n[i], in_name[i]); } fprintf(stderr, "intern %%llu ALL\\n", all); }
__INIT__
""" % (len(names), ", ".join('"%s"' % n for n in names), len(names))
m = re.search(r"^int main\([^\n]*\)\n\{\n", s, re.M)
s = s[:m.end()] + "    atexit(in_say);\n" + s[m.end():]
open(sys.argv[2], "w").write(top.replace("__INIT__\n", "") + s)
sys.stderr.write("callers %d\n" % len(names))
