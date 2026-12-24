# fable_pc's count for rows weak by record: how many lookups ask for an address whose row the collection dropped although its chunk lives.
# dropped.py IN_C OUT_C ; the product prints «dropped D asked A» at its end, and who asked
import re, sys
s = open(sys.argv[1]).read()

# the pruning walk is the one that writes `tail->next`; inside it, before the test of the key
walk = None
for m in re.finditer(r"^static void l_Collection_arena_thread_state_state_head_[0-9a-f]+\([^\n]*\)\n\{.*?^\}", s, re.M | re.S):
    if "head[0] = 0" in m[0] and "reached" in m[0]:
        walk = m
assert walk, "no pruning walk"
body, n = re.subn(r"(\n)(    if \((l_Collection_state_address_reached_[0-9a-f]+)\(state, (fields->key\[0\])\) != 0\) \{)",
                  lambda m: m[1] + "    if (%s(state, %s) == 0) dr_drop(%s);\n" % (m[3], m[4], m[4]) + m[2], walk[0])
assert n == 1, n
s = s[:walk.start()] + body + s[walk.end():]

# the two lookups by address
asked = 0
def ask(m):
    global asked
    asked += 1
    return m[0] + "\n    dr_ask((void *) address, __func__);"
s = re.sub(r"^static KernelLmx \* l_Names_arena_address_row_[A-Za-z_]+_[0-9a-f]+\(KernelArena \* arena, void \* address\)\n\{", ask, s, flags=re.M)
assert asked >= 1, asked

s = "#include <stdio.h>\n#include <stdlib.h>\n#include <stdint.h>\nstatic void dr_drop(void *key);\nstatic void dr_ask(void *key, const char *who);\n" + s + r"""
#define DR_ROOM (1 << 20)
static void *dr_set[DR_ROOM];
static long dr_dropped, dr_asked;
static int dr_at(void *key) {
    unsigned long h = ((uintptr_t) key >> 3) * 2654435761u % DR_ROOM;
    while (dr_set[h] != 0 && dr_set[h] != key) h = (h + 1) % DR_ROOM;
    return (int) h;
}
static void dr_report(void) { fprintf(stderr, "dropped %ld asked %ld\n", dr_dropped, dr_asked); }
static void dr_drop(void *key) {
    int at = dr_at(key);
    if (dr_dropped == 0) atexit(dr_report);
    if (dr_set[at] == 0 && dr_dropped < DR_ROOM / 2) { dr_set[at] = key; dr_dropped++; }
}
static void dr_ask(void *key, const char *who) {
    if (getenv("DR_POKE") != 0 && dr_dropped != 0 && dr_asked == 0) dr_set[dr_at(key)] = key;
    if (dr_set[dr_at(key)] != 0) {
        if (dr_asked++ < 5) fprintf(stderr, "asked for a dropped row by %s\n", who);
    }
}
"""
open(sys.argv[2], "w").write(s)
