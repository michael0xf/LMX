#!/usr/bin/env python3
# give_log.py SRC DST (helper, 29 December 2026; sonnet's check, 29 December: print the range of every chunk the builder gives back, then see whether the
# printed number of a stale read (or that number minus 1) lies in one of them). At the start of the chunk give (chunk_bytes_capacity\give, both paths: the
# small one by free, the large one by munmap) one line goes to stderr: GIVE <address> <capacity>. Nothing else changes in the C.
import re
import sys

src, dst = sys.argv[1], sys.argv[2]
lines = open(src, encoding='utf-8', errors='replace').read().split('\n')
GIVE_RE = re.compile(r'^static int (l_Arena_chunk_bytes_capacity_give_[0-9a-f]+)\(unsigned char \* bytes, size_t capacity\)$')
gs = [i for i, ln in enumerate(lines) if GIVE_RE.match(ln)]
if len(gs) != 1 or lines[gs[0] + 1].strip() != '{':
    raise SystemExit('give_log.py: the chunk give definition is not found once, or no brace after it')
out = []
for i, ln in enumerate(lines):
    out.append(ln)
    if i == gs[0] + 1:
        out.append('    fprintf(stderr, "GIVE %llu %llu\\n", (unsigned long long) (uintptr_t) bytes, (unsigned long long) capacity);')
open(dst, 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
print('give_log.py: GIVE line after line %d' % (gs[0] + 2))
