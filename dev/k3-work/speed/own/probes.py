# what one ask of a slot's name costs: the places of the tables looked at, by hit or miss, and in which table. probes.py IN_C OUT_C
import re, sys
s = open(sys.argv[1]).read()
m = re.search(r"^static [^\n;=]*?\b(l_Names_name_index_address_find_[0-9a-f]{16})\(([^\n]*)\)\n\{\n(.*?)^\}\n", s, re.M | re.S)
body = m[3]
given = [a.split()[-1].lstrip("*") for a in m[2].split(",")]
# a place looked at: every read of the second word of a pair; a table: every turn of the outer loop
looked = re.compile(r"^(\s*)(.*\bslots\[\(?\(?\(?2U \* at\)? \+ 1U\)?\]?.*)$", re.M)
assert looked.search(body), body
body = looked.sub(lambda g: "%spr_places++;\n%s%s" % (g[1], g[1], g[2]), body, 1)
outer = re.compile(r"^(\s*)while \(table != 0\) \{\n", re.M)
assert outer.search(body), body
body = outer.sub(lambda g: g[0] + g[1] + "pr_tables++;\n", body, 1)
s = s[:m.start(3)] + "    pr_start();\n" + body + s[m.end(3):]
head = """#include <stdio.h>
#include <stdlib.h>
static unsigned long long pr_asks, pr_places, pr_tables, pr_lp, pr_lt, pr_hit[2], pr_hp[2], pr_ht[2], pr_max, pr_dist[8];
static void pr_say(void); static void pr_end(int found) { unsigned long long p = pr_places - pr_lp, t = pr_tables - pr_lt; int h = found != 0; pr_hit[h]++; pr_hp[h] += p; pr_ht[h] += t; if (p > pr_max) pr_max = p; pr_dist[p > 7 ? 7 : p]++; }
static void pr_start(void) { static int set; if (!set) { set = 1; atexit(pr_say); } pr_asks++; pr_lp = pr_places; pr_lt = pr_tables; }
static void pr_say(void) { for (int h = 1; h >= 0; h--) if (pr_hit[h]) fprintf(stderr, "%s %llu places %.3f tables %.3f\\n", h ? "hits" : "misses", pr_hit[h], (double) pr_hp[h] / pr_hit[h], (double) pr_ht[h] / pr_hit[h]);
    fprintf(stderr, "asks %llu places %.3f max %llu; by places 0..7+:", pr_asks, (double) pr_places / pr_asks, pr_max); for (int i = 0; i < 8; i++) fprintf(stderr, " %llu", pr_dist[i]); fprintf(stderr, "\\n"); }
"""
# every return of the function tells what it found
start = s.index("    pr_start();\n")
end = s.index("\n}\n", start)
inner = re.sub(r"return ([^;]+);", r"{ KernelLmx *pr_r = (\1); pr_end(pr_r != 0); return pr_r; }", s[start:end])
s = s[:start] + inner + s[end:]
first = s.index("/*@ definition ")
open(sys.argv[2], "w").write(s[:first] + head + s[first:])
