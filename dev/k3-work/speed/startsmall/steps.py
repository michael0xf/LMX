# microseconds of each step of a program's start, printed once at exit. steps.py IN_C OUT_C
import re, sys
s = open(sys.argv[1]).read()
names = ["Stub_open_run", "Message_chunk_size_open", "Message_canonical_chunk_size_open", "Stub_load_graph", "Platform_path_out_count_read",
         "L1Graph_arena_bytes_count_refusal_read", "Names_arena_own_spellings", "Reader_arena_source_count_read", "Builder_arena_root_graph", "Document_document_close",
         "Stub_begin_run", "Thread_arena_graph_limit_create", "ExecutorMail_arena_create", "Thread_item_to_int_enter", "NativeRows_arena_root_from_to_to_int_bou[a-z_]*", "FoldBases_FoldBases_run"]
found = []
for n in names:
    m = re.search(r"^static ([^\n;=]*?)\b(l_%s_[0-9a-f]{16})\(([^\n]*)\)\n\{\n" % n, s, re.M)
    if not m:
        sys.stderr.write("not found: %s\n" % n); continue
    i = len(found); found.append(n)
    ret, fn, args = m[1], m[2], m[3]
    given = ", ".join(a.split()[-1].lstrip("*") for a in args.split(",")) if args.strip() not in ("", "void") else ""
    s = s[:m.start()] + s[m.start():].replace(fn + "(", fn + "_in(", 1)
    end = re.compile(r"^\}\n", re.M).search(s, s.index(fn + "_in(", m.start())).end()
    call = "%s_in(%s)" % (fn, given)
    if ret.strip() == "void":
        body = "long long b = st_now(); %s; st_add(%d, b);" % (call, i)
    else:
        body = "long long b = st_now(); %sr = %s; st_add(%d, b); return r;" % (ret, call, i)
    s = s[:end] + "static %s%s(%s) { %s }\n" % (ret, fn, args, body) + s[end:]
main = re.search(r"^int main\([^\n]*\)\n?\s*\{\n", s, re.M)
s = s[:main.end()] + "    st_start();\n" + s[main.end():]
head = """#include <stdio.h>
#include <stdlib.h>
#include <time.h>
static long long st_now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec * 1000000000LL + t.tv_nsec; }
static long long st_sum[%d], st_main;
static void st_add(int i, long long b) { st_sum[i] += st_now() - b; }
static const char *st_name[] = {%s};
static void st_say(void) { fprintf(stderr, "step main-to-exit %%lld\\n", (st_now() - st_main) / 1000); for (int i = 0; i < %d; i++) fprintf(stderr, "step %%s %%lld\\n", st_name[i], st_sum[i] / 1000); }
static void st_start(void) { st_main = st_now(); atexit(st_say); }
""" % (len(found), ", ".join('"%s"' % n for n in found), len(found))
open(sys.argv[2], "w").write(head + s)
