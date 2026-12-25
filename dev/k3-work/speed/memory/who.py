# who asks for memory, by call site: bytes from the arenas and from the library. who.py IN_C OUT_C
import re, sys
s = open(sys.argv[1]).read()
def one(pat):
    m = re.search(r"\b(l_%s_[0-9a-f]{16})\b" % pat, s)
    return m[1] if m else None
# the callee, and which of its arguments is the count of bytes (with a second factor where there are two)
asks = []
for name, pos in (("Arena_arena_count_alignment_allocate", (1,)), ("Arena_arena_count_alignment_owner_chunk_[a-z_]*", (1,)),
                  ("Memory_count_size_allocate", (0, 1)), ("Memory_bytes_bytes_allocate", (0,)), ("Memory_bytes_allocate", (0,)),
                  ("Walk_address_size_to_ref_wider", (2,))):
    fn = one(name)
    if fn:
        asks.append((fn, pos))
names, cur = [], "?"
lines = s.split("\n")
wrappers = []
for k, (fn, pos) in enumerate(asks):
    m = re.search(r"^static ([^\n;=]*?)\b%s\(([^\n]*)\)\n\{\n" % fn, s, re.M)
    given = [a.split()[-1].lstrip("*") for a in m[2].split(",")]
    size = " * ".join("(unsigned long long) (%s)" % given[p] for p in pos)
    if fn.startswith("l_Arena_"):
        body = "static %swm_%d(int wm_site, %s) { wm_note(wm_site, %s); return %s(%s); }\n" % (m[1], k, m[2], size, fn, ", ".join(given))
    else:
        gone = "wm_drop((void *) %s); " % given[0] if "wider" in fn else ""
        body = "static %swm_%d(int wm_site, %s) { wm_note(wm_site, %s); %s%sr = %s(%s); wm_keep(wm_site, (void *) r, %s); return r; }\n" % (m[1], k, m[2], size, gone, m[1], fn, ", ".join(given), size)
    wrappers.append((fn, body))
out = []
for line in lines:
    head = re.match(r"^static [^;=]*?\bl_([A-Za-z0-9_]+?)_[0-9a-f]{16}\(.*\)$", line)
    if head:
        cur = head[1]
    elif not line.startswith("static"):
        for k, (fn, pos) in enumerate(asks):
            if fn + "(" in line:
                parts = line.split(fn + "(")
                line = parts[0]
                for p in parts[1:]:
                    line += "wm_%d(%d, " % (k, len(names)) + p
                    names.append("%s -> %s" % (cur, fn[2:-17]))
    out.append(line)
s = "\n".join(out)
for fn, w in wrappers:
    proto = re.search(r"^static [^\n]*\b%s\([^\n]*\);\n" % fn, s, re.M)
    s = s[:proto.end()] + w + s[proto.end():]
fr = re.search(r"^static [^\n;=]*?\b(l_Memory_address_free_[0-9a-f]{16})\(([^\n]*)\)\n\{\n", s, re.M)
s = s[:fr.end()] + "    wm_drop((void *) %s);\n" % fr[2].split()[-1].lstrip("*") + s[fr.end():]
head = """static void wm_keep(int site, void *p, unsigned long long size); static void wm_drop(void *p); static void wm_say2(void); static int wm_set2;
#include <stdio.h>
#include <stdlib.h>
static unsigned long long wm_bytes[%d], wm_asks[%d];
static const char *wm_name[] = {%s};
static void wm_say(void) { unsigned long long all = 0; for (int i = 0; i < %d; i++) all += wm_bytes[i]; fprintf(stderr, "all %%llu\\n", all);
    for (int i = 0; i < %d; i++) if (wm_bytes[i] > 2000000) fprintf(stderr, "mem %%llu asks %%llu %%s\\n", wm_bytes[i], wm_asks[i], wm_name[i]); }
static void wm_note(int site, unsigned long long bytes) { static int set; if (!set) { set = 1; atexit(wm_say); } wm_bytes[site] += bytes; wm_asks[site]++; }
""" % (len(names), len(names), ", ".join('"%s"' % n for n in names), len(names), len(names))
tail = """
#define WM_PLACES (1u << 22)
static void *wm_p[WM_PLACES]; static unsigned long long wm_z[WM_PLACES]; static int wm_s[WM_PLACES];
static unsigned long long wm_live[%d], wm_top[%d], wm_now, wm_max, wm_seen;
static unsigned wm_at(void *p) { return (unsigned) ((((unsigned long long) p >> 4) * 0x9E3779B97F4A7C15ULL) >> 42); }
static void wm_drop(void *p) { if (!p) return; unsigned h = wm_at(p); for (unsigned n = 0; n < WM_PLACES && wm_p[h]; n++, h = (h + 1) & (WM_PLACES - 1)) if (wm_p[h] == p && wm_z[h]) { wm_now -= wm_z[h]; wm_live[wm_s[h]] -= wm_z[h]; wm_z[h] = 0; return; } }
static void wm_keep(int site, void *p, unsigned long long size) { if (!wm_set2) { wm_set2 = 1; atexit(wm_say2); } if (!p || !size) return; unsigned h = wm_at(p); unsigned n = 0; for (; n < WM_PLACES && wm_p[h] && wm_p[h] != p; n++, h = (h + 1) & (WM_PLACES - 1)) ; if (n == WM_PLACES) return;
    if (wm_p[h] == p && wm_z[h]) { wm_now -= wm_z[h]; wm_live[wm_s[h]] -= wm_z[h]; } wm_p[h] = p; wm_z[h] = size; wm_s[h] = site; wm_now += size; wm_live[site] += size;
    if (wm_now > wm_max + 4000000) { wm_max = wm_now; for (int i = 0; i < %d; i++) wm_top[i] = wm_live[i]; } }
static void wm_say2(void) { fprintf(stderr, "library-live-max %%llu\\n", wm_max); for (int i = 0; i < %d; i++) if (wm_top[i] > 3000000) fprintf(stderr, "top %%llu %%s\\n", wm_top[i], wm_name[i]); }

""" % ((max(1, len(names)),) * 4)
open(sys.argv[2], "w").write(head + s + tail)
sys.stderr.write("wrapped %s, sites %d\n" % ([a[0][2:-17] for a in asks], len(names)))
