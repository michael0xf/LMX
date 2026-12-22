"""Find who writes into the canonical arena: in a copy of the generated C of the case parser_parallel, the bytes of the canonical arena are kept when the case has
summed them, and compared at the entry of every function; the first difference prints the chunk, the offset, the bytes and the last functions entered
(usage: canon_trace.py IN OUT)."""
import io
import re
import sys

src = io.open(sys.argv[1], encoding='utf-8', newline='').read()
definition = re.compile(r'\n((?:static )?[A-Za-z_][^\n;{}=]*?\b([A-Za-z_]\w*)\([^\n;{}]*\))\n\{\n')
first = definition.search(src)

watch = '''
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static KernelArena * fifth_watched;
static struct { KernelChunk * chunk; size_t used; unsigned char * copy; } fifth_shot[4096];
static size_t fifth_shots;
static const char * fifth_ring[24];
static size_t fifth_at;
static void fifth_arm(KernelArena * arena)
{
    int pass;
    fifth_shots = 0;
    for (pass = 0; pass < 2; pass++) {
        KernelChunk * chunk = pass ? arena->eternal_first : arena->first;
        for (; chunk != 0 && fifth_shots < 4096; chunk = chunk->next) {
            fifth_shot[fifth_shots].chunk = chunk;
            fifth_shot[fifth_shots].used = chunk->used;
            fifth_shot[fifth_shots].copy = malloc(chunk->used + 1);
            memcpy(fifth_shot[fifth_shots].copy, chunk->bytes, chunk->used);
            fifth_shots++;
        }
    }
    fifth_watched = arena;
    fprintf(stderr, "watching %p: %zu chunks\\n", (void *)arena, fifth_shots);
}
static void fifth_check(const char * name)
{
    size_t i, at, k;
    fifth_ring[fifth_at++ % 24] = name;
    if (fifth_watched == 0) return;
    for (i = 0; i < fifth_shots; i++) {
        KernelChunk * chunk = fifth_shot[i].chunk;
        if (chunk->used == fifth_shot[i].used && memcmp(fifth_shot[i].copy, chunk->bytes, chunk->used) == 0) continue;
        for (at = 0; at < fifth_shot[i].used && fifth_shot[i].copy[at] == ((unsigned char *)chunk->bytes)[at]; at++) ;
        fprintf(stderr, "chunk %zu used %zu -> %zu, first changed byte at %zu (%p)\\n", i, fifth_shot[i].used, (size_t)chunk->used, at, (void *)((unsigned char *)chunk->bytes + at));
        for (k = at & ~(size_t)7; k < (at & ~(size_t)7) + 16 && k < chunk->used; k += 8) {
            unsigned long long was = 0, now = 0;
            if (k < fifth_shot[i].used) memcpy(&was, fifth_shot[i].copy + k, 8);
            memcpy(&now, (unsigned char *)chunk->bytes + k, 8);
            fprintf(stderr, "  at %zu: %llx -> %llx\\n", k, was, now);
        }
        fprintf(stderr, "seen on entry to %s; before it, newest first:\\n", name);
        for (k = 2; k <= 24 && k <= fifth_at; k++) fprintf(stderr, "  %s\\n", fifth_ring[(fifth_at - k) % 24]);
        fifth_watched = 0;
        return;
    }
}
'''


def entry(match):
    name = match.group(2)
    return '\n%s\n{\n    fifth_check("%s");\n' % (match.group(1), name)


head, tail = src[:first.start()], src[first.start():]
tail = definition.sub(entry, tail)
src = head + watch + tail
arm = re.search(r'\n(\s*)[^\n]*\bbefore = l_ParserParallel_arena_to_ulonglong_checks_\w+\(canonical\);\n', src)
src = src[:arm.end()] + arm.group(1) + 'fifth_arm(canonical);\n' + src[arm.end():]
# a real call stack at every allocation in the watched arena (tcc -bt)
alloc = re.search(r'\n(?:static )?[^\n;{}=]*\bl_Arena_arena_count_alignment_allocate_\w+\(KernelArena \* (\w+),[^\n;{}]*\)\n\{\n', src)
src = src[:alloc.end()] + '    if (%s == fifth_watched && fifth_watched) tcc_backtrace("an allocation in the canonical arena");\n' % alloc.group(1) + src[alloc.end():]
src = src.replace('static KernelArena * fifth_watched;\n', 'static KernelArena * fifth_watched;\nint tcc_backtrace(const char * fmt, ...);\n', 1)
io.open(sys.argv[2], 'w', encoding='utf-8', newline='').write(src)
print('ok')
