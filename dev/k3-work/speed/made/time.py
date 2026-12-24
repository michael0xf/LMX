# the time inside named functions of a product (calls and microseconds each, inclusive; and the whole run). time.py IN_C OUT_C name-part ...
import re, sys
s = open(sys.argv[1]).read()
done = []
for part in sys.argv[3:]:
    m = re.search(r"^static ([^\n;=]*?)\b(l_%s[A-Za-z0-9_]*)\(([^\n]*)\)\n\{\n" % part, s, re.M)
    if not m:
        continue
    result, name, args = m[1], m[2], m[3]
    given = ", ".join(a.split()[-1].lstrip("*") for a in args.split(",")) if args not in ("", "void") else ""
    i = len(done)
    done.append(part)
    wrap = "static %s%s(%s)\n{\n    long long at = tm_now(); %stm_x_%s(%s); tm_ns[%d] += tm_now() - at; tm_n[%d]++;%s\n}\n" % (
        result, name, args, "" if result.strip() == "void" else result + "tm_r = ", name, given, i, i, "" if result.strip() == "void" else " return tm_r;")
    end = s.index("\n}\n", m.end()) + 3
    body = s[m.start():end].replace("%s(" % name, "tm_x_%s(" % name, 1)
    proto = "static %s%s(%s);\n" % (result, name, args)
    s = s[:m.start()] + proto + body + wrap + s[end:]
head = """#include <stdio.h>
#include <stdlib.h>
#include <time.h>
static long long tm_ns[%d]; static long tm_n[%d]; static long long tm_start;
static long long tm_now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec * 1000000000LL + t.tv_nsec; }
static void tm_say(void) { static const char *n[] = {%s}; for (int i = 0; i < %d; i++) fprintf(stderr, "%%s: %%ld calls %%.3f ms; ", n[i], tm_n[i], tm_ns[i] / 1e6); fprintf(stderr, "run %%.3f ms\\n", (tm_now() - tm_start) / 1e6); }
""" % (len(done) + 1, len(done) + 1, ", ".join('"%s"' % d for d in done), len(done))
# the report is registered and the clock started at the first line of main
s = re.sub(r"^(int main\([^\n]*\)\n\{\n)", lambda m: m[1] + "    tm_start = tm_now(); atexit(tm_say);\n", s, count=1, flags=re.M)
open(sys.argv[2], "w").write(head + s)
