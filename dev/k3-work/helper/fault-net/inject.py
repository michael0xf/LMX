#!/usr/bin/env python3
# inject.py SRC DST [QUARANTINE_MIN] (helper, 29 December 2026; opus's control of the net, by an injected fault). SRC is the tool's C after quarantine.py and
# quarantine_pages.py. At the start of main a stale pointer is kept into a small chunk (4096 bytes, given back by free) and into a large one (131072 bytes,
# given back by munmap, through the chunk give of the kernel); each chunk is given back, taken again, written by its new owner, and then the stale pointers
# are read. The two reads are printed on stderr. With LMX_INJECT_ONLY=1 the program ends right after them (no translation runs). With QUARANTINE_MIN the
# threshold of the quarantine table is set (the small-chunk test uses 4096: then every chunk of a page and more lives in a mapping of its own).
import re
import sys

src, dst = sys.argv[1], sys.argv[2]
qmin = sys.argv[3] if len(sys.argv) > 3 else None
lines = open(src, encoding='utf-8', errors='replace').read().split('\n')

TAKE_RE = re.compile(r'^static unsigned char \* (l_Arena_chunk_bytes_take_[0-9a-f]+)\(size_t capacity\)$')
GIVE_RE = re.compile(r'^static int (l_Arena_chunk_bytes_capacity_give_[0-9a-f]+)\(unsigned char \* bytes, size_t capacity\)$')
takes = [m.group(1) for ln in lines for m in [TAKE_RE.match(ln)] if m]
gives = [m.group(1) for ln in lines for m in [GIVE_RE.match(ln)] if m]
if len(takes) != 1 or len(gives) != 1:
    sys.exit('inject.py: definitions take %d, give %d (one each needed)' % (len(takes), len(gives)))
TAKE, GIVE = takes[0], gives[0]

mains = [i for i, ln in enumerate(lines) if ln == 'int main(int argc, char ** argv)']
if len(mains) != 1 or lines[mains[0] + 1].strip() != '{':
    sys.exit('inject.py: main definition not found once, or no brace after it')
mi = mains[0]

INJECT = [
    '    /* injected fault (helper, 29 December 2026): a stale pointer kept into a small chunk and into a large one, each given back, taken again and */',
    '    /* written by its new owner; then both stale pointers are read. LMX_INJECT_ONLY=1 ends the program after the reads. */',
    '    {',
    '        unsigned char * inj_small_a = ' + TAKE + '(4096U);',
    '        unsigned char * inj_large_a = ' + TAKE + '(131072U);',
    '        volatile unsigned char * inj_stale_small = inj_small_a;',
    '        volatile unsigned char * inj_stale_large = inj_large_a;',
    '        unsigned char * inj_small_b;',
    '        unsigned char * inj_large_b;',
    '        inj_small_a[0] = 1;',
    '        inj_large_a[0] = 1;',
    '        ' + GIVE + '(inj_small_a, 4096U);',
    '        ' + GIVE + '(inj_large_a, 131072U);',
    '        inj_small_b = ' + TAKE + '(4096U);',
    '        inj_large_b = ' + TAKE + '(131072U);',
    '        inj_small_b[0] = 2;',
    '        inj_large_b[0] = 2;',
    '        fprintf(stderr, "INJECT small stale read: %d\\n", (int) inj_stale_small[0]);',
    '        fflush(stderr);',
    '        fprintf(stderr, "INJECT large stale read: %d\\n", (int) inj_stale_large[0]);',
    '        fflush(stderr);',
    '        if (getenv("LMX_INJECT_ONLY") != 0) {',
    '            return 0;',
    '        }',
    '    }',
]

out = []
for i, ln in enumerate(lines):
    if qmin is not None and ln == '#define QUARANTINE_MIN_ 65536U':
        ln = '#define QUARANTINE_MIN_ ' + qmin + 'U'
    out.append(ln)
    if i == mi + 1:
        out.extend(INJECT)
if qmin is not None and sum(1 for ln in out if ln == '#define QUARANTINE_MIN_ ' + qmin + 'U') != 1:
    sys.exit('inject.py: the quarantine threshold line not found once (run quarantine.py first)')
open(dst, 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
print('inject.py: take %s, give %s; injected after line %d; threshold %s'
      % (TAKE, GIVE, mi + 2, qmin if qmin is not None else 'unchanged'))
