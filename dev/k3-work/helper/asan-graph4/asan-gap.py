#!/usr/bin/env python3
# asan-gap.py SRC DST (helper, 29 December 2026; opus's method, third version: the first pass gave false reports, see the notes).
# In the generated C of an ASan product:
#  - owner_behind asks count + 16 and poisons a 16-byte gap after each record AND its behind bytes (gap at count + behind: the caller
#    fills the behind bytes right after count, see Records_arena_description_parent_count_c; a gap at count put the first report on them);
#  - gap_wrap_ first unpoisons the span handed out now (count + 16 + behind, reserved in one step by the tail fit): a chunk that a rewind keeps
#    (used = 0) keeps the poison of its old gaps, and a new record must not stand under it. Nothing else is unpoisoned on allocation;
#  - the whole chunk is unpoisoned only where a chunk is freed (chunk release, rewind), before the free and before LMX_POISON_FREED's memset;
#  - PROBE: at the first stale hit (a poisoned byte inside the span handed out now) one line goes to stderr: the first poisoned byte, the record,
#    the span, the chunk, its used before and after, and whether the chunk had been rewound (a rewind note at each reset). Once per run; the run goes on;
#  - LMX_GAP_CONTROL=1 at generation: the allocate caller writes one byte at count (one past the record): ASan MUST report it (the control).
# A missing function, or a line that is not found once, stops the run with exit 2.
import os
import sys

src, dst = sys.argv[1], sys.argv[2]
CONTROL = os.environ.get('LMX_GAP_CONTROL') == '1'
lines = open(src, encoding='utf-8', errors='replace').read().split('\n')

OWNER = 'static unsigned char * l_Arena_arena_count_alignment_owner_behind_30e9a3f1a67d59c1('
ALLOCATE = 'static unsigned char * l_Arena_arena_count_alignment_allocate_a484f9774cd0b134('
TAIL = 'static unsigned char * l_Arena_arena_count_alignment_owner_behind_56729777cb2dc463('
CHUNK_REL = 'static void l_Arena_chunk_release_151e0c5ce5b3303c('
REWIND = 'static int l_Arena_arena_rewind_47da7eec930de2b6('
ALLOC_CALL = 'return l_Arena_arena_count_alignment_owner_behind_30e9a3f1a67d59c1(arena, count, alignment, 0, 0U);'
TAIL_SET = '(chunk->used) = (((from + padding) + lm_count[0]) + lm_behind[0]);'

GAP_WRAP = [
    'static unsigned char * gap_wrap_(unsigned char * record, size_t at, size_t span)',
    '{',
    '    if (record != 0) {',
    '        __asan_unpoison_memory_region(record, span);',
    '        __asan_poison_memory_region(record + at, 16U);',
    '    }',
    '    return record;',
    '}',
]

PROBE = [
    'static int probe_done_ = 0;',
    'static void * probe_rewound_[4096];',
    'static size_t probe_rewound_n_ = 0;',
    'static void probe_rewound_note_(KernelChunk * chunk)',
    '{',
    '    if (probe_rewound_n_ < 4096) {',
    '        probe_rewound_[probe_rewound_n_] = (void *)chunk;',
    '        probe_rewound_n_ = probe_rewound_n_ + 1;',
    '    }',
    '}',
    'static int probe_was_rewound_(KernelChunk * chunk)',
    '{',
    '    size_t i = 0;',
    '    while (i < probe_rewound_n_) {',
    '        if (probe_rewound_[i] == (void *)chunk) {',
    '            return 1;',
    '        }',
    '        i = i + 1;',
    '    }',
    '    return 0;',
    '}',
    'static void probe_check_(KernelChunk * chunk, unsigned char * record, size_t span, size_t before, size_t after)',
    '{',
    '    void * hit;',
    '    if (probe_done_ != 0) {',
    '        return;',
    '    }',
    '    hit = __asan_region_is_poisoned(record, span);',
    '    if (hit == 0) {',
    '        return;',
    '    }',
    '    probe_done_ = 1;',
    '    fprintf(stderr, "PROBE once: stale gap poison inside a span handed out now: first poisoned byte %p, record %p, span %zu, chunk %p, used before %zu, used after %zu, chunk rewound before: %d\\n", hit, (void *)record, span, (void *)chunk, before, after, probe_was_rewound_(chunk));',
    '}',
]

before = {}
after = {}
repl = {}


def indent_of(ln):
    return ln[:len(ln) - len(ln.lstrip())]


def find_def(prefix):
    hits = [i for i, ln in enumerate(lines) if ln.startswith(prefix) and not ln.rstrip().endswith(';')]
    if len(hits) != 1:
        sys.exit('asan-gap.py: %d definitions of %s (one needed)' % (len(hits), prefix.split('(')[0]))
    return hits[0]


def end_of(i):
    j = i + 1
    while j < len(lines) and lines[j] != '}':
        j += 1
    if j >= len(lines):
        sys.exit('asan-gap.py: no end of the function at line %d' % (i + 1))
    return j


def only_one(i0, i1, text):
    hits = [k for k in range(i0, i1) if lines[k].strip() == text]
    if len(hits) != 1:
        sys.exit('asan-gap.py: %d lines of %r in a function (one needed)' % (len(hits), text))
    return hits[0]


def add_before(i, items):
    before.setdefault(i, []).extend(items)


def add_after(i, items):
    after.setdefault(i, []).extend(items)


o, a, t = find_def(OWNER), find_def(ALLOCATE), find_def(TAIL)
c, r = find_def(CHUNK_REL), find_def(REWIND)
if lines[o + 1].strip() != '{':
    sys.exit('asan-gap.py: no opening brace after the owner function at line %d' % (o + 1))

# owner: ask count + 16 (the gap is kept in gap_at_), poison the gap after each record handed out
add_after(o + 1, ['    size_t gap_at_ = count + behind;', '    count = count + 16U;'])
returns = 0
for k in range(o + 2, end_of(o)):
    s = lines[k].strip()
    if s.startswith('return ') and s.endswith(';'):
        returns += 1
        repl[k] = indent_of(lines[k]) + 'return gap_wrap_(' + s[len('return '):-1] + ', gap_at_, count + behind);'
if returns == 0:
    sys.exit('asan-gap.py: no return in the owner function')
add_before(o, GAP_WRAP)

# tail fit: the probe, one line before and after the reservation of the record in the chunk
j = only_one(t, end_of(t), TAIL_SET)
add_before(j, [indent_of(lines[j]) + 'size_t probe_used_before_ = (chunk->used);'])
add_after(j, [indent_of(lines[j]) + 'probe_check_(chunk, start + padding, (lm_count[0] + lm_behind[0]), probe_used_before_, (chunk->used));'])

# the account of an owned region keeps the size the caller gave, as the plain product writes it: the gap is not part of the region
# (the copy of an Array takes region bytes / element size; with the gap counted it read 16 bytes into the gap)
k = only_one(t, end_of(t), '(entry->bytes) = lm_count[0];')
repl[k] = indent_of(lines[k]) + '(entry->bytes) = (lm_count[0] - 16U);'

# release and rewind: the whole chunk is unpoisoned only right before it is freed (LMX_POISON_FREED's memset needs it)
k = only_one(r, end_of(r), 'chunk = (arena->first);')
add_after(k, [indent_of(lines[k]) + '__asan_unpoison_memory_region(chunk->bytes, chunk->capacity);'])
k = only_one(c, end_of(c), 'KernelChunk * next_chunk = chunk->next;')
add_after(k, [indent_of(lines[k]) + '__asan_unpoison_memory_region(chunk->bytes, chunk->capacity);'])

# rewind notes: every reset of a chunk's used position inside an arena function
notes = 0
current = None
for i, ln in enumerate(lines):
    if ln == '}':
        current = None
    elif ln.startswith('static ') and '(' in ln and not ln.rstrip().endswith(';'):
        current = ln.split('(')[0].split()[-1]
    elif current is not None and current.startswith('l_Arena_') and ln.strip() == '(chunk->used) = 0U;':
        add_before(i, [indent_of(ln) + 'probe_rewound_note_(chunk);'])
        notes += 1
if notes == 0:
    sys.exit('asan-gap.py: no reset of a chunk used position in the arena')

# the probe's definitions after struct KernelChunk
sk = [i for i, ln in enumerate(lines) if ln == 'struct KernelChunk {']
if len(sk) != 1:
    sys.exit('asan-gap.py: %d struct KernelChunk definitions (one needed)' % len(sk))
e = sk[0] + 1
while e < len(lines) and lines[e].strip() != '};':
    e += 1
if e >= len(lines):
    sys.exit('asan-gap.py: no end of struct KernelChunk')
add_after(e, PROBE)

# control: one byte written one past the record of the allocate caller
if CONTROL:
    k = only_one(a, end_of(a), ALLOC_CALL)
    repl[k] = indent_of(lines[k]) + 'unsigned char * control_record_ = l_Arena_arena_count_alignment_owner_behind_30e9a3f1a67d59c1(arena, count, alignment, 0, 0U);'
    add_after(k, [indent_of(lines[k]) + 'if (control_record_ != 0) {',
                  indent_of(lines[k]) + '    control_record_[count] = 90;',
                  indent_of(lines[k]) + '}',
                  indent_of(lines[k]) + 'return control_record_;'])

out = ['#include <stdio.h>', '#include <sanitizer/asan_interface.h>']
for i, ln in enumerate(lines):
    out.extend(before.get(i, []))
    out.append(repl.get(i, ln))
    out.extend(after.get(i, []))
open(dst, 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
print('asan-gap.py: owner returns gapped %d; rewind notes %d; control %s' % (returns, notes, 'on' if CONTROL else 'off'))
