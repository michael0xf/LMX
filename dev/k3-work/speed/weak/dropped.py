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
s, n = re.subn(r"^static int l_Names_arena_address_record_bind_[0-9a-f]+\(KernelArena \* arena, void \* address, KernelLmx \* record\)\n\{",
               lambda m: m[0] + "\n    dr_bound((void *) address);", s, flags=re.M)
assert n == 1, n
# memory given out again at a dropped address holds a new thing: hooked at the arena's two allocators
wrappers, hooked = "", 0
def allocator(m):
    global wrappers, hooked
    name, args = m[1], m[2]
    hooked += 1
    wrappers += "\nstatic unsigned char * %s(%s)\n{\n    unsigned char *p = %s_inner(%s);\n    if (p != 0) dr_new(p, count);\n    return p;\n}\n" % (name, args, name, ", ".join(a.split()[-1] for a in args.split(",")))
    return "static unsigned char * %s_inner(%s)\n{" % (name, args)
s = re.sub(r"^static unsigned char \* (l_Arena_arena_count_alignment_(?:allocate|owner_behind)_[0-9a-f]+)\((KernelArena \* arena[^)]*)\)\n\{", allocator, s, flags=re.M)
assert hooked == 2, hooked

s = "#include <stdio.h>\n#include <stdlib.h>\n#include <stdint.h>\nstatic void dr_drop(void *key);\nstatic void dr_ask(void *key, const char *who);\nstatic void dr_bound(void *key);\nstatic void dr_new(unsigned char *p, size_t count);\n" + s + r"""
#define DR_ROOM (1 << 20)
static void *dr_set[DR_ROOM];
static char dr_gone[DR_ROOM];  /* 1: bound again, not a dropped address now */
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
    dr_gone[at] = 0;
}
static void dr_new(unsigned char *p, size_t count) {
    uintptr_t a;
    if (dr_dropped == 0 || count > 65536) return;
    for (a = (uintptr_t) p; a < (uintptr_t) p + count + 8; a += 8) { int at = dr_at((void *) a); if (dr_set[at] != 0) dr_gone[at] = 1; }
}
static void dr_bound(void *key) { int at = dr_at(key); if (dr_set[at] != 0) dr_gone[at] = 1; }
static void dr_ask(void *key, const char *who) {
    if (getenv("DR_POKE") != 0 && dr_dropped != 0 && dr_asked == 0) dr_set[dr_at(key)] = key;
    if (dr_set[dr_at(key)] != 0 && !dr_gone[dr_at(key)]) {
        if (dr_asked++ < 5) {
            void **frame = (void **) __builtin_frame_address(0);
            int up;
            fprintf(stderr, "asked for a dropped row by %s at %p chain", who, key);
            for (up = 0; up < 14 && frame != 0; up++) {
                fprintf(stderr, " %lx", (unsigned long) frame[1]);
                if ((void **) frame[0] <= frame) break;
                frame = (void **) frame[0];
            }
            fprintf(stderr, "\n");
        }
    }
}
"""
open(sys.argv[2], "w").write(s + wrappers)
