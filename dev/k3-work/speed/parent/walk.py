# every store of a Structure's parent header, by function: how often, how deep the walk from the new parent to 0, and how many
# of them store into a Structure that has no cells yet. walk.py IN_C OUT_C
import re, sys
s = open(sys.argv[1]).read()
names, cur, out = [], "?", []
STORE = re.compile(r"^(\s*)([(A-Za-z_][^\"=]*?)->parent = (.+);\s*$")
for line in s.split("\n"):
    head = re.match(r"^static [^;=]*?\bl_([A-Za-z0-9_]+?)_[0-9a-f]{16}\(.*\)$", line)
    if head:
        cur = head[1]
    m = STORE.match(line)
    if m and not line.lstrip().startswith("static"):
        i = len(names); names.append(cur)
        line = "%s_Generic((%s), KernelLmx *: pw_note(%d, (void *) (%s), (void *) (%s)), default: (void) 0);\n%s" % (m[1], m[2], i, m[2], m[3], line)
    out.append(line)
s = "\n".join(out)
at = s.index("struct KernelLmx {"); at = s.index("};", at) + 2
body = """
#include <stdio.h>
#include <stdlib.h>
static const char *pw_name[] = {%s};
static unsigned long long pw_n[%d], pw_steps[%d], pw_empty[%d], pw_empty_steps[%d], pw_max[%d], pw_cycle;
static void pw_say(void) { for (int i = 0; i < %d; i++) if (pw_n[i]) fprintf(stderr, "site %%llu steps %%llu max %%llu empty %%llu emptysteps %%llu %%s\\n", pw_n[i], pw_steps[i], pw_max[i], pw_empty[i], pw_empty_steps[i], pw_name[i]); if (pw_cycle) fprintf(stderr, "cycles %%llu\\n", pw_cycle); }
static void pw_note(int i, void *s, void *p) { static int set; if (!set) { set = 1; atexit(pw_say); }
    unsigned long long d = 0; for (struct KernelLmx *u = p; u && d < 100000; u = u->parent) d++; if (d >= 100000) pw_cycle++;
    pw_n[i]++; pw_steps[i] += d; if (d > pw_max[i]) pw_max[i] = d; if (s && ((struct KernelLmx *) s)->length == 0) { pw_empty[i]++; pw_empty_steps[i] += d; } }
""" % (", ".join('"%s"' % n for n in names), *([len(names)] * 6))
open(sys.argv[2], "w").write(s[:at] + body + s[at:])
sys.stderr.write("stores %d\n" % len(names))
