#!/usr/bin/env python3
# quarantine.py SRC DST (helper, 29 December 2026; the second version, general over the tree: the names of the allocator and of the free are read from
# their prototypes, not written in). Every allocation of 64 KiB and more by the tool's bytes allocator is an anonymous mapping of whole pages, kept in an
# address table. Every free of the free function whose address is in that table gives the pages back (madvise DONTNEED) and then closes them
# (mprotect PROT_NONE) for the life of the process: a later read or write falls at once, with its address. Any other address goes to the old free.
# Switch: LMX_QUARANTINE=1 at run time; without it every call goes to the old function (the same program, as before the transform).
# Changes: the call sites (indented lines) of the two functions are renamed to the wrappers; the wrappers, their table and the includes go in after the
# prototypes. Lines at column 0 (prototypes, definitions, the native table) are not touched.
import re
import sys

src, dst = sys.argv[1], sys.argv[2]
lines = open(src, encoding='utf-8', errors='replace').read().split('\n')

PROTO_A = re.compile(r'^static void \* (l_Memory_bytes_allocate_[0-9a-f]+)\(size_t [a-z_]+\);$')
PROTO_F = re.compile(r'^static void (l_Memory_address_free_[0-9a-f]+)\(void \* [a-z_]+\);$')

proto_a = [(i, m.group(1)) for i, ln in enumerate(lines) for m in [PROTO_A.match(ln)] if m]
proto_f = [(i, m.group(1)) for i, ln in enumerate(lines) for m in [PROTO_F.match(ln)] if m]
if len(proto_a) != 1 or len(proto_f) != 1:
    sys.exit('quarantine.py: prototypes found: allocator %d, free %d (one each needed)' % (len(proto_a), len(proto_f)))
(ia, A), (jf, F) = proto_a[0], proto_f[0]

CALL_A = A + '('
CALL_F = F + '('
n_a = n_f = 0
out = []
for ln in lines:
    if ln[:1] in (' ', '\t') and (CALL_A in ln or CALL_F in ln):
        if CALL_A in ln:
            n_a += ln.count(CALL_A)
            ln = ln.replace(CALL_A, 'quarantine_bytes_allocate_(')
        if CALL_F in ln:
            n_f += ln.count(CALL_F)
            ln = ln.replace(CALL_F, 'quarantine_address_free_(')
    out.append(ln)
if n_a == 0 or n_f == 0:
    sys.exit('quarantine.py: call sites renamed: allocator %d, free %d (both needed)' % (n_a, n_f))

# the file-scope declarations before the first use: after the last #include of the top of the file
top_inc = max(i for i, ln in enumerate(out[:200]) if ln.startswith('#include'))
FORWARD = [
    '#include <sys/mman.h>',
    '#include <unistd.h>',
    'static void * quarantine_bytes_allocate_(size_t bytes);',
    'static void quarantine_address_free_(void * address);',
]

HELPERS = [
    '/* quarantine: the table of the 64 KiB and larger allocations (address -> pages); the switch LMX_QUARANTINE=1 */',
    '#define QUARANTINE_SLOTS_ 262144U',
    '#define QUARANTINE_MIN_ 65536U',
    'struct QuarantineSlot_ { uintptr_t key; size_t n; };',
    'static struct QuarantineSlot_ quarantine_slots_[QUARANTINE_SLOTS_];',
    'static int quarantine_on_done_ = 0;',
    'static int quarantine_on_value_ = 0;',
    'static int quarantine_on_(void)',
    '{',
    '    if (quarantine_on_done_ == 0) {',
    '        const char * e = getenv("LMX_QUARANTINE");',
    '        quarantine_on_value_ = (e != 0 && e[0] == \'1\');',
    '        quarantine_on_done_ = 1;',
    '    }',
    '    return quarantine_on_value_;',
    '}',
    'static size_t quarantine_pages_(size_t n)',
    '{',
    '    size_t page = (size_t)sysconf(_SC_PAGESIZE);',
    '    return (n + page - 1) / page * page;',
    '}',
    'static size_t quarantine_slot_(uintptr_t key, int insert)',
    '{',
    '    size_t i = (size_t)((key * 11400714819323198485ULL) >> 46) & (QUARANTINE_SLOTS_ - 1);',
    '    size_t tries = 0;',
    '    while (tries < QUARANTINE_SLOTS_) {',
    '        if (quarantine_slots_[i].key == key) {',
    '            return i;',
    '        }',
    '        if (quarantine_slots_[i].key == 0) {',
    '            return insert ? i : QUARANTINE_SLOTS_;',
    '        }',
    '        i = (i + 1) & (QUARANTINE_SLOTS_ - 1);',
    '        tries = tries + 1;',
    '    }',
    '    return QUARANTINE_SLOTS_;',
    '}',
    'static void * quarantine_bytes_allocate_(size_t bytes)',
    '{',
    '    size_t m;',
    '    size_t s;',
    '    void * p;',
    '    if (quarantine_on_() == 0 || bytes < QUARANTINE_MIN_) {',
    '        return ' + A + '(bytes);',
    '    }',
    '    m = quarantine_pages_(bytes);',
    '    p = mmap(0, m, PROT_READ | PROT_WRITE, MAP_PRIVATE | MAP_ANONYMOUS, -1, 0);',
    '    if (p == MAP_FAILED) {',
    '        return 0;',
    '    }',
    '    s = quarantine_slot_((uintptr_t)p, 1);',
    '    if (s == QUARANTINE_SLOTS_) {',
    '        munmap(p, m);',
    '        return ' + A + '(bytes);',
    '    }',
    '    quarantine_slots_[s].key = (uintptr_t)p;',
    '    quarantine_slots_[s].n = m;',
    '    return p;',
    '}',
    'static void quarantine_address_free_(void * address)',
    '{',
    '    size_t s;',
    '    if (address == 0) {',
    '        return;',
    '    }',
    '    if (quarantine_on_() != 0) {',
    '        s = quarantine_slot_((uintptr_t)address, 0);',
    '        if (s != QUARANTINE_SLOTS_) {',
    '            madvise(address, quarantine_slots_[s].n, MADV_DONTNEED);',
    '            mprotect(address, quarantine_slots_[s].n, PROT_NONE);',
    '            return;',
    '        }',
    '    }',
    '    ' + F + '(address);',
    '}',
]

# the helpers after the later of the two prototypes (both originals are declared above them)
after = max(ia, jf)
final = []
for i, ln in enumerate(out):
    if i == top_inc + 1:
        final.extend(FORWARD)
    final.append(ln)
    if i == after:
        final.extend(HELPERS)
open(dst, 'w', encoding='utf-8', newline='\n').write('\n'.join(final))
print('quarantine.py: allocator %s: %d call sites; free %s: %d call sites; helpers after line %d; forward declarations after line %d'
      % (A, n_a, F, n_f, after + 1, top_inc + 1))
