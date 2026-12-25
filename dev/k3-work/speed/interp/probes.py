# Names arena_slot lookup: asks, places looked at (mean, the longest) and asks of seven places or more. probes.py IN_C OUT_C
import re, sys
s = open(sys.argv[1]).read()
m = re.search(r"^static [^\n;=]*?\b(l_Names_arena_slot_lookup_[0-9a-f]{16})\([^\n]*\)\n\{\n", s, re.M)
end = re.compile(r"^\}\n", re.M).search(s, m.end()).end()
body = s[m.end():end]
loop = re.search(r"^ *while \([^\n]*tries[^\n]*\{\n", body, re.M)
assert loop, body
body = "    unsigned pr_n = 0;\n" + body[:loop.end()] + "        pr_step(++pr_n);\n" + body[loop.end():]
body = "    pr_asks++;\n" + body
head = """#include <stdio.h>
#include <stdlib.h>
static unsigned long long pr_asks, pr_places, pr_long; static unsigned pr_max; static int pr_on;
static void pr_say(void) { fprintf(stderr, "probes asks %llu places %llu mean %.2f longest %u seven-or-more %llu\\n", pr_asks, pr_places, (double) pr_places / pr_asks, pr_max, pr_long); }
static void pr_step(unsigned n) { if (!pr_on) { pr_on = 1; atexit(pr_say); } pr_places++; if (n > pr_max) pr_max = n; if (n == 7) pr_long++; }
"""
open(sys.argv[2], "w").write(head + s[:m.end()] + body + s[end:])
