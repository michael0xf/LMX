#!/usr/bin/env python3
"""join_patch.py IN_C OUT_C (helper, 23 December 2026): a COUNTING copy of a product's generated C, for a measurement only.

- ct_enter_calls, ct_entries: counted in `l_Arena_pages_chunk_enter_*` (one page entry for each page from start>>12 up to
  (start+capacity)>>12, inclusive: the loop of the function writes exactly that many entries);
- the splice `l_Ownership_destination_source_to_int_spli_*(destination, source)` becomes a wrapper: one stderr line per call,
  `CT_JOIN <page entries written during the call> <pages_chunk_enter calls during the call> <donor's page count before the call>`,
  where the donor is `source`, and its page count is `source->pages->count`.
The product's behaviour must not change (its output is compared with the plain output).
"""
import sys

GLOBALS = 'static size_t ct_enter_calls = 0, ct_entries = 0;'
ENTER_BODY = ('    ct_enter_calls++; ct_entries += (size_t)(((((uintptr_t)(chunk->bytes)) + chunk->capacity) >> 12U) - '
              '(((uintptr_t)(chunk->bytes)) >> 12U) + 1U);')
SPLICE_PREFIX = 'static int l_Ownership_destination_source_to_int_spli_'
SPLICE_SIG = '(KernelArena * destination, KernelArena * source)'
ENTER_PREFIX = 'static void l_Arena_pages_chunk_enter_'


def fail(message):
    print('join_patch: ' + message, file=sys.stderr)
    sys.exit(1)


def main():
    if len(sys.argv) != 3:
        fail('usage: join_patch.py IN_C OUT_C')
    lines = open(sys.argv[1], encoding='utf-8', errors='replace').read().split('\n')
    enter = [i for i, l in enumerate(lines) if l.startswith(ENTER_PREFIX) and l.rstrip().endswith(')') and not l.rstrip().endswith(';')]
    if len(enter) != 1 or lines[enter[0] + 1].strip() != '{':
        fail('pages_chunk_enter definition not found exactly once')
    splice = [i for i, l in enumerate(lines) if l.startswith(SPLICE_PREFIX) and l.rstrip().endswith(SPLICE_SIG)]
    if len(splice) != 1:
        fail('splice definition found %d times' % len(splice))
    name = lines[splice[0]].split('(')[0].split()[-1]
    body = name + '_body'
    head = 'static int %s%s' % (name, SPLICE_SIG)
    wrapper = [
        'static int %s%s;' % (body, SPLICE_SIG),
        head,
        '{',
        '    size_t ct_e0 = ct_entries, ct_c0 = ct_enter_calls;',
        '    size_t ct_donor_pages = (source && source->pages) ? source->pages->count : 0;',
        '    int ct_r = %s(destination, source);' % body,
        '    fprintf(stderr, "CT_JOIN %zu %zu %zu\\n", ct_entries - ct_e0, ct_enter_calls - ct_c0, ct_donor_pages);',
        '    return ct_r;',
        '}',
        'static int %s%s' % (body, SPLICE_SIG),
    ]
    out = []
    for i, line in enumerate(lines):
        if i == splice[0]:
            out.extend(wrapper)
            continue
        out.append(line)
        if i == enter[0] + 1:
            out.append(ENTER_BODY)
    out.insert(0, GLOBALS)
    out.insert(0, '#include <stdio.h>')
    open(sys.argv[2], 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
    print('join_patch: splice %s, enter body after line %d' % (name, enter[0] + 2))


if __name__ == '__main__':
    main()
