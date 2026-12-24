# how often a small direct-mapped memory of Names arena_address lookup would answer, valid while the arena's binds stand. hits.py IN_C OUT_C
import re, sys
s = open(sys.argv[1]).read()
m = re.search(r"^static ([^\n;=]*?)\b(l_Names_arena_address_lookup_[0-9a-f]{16})\(([^\n]*)\)\n\{\n", s, re.M)
result, name, args = m[1], m[2], m[3]
given = [a.split()[-1].lstrip("*") for a in args.split(",")]
end = s.index("\n}\n", m.end()) + 3
body = s[m.start():end].replace(name + "(", "hm_x_(", 1)
wrap = """static %s%s(%s)
{
    %shm_r = hm_x_(%s);
    unsigned long long stamp = (unsigned long long) %s->binds;
    hm_ask++;
    for (int k = 0; k < 4; k++) {
        size_t at = ((uintptr_t) %s >> 3) & (hm_size[k] - 1);
        if (hm_place[k][at] == (void *) %s && hm_stamp[k][at] == stamp) { hm_hit[k]++; if (hm_val[k][at] != (void *) hm_r) hm_wrong++; }
        hm_place[k][at] = (void *) %s; hm_stamp[k][at] = stamp; hm_val[k][at] = (void *) hm_r;
        if (hm_place[k][at] == 0) hm_wrong++;
    }
    return hm_r;
}
""" % (result, name, args, result, ", ".join(given), given[0], given[1], given[1], given[1])
s = s[:m.start()] + "static %s%s(%s);\n" % (result, name, args) + body + wrap + s[end:]
head = """#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static size_t hm_size[4] = {1024, 8192, 65536, 524288};
static void *hm_place[4][524288], *hm_val[4][524288]; static unsigned long long hm_stamp[4][524288];
static unsigned long long hm_ask, hm_hit[4], hm_wrong;
static void hm_say(void) { fprintf(stderr, "asks %llu; hits of 1k %llu, 8k %llu, 64k %llu, 512k %llu; wrong %llu\\n", hm_ask, hm_hit[0], hm_hit[1], hm_hit[2], hm_hit[3], hm_wrong); }
"""
s = re.sub(r"^(int main\([^\n]*\)\n\{\n)", lambda mm: mm[1] + "    atexit(hm_say);\n", s, count=1, flags=re.M)
open(sys.argv[2], "w").write(head + s)
