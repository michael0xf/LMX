# every table given out is compared, byte for byte, with one made anew from the language's rows (fable_pc's third condition). IN_C OUT_C
import re, sys
s = open(sys.argv[1]).read()
def find(rx):
    found = re.findall(r"^static ([^\n;=]*?)\b(%s[0-9a-f]{16})\(([^\n]*)\)\n\{\n" % rx, s, re.M)
    assert len(found) == 1, (rx, [f[1] for f in found]); return found[0]
ret, fn, args = find("l_Operations_arena_to_ref_sign_table_")
_, rows, _ = find("l_Operations_arena_signs_count_to_int_all_")
at = re.search(r"^static %s%s\([^\n]*\)\n\{\n" % (re.escape(ret), fn), s, re.M).start()
s = s[:at] + s[at:].replace(fn + "(", fn + "_in(", 1)
end = re.compile(r"^\}\n", re.M).search(s, at).end()
a, c = [x.split()[-1].lstrip("*") for x in args.split(",")]
wrap = """static %s%s(%s) { ExpressionSign *got = %s_in(%s, %s); if (got) { size_t n = 0; if (!v_set) { v_set = 1; atexit(v_say); } v_asks++;
    if (%s(%s, 0, &n) == 0) { ExpressionSign *new_ = calloc(n ? n : 1, sizeof(ExpressionSign)); size_t m = 0; if (%s(%s, new_, &m) || m != *%s || memcmp(new_, got, m * sizeof(ExpressionSign))) v_bad++; free(new_); } else v_bad++; } return got; }
""" % (ret, fn, args, fn, a, c, rows, a, rows, a, c)
s = s[:end] + wrap + s[end:]
head = """#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static unsigned long long v_asks, v_bad; static int v_set;
static void v_say(void) { fprintf(stderr, "verify asks %llu mismatches %llu\\n", v_asks, v_bad); }
"""
open(sys.argv[2], "w").write(head + s)
