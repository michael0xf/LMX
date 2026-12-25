# how many documents of a mark are read, over how many bytes, and what their opening and closing take. marks.py IN_C OUT_C
import re, sys
s = open(sys.argv[1]).read()
def find(name): return re.search(r"^static ([^\n;=]*?)\b(l_%s_[0-9a-f]{16})\(([^\n]*)\)\n\{\n" % name, s, re.M)
names = ["Reader_arena_source_count_list_read", "Document_arena_source_count_open", "Document_document_close", "Ownership_arena_release",
         "Message_canonical_chunk_size_open", "Arena_chunk_size_create", "Reader_state_to_int_run"]
found = []
for n in names:
    m = find(n)
    if not m:
        sys.stderr.write("not found %s\n" % n); continue
    i = len(found); found.append(n); ret, fn, args = m[1], m[2], m[3]
    given = ", ".join(a.split()[-1].lstrip("*") for a in args.split(","))
    s = s[:m.start()] + s[m.start():].replace(fn + "(", fn + "_in(", 1)
    at = s.index(fn + "_in(", m.start()); end = re.compile(r"^\}\n", re.M).search(s, at).end()
    extra = "if (mk_depth) mk_inner[%d]++; " % i
    pre = "int mk_d0 = mk_depth; mk_seen(%s, %s); " % (given.split(", ")[1], given.split(", ")[2]) if n == "Reader_arena_source_count_list_read" else extra
    post = "mk_depth--; if (mk_d0) mk_marks_ns += mk_now() - b; " if n == "Reader_arena_source_count_list_read" else ""
    call = "%s_in(%s)" % (fn, given)
    body = ("long long b = mk_now(); %s%s; mk_add(%d, b); %s" % (pre, call, i, post)) if ret.strip() == "static void" or ret.strip() == "void" else "long long b = mk_now(); %s%s r = %s; mk_add(%d, b); %sreturn r;" % (pre, ret.strip(), call, i, post)
    s = s[:end] + "static %s%s(%s) { %s }\n" % (ret, fn, args, body) + s[end:]
head = """#include <stdio.h>
#include <stdlib.h>
#include <time.h>
static unsigned long long mk_marks_ns, mk_docs, mk_bytes, mk_ns[16], mk_calls[16], mk_inner[16]; static int mk_depth, mk_set;
static const char *mk_name[] = {%s};
static void mk_say(void) { fprintf(stderr, "documents-of-a-mark %%llu bytes %%llu\\n", mk_docs, mk_bytes); for (int i = 0; i < %d; i++) fprintf(stderr, "step %%s calls %%llu ms %%llu\\n", mk_name[i], mk_calls[i], mk_ns[i] / 1000000); }
static unsigned long long mk_dd[8], mk_db[8], mk_sz[8], mk_szb[8]; static int mk_shown;
static void mk_seen(const char *bytes, unsigned long long n) { int d = mk_depth > 7 ? 7 : mk_depth; mk_dd[d]++; mk_db[d] += n; int k = 0; while (k < 7 && n >= (16ULL << (2 * k))) k++; mk_sz[k]++; mk_szb[k] += n; mk_docs++; mk_bytes += n; mk_depth++;
    if (n > 20000 && mk_shown < 6) { mk_shown++; fprintf(stderr, "big depth %%d bytes %%llu: %%.90s\\n", d, n, bytes); } }
static void mk_say2(void) { fprintf(stderr, "depth-of-marks-ms %%llu\\n", mk_marks_ns / 1000000); for (int i = 0; i < 8; i++) if (mk_dd[i]) fprintf(stderr, "depth %%d documents %%llu bytes %%llu\\n", i, mk_dd[i], mk_db[i]); for (int i = 0; i < 8; i++) if (mk_sz[i]) fprintf(stderr, "size under %%llu documents %%llu bytes %%llu\\n", 16ULL << (2 * i), mk_sz[i], mk_szb[i]); }
static long long mk_now(void) { struct timespec t; if (!mk_set) { mk_set = 1; atexit(mk_say); atexit(mk_say2); } clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec * 1000000000LL + t.tv_nsec; }
static void mk_add(int i, long long b) { mk_calls[i]++; mk_ns[i] += mk_now() - b; }
""" % (", ".join('"%s"' % n for n in found), len(found))
open(sys.argv[2], "w").write(head + s)
