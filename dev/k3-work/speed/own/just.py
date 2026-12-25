# who asks the name of a slot that was asked for JUST BEFORE (within the last 4 asks of anybody), and by whom before: what a
# caller that has just read it could hand down. just.py IN_C OUT_C
import re, sys
s = open(sys.argv[1]).read()
fn = re.search(r"\bl_" + sys.argv[3] + r"_[0-9a-f]{16}\b", s)[0]
d = re.search(r"^static ([^\n;=]*?)\b%s\(([^\n]*)\)\n\{\n" % fn, s, re.M)
names, cur, out = [], "?", []
for line in s.split("\n"):
    head = re.match(r"^static [^;=]*?\bl_([A-Za-z0-9_]+?)_[0-9a-f]{16}\(.*\)$", line)
    if head:
        cur = head[1]
    elif fn + "(" in line and not line.startswith("static"):
        parts = line.split(fn + "(")
        line = parts[0]
        for p in parts[1:]:
            line += "jb_call(%d, " % len(names) + p
            names.append(cur)
    out.append(line)
s = "\n".join(out)
given = [a.split()[-1].lstrip("*") for a in d[2].split(",")]
proto = re.search(r"^static [^\n]*\b%s\([^\n]*\);\n" % fn, s, re.M)
wrap = "static %sjb_call(int jb_site, %s) { jb_note(jb_site, (void *) %s); return %s(%s); }\n" % (d[1], d[2], given[1], fn, ", ".join(given))
s = s[:proto.end()] + wrap + s[proto.end():]
head = """#include <stdio.h>
#include <stdlib.h>
#define JB_N %d
static const char *jb_name[] = {%s};
static unsigned long long jb_asks[JB_N], jb_just[JB_N], jb_pair[JB_N][JB_N]; static void *jb_slot[4]; static int jb_by[4], jb_at;
static void jb_say(void) { unsigned long long a = 0, j = 0; for (int i = 0; i < JB_N; i++) { a += jb_asks[i]; j += jb_just[i]; } fprintf(stderr, "all %%llu just %%llu\\n", a, j);
    for (int i = 0; i < JB_N; i++) for (int k = 0; k < JB_N; k++) if (jb_pair[i][k] > 200000) fprintf(stderr, "pair %%llu %%s (%%d) after %%s (%%d)\\n", jb_pair[i][k], jb_name[i], i, jb_name[k], k); }
static void jb_note(int site, void *slot) { static int set; if (!set) { set = 1; atexit(jb_say); } jb_asks[site]++;
    for (int k = 1; k <= 4; k++) { int at = (jb_at - k) & 3; if (jb_slot[at] == slot) { jb_just[site]++; jb_pair[site][jb_by[at]]++; break; } }
    jb_slot[jb_at & 3] = slot; jb_by[jb_at & 3] = site; jb_at++; }
""" % (len(names), ", ".join('"%s"' % n for n in names))
open(sys.argv[2], "w").write(head + s)
