# trial only: the rows of the name table come from their own chunks, not from between the records of the arena. pool.py IN_C OUT_C
import re, sys
s = open(sys.argv[1]).read()
m = re.search(r"^static KernelLmx \* l_Records_arena_association_row_[0-9a-f]{16}\([^\n]*\)\n\{\n", s, re.M)
end = re.compile(r"^\}\n", re.M).search(s, m.end()).end()
body, n = re.subn(r"l_Arena_arena_count_alignment_allocate_[0-9a-f]{16}\(arena, total, [^\n]*\);\n", "cold_row(total);\n", s[m.start():end])
assert n == 1
top = "static void *cold_row(size_t n) { static __thread unsigned char *at, *lim; n = (n + 15) & ~(size_t) 15; if ((size_t) (lim - at) < n) { at = calloc(1, 1 << 20); lim = at + (1 << 20); } void *p = at; at += n; return p; }\n"
s = s[:m.start()] + top + body + s[end:]
open(sys.argv[2], "w").write("#include <stdlib.h>\n" + s)
