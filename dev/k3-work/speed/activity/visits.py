# how often the walk enters a cell: every method of Walk and Unit that takes a slot of the graph (`void ** slot`) is counted,
# over all distinct slots and method by method. visits.py IN_C OUT_C
import re, sys
s = open(sys.argv[1]).read()
names = []
def note(m):
    name, args = m[1], m[2]
    got = re.search(r"void \*\* (slot|cell|step)\b", args)
    if not got or not re.match(r"l_(Walk|Unit)_", name):
        return m[0]
    names.append(re.sub(r"_[0-9a-f]{16}$", "", name)[2:])
    return m[0] + "    vs_enter(%d, (void *) %s);\n" % (len(names) - 1, got[1])
s = re.sub(r"^static [^\n;=]*?\b(l_[A-Za-z0-9_]+_[0-9a-f]{16})\(([^\n]*)\)\n\{\n", note, s, flags=re.M)
head = """#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#define VS_M %d
static const char *vs_name[] = {%s};
#define VS_P (1u << 25)
static uint64_t vs_set[VS_P]; static size_t vs_used; static unsigned long long vs_n[VS_M], vs_d[VS_M], vs_all, vs_cells, vs_lost;
static int vs_put(uint64_t k) { size_t h = (k * 0x9E3779B97F4A7C15ULL) >> 39; for (;;) { if (vs_set[h] == k) return 0; if (!vs_set[h]) { if (vs_used >= VS_P / 4 * 3) { vs_lost++; return 0; } vs_used++; vs_set[h] = k; return 1; } h = (h + 1) & (VS_P - 1); } }
static void vs_say(void) { fprintf(stderr, "entries %%llu distinct-cells %%llu mean %%.2f lost %%llu methods %%d\\n", vs_all, vs_cells, (double) vs_all / vs_cells, vs_lost, VS_M);
    for (int i = 0; i < VS_M; i++) if (vs_n[i] > 200000) fprintf(stderr, "by %%llu cells %%llu %%s\\n", vs_n[i], vs_d[i], vs_name[i]); }
static void vs_enter(int m, void *slot) { static int set; if (!set) { set = 1; atexit(vs_say); } vs_all++; vs_n[m]++;
    if (vs_put((uintptr_t) slot)) vs_cells++; if (vs_put((uintptr_t) slot | ((uint64_t) (m + 1) << 48))) vs_d[m]++; }
""" % (len(names), ", ".join('"%s"' % n for n in names))
open(sys.argv[2], "w").write(head + s)
sys.stderr.write("methods %d\n" % len(names))
