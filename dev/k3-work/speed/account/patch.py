# hooks in a copy of the tool's C: every arena allocation, the freeze at the end of the load, counters of binds, trials and joins. patch.py lmx.c
import sys, re
p = sys.argv[1]; s = open(p, encoding="utf-8", errors="surrogateescape").read()
def defs(name, args=""):
    return [x for x in re.finditer(r"^static [^\n;=]*\b" + name + r"_[0-9a-f]{16}\([^\n;]*\)\n\{\n", s, re.M) if args in x.group(0)]
def sub(a, b, n=1):
    global s
    assert s.count(a) == n, (a, s.count(a)); s = s.replace(a, b)
sub("    size_t entries = chunk->owned;\n    if (lm_owner[0] != 0) {", "    size_t ac_was = chunk->used;\n    size_t entries = chunk->owned;\n    if (lm_owner[0] != 0) {")
sub("    return start + padding;\n}", "    ac_start = start + padding; ac_note(chunk, lm_count[0] + lm_behind[0], (from - ac_was) + padding, lm_owner[0] != 0);\n    return start + padding;\n}")
for x in reversed(defs("l_Arena_arena_count_alignment_owner_behind", "KernelArena")):
    s = s[:x.end()] + "    ac_arena = arena;\n" + s[x.end():]
names = []
def count(rx, label):
    global s
    found = defs(rx)
    for x in reversed(found):
        s = s[:x.end()] + "    ac_count[%d]++; if (ac_count[1] > ac_count[2] && %d == 0) ac_count[3]++;\n" % (label, label) + s[x.end():]
    return len(found)
print("hooked: binds %d, marks %d, reverts %d, thread collects %d" % (count("l_Names_arena_address_record_bind", 0), count("l_Checkpoint_scratch_arena_mark", 1), count("l_Checkpoint_arena_point_revert", 2), count("l_Collection_arena_thread_collect", 4)))
for x in reversed(defs("l_Arena_arena_release(?:_attached)?")):
    s = s[:x.end()] + "    ac_released(arena);\n" + s[x.end():]
d = defs("l_Stub_load_graph"); assert d
k = s.index("l_Stub_program_to_ref_lmx_read_", d[0].end()); k = s.index(";\n", k) + 2
s = s[:k] + "    ac_freeze();\n" + s[k:]
at = s.index("\n", s.index("#include <")) + 1
s = s[:at] + "extern void ac_note(void *, unsigned long, unsigned long, int); extern void ac_released(void *); extern void ac_freeze(void); extern void *ac_arena; extern void *ac_start; static unsigned long long ac_count[8];\n" + s[at:]
s += "\n__attribute__((destructor)) static void ac_say(void){ extern int dprintf(int, const char *, ...); dprintf(2, \"counts: binds %llu, marks %llu, reverts %llu, binds after a mark not reverted %llu, thread collects %llu\\n\", ac_count[0], ac_count[1], ac_count[2], ac_count[3], ac_count[4]); }\n"
open(p, "w", encoding="utf-8", errors="surrogateescape").write(s)
