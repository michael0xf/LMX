#!/usr/bin/env python3
# quarantine_pages.py SRC DST (helper, 29 December 2026): the second part of the quarantine, applied to the output of quarantine.py. The pages of a chunk
# of 65536 bytes and more do not go through free: Platform\pages_address_bytes\give calls munmap, and the next mmap gets the same address at once. The control
# of S1 at 48df83fd7 (29 December) showed the first part did not catch the read: the given-back pages were never closed. Here: the call of munmap becomes
# quarantine_munmap_. With LMX_QUARANTINE=1 the pages are first given their contents back (madvise DONTNEED) and then closed (mprotect PROT_NONE): the
# address is never given to anybody again, and a read or a write falls at once. Without the switch it is munmap, as before. The give of a chunk's bytes
# (chunk_bytes_capacity\give) fills the bytes with 0xAA before they are given back, with LMX_POISON_CHAIN=1 (read once, at the first call). Both switches are
# read once. Lines at column 0 are not touched.
import re
import sys

src, dst = sys.argv[1], sys.argv[2]
lines = open(src, encoding='utf-8', errors='replace').read().split('\n')

GIVE = re.compile(r'^static int (l_Arena_chunk_bytes_capacity_give_[0-9a-f]+)\(unsigned char \* bytes, size_t capacity\)$')
gives = [i for i, ln in enumerate(lines) if GIVE.match(ln)]
if len(gives) != 1:
    sys.exit('quarantine_pages.py: definitions of the chunk-bytes give: %d (one needed)' % len(gives))
gi = gives[0]
if lines[gi + 1].strip() != '{':
    sys.exit('quarantine_pages.py: the give has no opening brace on the next line')

BYTES_ALLOC = 'static void * quarantine_bytes_allocate_(size_t bytes)'
anchor = [i for i, ln in enumerate(lines) if ln == BYTES_ALLOC]
if len(anchor) != 1:
    sys.exit('quarantine_pages.py: the anchor %r: %d (quarantine.py must run first)' % (BYTES_ALLOC, len(anchor)))

n_munmap = 0
work = []
for i, ln in enumerate(lines):
    if ln[:1] in (' ', '\t') and 'munmap(' in ln and 'munmap(p, m)' not in ln:
        n_munmap += ln.count('munmap(')
        ln = ln.replace('munmap(', 'quarantine_munmap_(')
    work.append(ln)
if n_munmap != 1:
    sys.exit('quarantine_pages.py: munmap calls: %d (one needed)' % n_munmap)

HELPERS = [
    '/* quarantine, pages: the switch LMX_POISON_CHAIN (read once) and the given-back pages (munmap replaced under LMX_QUARANTINE=1) */',
    'static int quarantine_poison_on_done_p_ = 0;',
    'static int quarantine_poison_on_value_p_ = 0;',
    'static int quarantine_poison_on_p_(void)',
    '{',
    '    if (quarantine_poison_on_done_p_ == 0) {',
    '        const char * e = getenv("LMX_POISON_CHAIN");',
    '        quarantine_poison_on_value_p_ = (e != 0 && e[0] == \'1\');',
    '        quarantine_poison_on_done_p_ = 1;',
    '    }',
    '    return quarantine_poison_on_value_p_;',
    '}',
    'static void quarantine_poison_(unsigned char * p, size_t n)',
    '{',
    '    if (p != 0 && n != 0 && quarantine_poison_on_p_() != 0) {',
    '        memset(p, 0xAA, n);',
    '    }',
    '}',
    'static int quarantine_munmap_(void * address, size_t length)',
    '{',
    '    if (quarantine_on_() != 0) {',
    '        madvise(address, length, MADV_DONTNEED);',
    '        return mprotect(address, length, PROT_NONE);',
    '    }',
    '    return munmap(address, length);',
    '}',
]

out = []
for i, ln in enumerate(work):
    if i == anchor[0]:
        out.extend(HELPERS)
    out.append(ln)
    if i == gi + 1:
        out.append('    quarantine_poison_(bytes, capacity);')
open(dst, 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
print('quarantine_pages.py: munmap replaced %d; poison at the give %s (line %d); helpers before line %d'
      % (n_munmap, lines[gi].strip()[:60], gi + 1, anchor[0] + 1))
