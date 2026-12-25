# who asks the name of a slot, and how often the SAME INVOCATION of the asker asks the same slot again (what a local could carry). askers.py IN_C OUT_C
import re, sys
s = open(sys.argv[1]).read()
fn = re.search(r"\bl_Names_arena_slot_lookup_[0-9a-f]{16}\b", s)[0]
d = re.search(r"^static ([^\n;=]*?)\b%s\(([^\n]*)\)\n\{\n" % fn, s, re.M)
names, out, cur, has = [], [], None, False
parts = re.split(r"(^static [^\n;=]*?\bl_[A-Za-z0-9_]+\([^\n]*\)\n\{\n.*?^\}\n)", s, flags=re.M | re.S)
for i, p in enumerate(parts):
    head = re.match(r"static [^\n;=]*?\b(l_[A-Za-z0-9_]+?)_[0-9a-f]{16}\(", p)
    if i % 2 == 1 and head and fn + "(" in p.split("\n{\n", 1)[1]:
        names.append(head[1][2:])
        j = len(names) - 1
        first, rest = p.split("\n{\n", 1)
        rest = rest.replace(fn + "(", "as_call(%d, as_inv, " % j)
        p = first + "\n{\n    unsigned long long as_inv = ++as_serial;\n" + rest
    parts[i] = p
s = "".join(parts)
args = d[2]
given = [a.split()[-1].lstrip("*") for a in args.split(",")]
proto = re.search(r"^static [^\n]*\b%s\([^\n]*\);\n" % fn, s, re.M)
wrap = "static %sas_call(int as_site, unsigned long long as_i, %s) { as_note(as_site, as_i, (void *) %s); return %s(%s); }\n" % (d[1], args, given[1], fn, ", ".join(given))
s = s[:proto.end()] + wrap + s[proto.end():]
head = """#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#define AS_N %d
static const char *as_name[] = {%s};
static unsigned long long as_serial, as_asks[AS_N + 1], as_again[AS_N + 1];
static struct { void *slot; unsigned long long inv; } as_seen[1 << 16];
/* distinct slots are counted over a sample, one slot in 64 by its address: the set cannot go round */
#define AS_SET (1u << 23)
static uint64_t as_set[AS_SET]; static size_t as_used; static unsigned long long as_new[AS_N + 1], as_in[AS_N + 1], as_all, as_in_all, as_lost;
static void as_say(void) { for (int i = 0; i < AS_N; i++) if (as_asks[i]) fprintf(stderr, "ask %%llu again %%llu sample %%llu distinct %%llu %%s\\n", as_asks[i], as_again[i], as_in[i], as_new[i], as_name[i]); fprintf(stderr, "sample-asks %%llu distinct-slots %%llu lost %%llu\\n", as_in_all, as_all, as_lost); }
static int as_put(uint64_t key) { size_t h = (key * 0x9E3779B97F4A7C15ULL) >> 41; for (;;) { if (as_set[h] == key) return 0; if (!as_set[h]) { if (as_used >= AS_SET / 4 * 3) { as_lost++; return 0; } as_used++; as_set[h] = key; return 1; } h = (h + 1) & (AS_SET - 1); } }
static void as_note(int site, unsigned long long inv, void *slot) { static int set; if (!set) { set = 1; atexit(as_say); }
    if (((((uintptr_t) slot >> 3) * 0x9E3779B97F4A7C15ULL) >> 58) == 0) { as_in[site]++; as_in_all++; if (as_put((uintptr_t) slot | ((uint64_t) (site + 1) << 48))) as_new[site]++; if (as_put((uintptr_t) slot)) as_all++; }
    as_asks[site]++; size_t h = (((uintptr_t) slot >> 3) ^ (inv * 2654435761u)) & 65535;
    if (as_seen[h].slot == slot && as_seen[h].inv == inv) as_again[site]++; else { as_seen[h].slot = slot; as_seen[h].inv = inv; } }
""" % (len(names), ", ".join('"%s"' % n for n in names))
open(sys.argv[2], "w").write(head + s)
