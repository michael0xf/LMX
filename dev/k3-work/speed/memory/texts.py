# for some steps: calls, milliseconds (a step inside itself counted once), bytes asked of arenas; each whole read by the Reader
# on its own line. texts.py IN_C OUT_C
import re, sys
s = open(sys.argv[1]).read()
def find(name): return re.search(r"^static ([^\n;=]*?)\b(l_%s_[0-9a-f]{16})\(([^\n]*)\)\n\{\n" % name, s, re.M)
names = ["Stub_program_to_ref_lmx_read", "Reader_arena_source_count_read", "Builder_arena_root_graph",
         "Writer_arena_structure_to_int_refusal", "L1Unit_L1Unit_write", "L1Graph_arena_bytes_count_refusal_read"]
found = []
for n in names:
    m = find(n)
    if not m:
        sys.stderr.write("not found %s\n" % n); continue
    i = len(found); found.append(m[2][2:-17]); ret, fn, args = m[1], m[2], m[3]
    given = [a.split()[-1].lstrip("*") for a in args.split(",")]
    call = fn + "_in(" + ", ".join(given) + ")"
    s = s[:m.start()] + s[m.start():].replace(fn + "(", fn + "_in(", 1)
    at = s.index(fn + "_in(", m.start()); end = re.compile(r"^\}\n", re.M).search(s, at).end()
    body = "long long b = tx_now(); unsigned long long a = tx_asked; tx_in[%d]++; %sr = %s; if (!--tx_in[%d]) tx_add(%d, b, a); return r;" % (i, ret, call, i, i)
    if n == "Reader_arena_source_count_read":
        body = ("tx_read += (unsigned long long) " + given[2] + "; long long b = tx_now(); unsigned long long a = tx_asked; " + ret + "r = " + call + "; tx_add(" + str(i) + ", b, a); "
                + 'fprintf(stderr, "read %llu ms %lld arenaMB %llu\\n", (unsigned long long) ' + given[2] + ", (tx_now() - b) / 1000000, (tx_asked - a) >> 20); return r;")
    s = s[:end] + "static " + ret + fn + "(" + args + ") { " + body + " }\n" + s[end:]
alloc = find("Arena_arena_count_alignment_allocate")
s = s[:alloc.end()] + "    tx_asked += (unsigned long long) (%s);\n" % alloc[3].split(",")[1].split()[-1] + s[alloc.end():]
head = """#include <stdio.h>
#include <stdlib.h>
#include <time.h>
static int tx_in[16], tx_set; static unsigned long long tx_asked, tx_read, tx_ns[16], tx_calls[16], tx_mem[16];
static const char *tx_name[] = {%s};
static void tx_say(void) { for (int i = 0; i < %d; i++) fprintf(stderr, "step %%s calls %%llu ms %%llu arenaMB %%llu\\n", tx_name[i], tx_calls[i], tx_ns[i] / 1000000, tx_mem[i] >> 20); fprintf(stderr, "bytes-read-by-the-reader-from-outside %%llu\\n", tx_read); }
static long long tx_now(void) { struct timespec t; if (!tx_set) { tx_set = 1; atexit(tx_say); } clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec * 1000000000LL + t.tv_nsec; }
static void tx_add(int i, long long b, unsigned long long a) { tx_calls[i]++; tx_ns[i] += tx_now() - b; tx_mem[i] += tx_asked - a; }
""" % (", ".join('"%s"' % n for n in found), len(found))
open(sys.argv[2], "w").write(head + s)
