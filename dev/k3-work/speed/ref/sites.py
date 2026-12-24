# calls through a reference to a method in the C of the tool: a local, a parameter or a field of a function type called like a function, and `lm_call`
# (the entry taken from a row). sites.py IN_C OUT_C ; the product prints «ref <calls> <kind> <function>:<name>» and «sites N» at its end
import re, sys
s = open(sys.argv[1]).read()
types = set(re.findall(r"typedef [^;{]*?\(\s*\*\s*([A-Za-z_]\w*)\s*\)\s*\(", s))
fields = set()
for body in re.findall(r"struct [A-Za-z_]\w* \{(.*?)\n\};", s, re.S):
    for t, n in re.findall(r"^\s*([A-Za-z_]\w*)\s+([A-Za-z_]\w*);", body, re.M):
        if t in types:
            fields.add(n)
    fields.update(re.findall(r"\(\s*\*\s*([A-Za-z_]\w*)\s*\)\s*\(", body))
names, out, current, local = [], [], None, set()
declared = re.compile(r"\b(%s)\s+([A-Za-z_]\w*)\b" % "|".join(sorted(types, key=len, reverse=True)))
pointer_param = re.compile(r"\(\s*\*\s*([A-Za-z_]\w*)\s*\)\s*\(")
for line in s.split("\n"):
    head = re.match(r"^(?:static )?[A-Za-z_][^=;]*?\b(l_[A-Za-z0-9_]+?|main)(?:_[0-9a-f]{16})?\((.*)\)$", line)
    if head:
        current, local = head[1], set(n for _, n in declared.findall(head[2])) | set(pointer_param.findall(head[2]))
        out.append(line)
        continue
    if current is None or not line.startswith("    "):
        out.append(line)
        continue
    found = declared.findall(line)
    local.update(n for _, n in found)
    local.update(pointer_param.findall(line) if "typedef" not in line and re.match(r"\s*[A-Za-z_][\w \*]*\(\s*\*", line) else [])
    def wrap(m, kind):
        names.append("%s %s:%s" % (kind, current[2:], m[2]))
        return "%s(mr_hit(%d), %s)(" % (m[1], len(names) - 1, m[2])
    if local:
        line = re.sub(r"(^|[^\w.>])(%s)\(" % "|".join(sorted(map(re.escape, local), key=len, reverse=True)), lambda m: wrap(m, "thunk" if m[2] == "lm_call" else "local"), line)
    if fields:
        line = re.sub(r"(\b[A-Za-z_]\w*(?:->|\.))(%s)\(" % "|".join(sorted(map(re.escape, fields), key=len, reverse=True)), lambda m: wrap(m, "field"), line)
    out.append(line)
table = ", ".join('"%s"' % n for n in names) or '""'
head = """#include <stdio.h>
#include <stdlib.h>
static long mr_calls[%d];
static const char *mr_names[] = {%s};
static void mr_report(void) { fprintf(stderr, "sites %d\\n"); for (int i = 0; i < %d; i++) if (mr_calls[i]) fprintf(stderr, "ref %%ld %%s\\n", mr_calls[i], mr_names[i]); }
static void mr_hit(int i) { static int set; if (!set) { set = 1; atexit(mr_report); } mr_calls[i]++; }
""" % (len(names) + 1, table, len(names), len(names))
open(sys.argv[2], "w").write(head + "\n".join(out))
