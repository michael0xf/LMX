# who asks Walk arena_named_to_ref_ref found, how often the same (body, name) again, and how often the answer is 0. probe.py IN_C OUT_C
import re, sys
s = open(sys.argv[1]).read()
fn = re.search(r"\bl_" + (sys.argv[3] if len(sys.argv) > 3 else "Walk_arena_named_to_ref_ref_found") + r"_[0-9a-f]{16}\b", s)[0]
d = re.search(r"^static ([^\n;]*?)\b%s\(([^\n]*)\)\n\{\n" % fn, s, re.M)
names, current = [], ["?"]
out = []
for line in s.split("\n"):
    head = re.match(r"^static [^;=]*?\b(l_[A-Za-z0-9_]+?)_[0-9a-f]{16}\(.*\)$", line)
    if head:
        current[0] = head[1]
    if fn + "(" in line and not line.startswith("static") and current[0] != fn[:-17] and "fd_call" not in line:
        names.append(current[0][2:])
        line = line.replace(fn + "(", "fd_call(%d, " % (len(names) - 1))
    out.append(line)
s = "\n".join(out)
body = """#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#define FD_N %d
static const char *fd_name[] = {%s};
static unsigned long fd_calls[FD_N], fd_none[FD_N], fd_again[FD_N], fd_inner;
static struct { void *b, *n; int site; } fd_seen[1 << 20];
static void fd_say(void) { for (int i = 0; i < FD_N; i++) if (fd_calls[i]) fprintf(stderr, "site %%lu calls, %%lu none, %%lu asked before: %%d %%s\\n", fd_calls[i], fd_none[i], fd_again[i], i, fd_name[i]); fprintf(stderr, "all entries of found %%lu\\n", fd_inner); }
static void fd_note(int site, void *b, void *n, void *answer) { static int set; if (!set) { set = 1; atexit(fd_say); }
    fd_calls[site]++; if (!answer) fd_none[site]++; size_t h = (((uintptr_t) b >> 3) * 31 ^ ((uintptr_t) n >> 3) ^ site) & ((1 << 20) - 1);
    if (fd_seen[h].b == b && fd_seen[h].n == n && fd_seen[h].site == site) fd_again[site]++; else { fd_seen[h].b = b; fd_seen[h].n = n; fd_seen[h].site = site; } }
""" % (len(names), ", ".join('"%s"' % n for n in names))
# the wrapper stands after the prototype of the function it calls
proto = re.search(r"^static [^\n]*\b%s\([^\n]*\);\n" % fn, s, re.M)
args = d[2]
given = ", ".join(a.split()[-1].lstrip("*") for a in args.split(","))
wrap = "static %sfd_call(int fd_site, %s) { %sfd_answer = %s(%s); fd_note(fd_site, (void *) %s, (void *) %s, (void *) fd_answer); return fd_answer; }\n" % (d[1], args, d[1], fn, given, given.split(", ")[1], given.split(", ")[2])
s = s[:proto.end()] + wrap + s[proto.end():]
m = re.search(r"^static [^\n;]*?\b%s\([^\n]*\)\n\{\n" % fn, s, re.M)
s = s[:m.end()] + "    fd_inner++;\n" + s[m.end():]
open(sys.argv[2], "w").write(body + s)
