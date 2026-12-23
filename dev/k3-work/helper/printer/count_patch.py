#!/usr/bin/env python3
"""count_patch.py IN_C OUT_C (helper, 23 December 2026): a COUNTING copy of the generated C of a product, for a measurement only.

Adds, in the copy and nothing else:
- a function ct_note_copy(donor): after the call that copies a graph into the donor arena of the service of text
  (`operand = l_GraphTransfer_source_destination_graph_e_...`), it prints one stderr line `CT_COPY <bytes> <chunks>`: the bytes
  of the donor's chunks right after the copy (the donor holds the copied graph and nothing else at that point), and their number;
- a function ct_note_written(): at the start of the body of `ParserService\\arena_structure\\written`, one stderr line `CT_WRITTEN`.
The product's own output must not change: the check of the measurement compares it with the plain product's output.
Exits 1 when an anchor is not found exactly once.
"""
import sys

HELPERS = [
    'static void ct_note_copy(KernelArena *donor) {',
    '    size_t ct_bytes = 0, ct_chunks = 0;',
    '    KernelChunk *ct_c = donor->first;',
    '    while (ct_c) { ct_bytes += ct_c->used; ct_chunks++; ct_c = ct_c->next; }',
    '    fprintf(stderr, "CT_COPY %zu %zu\\n", ct_bytes, ct_chunks);',
    '}',
    'static void ct_note_written(void) { fprintf(stderr, "CT_WRITTEN\\n"); }',
]
COPY_CALL = 'operand = l_GraphTransfer_source_destination_graph_e_'
WRITTEN_DEF = 'static KernelLmx * l_ParserService_arena_structure_written_'


def fail(message):
    print('count_patch: ' + message, file=sys.stderr)
    sys.exit(1)


def main():
    if len(sys.argv) != 3:
        fail('usage: count_patch.py IN_C OUT_C')
    lines = open(sys.argv[1], encoding='utf-8', errors='replace').read().split('\n')
    # 1. the helpers go after the closing line of `struct KernelArena {`
    starts = [i for i, l in enumerate(lines) if l.startswith('struct KernelArena {')]
    if len(starts) != 1:
        fail('struct KernelArena found %d times' % len(starts))
    close = next(i for i in range(starts[0], len(lines)) if lines[i] == '};')
    # 2. the copy call: exactly one line, inside the writing branch
    copies = [i for i, l in enumerate(lines) if COPY_CALL in l and 'donor' in l]
    if len(copies) != 1:
        fail('copy call found %d times' % len(copies))
    # 3. the body of the written function: the definition line (no `;`), then its `{`
    defs = [i for i, l in enumerate(lines) if l.startswith(WRITTEN_DEF) and not l.rstrip().endswith(';')]
    if len(defs) != 1 or lines[defs[0] + 1].strip() != '{':
        fail('written definition not found exactly once with its brace')
    # build the output, inserting from the bottom up so the indices stay valid
    insert_after = {copies[0]: ['    ct_note_copy(donor);'], defs[0] + 1: ['    ct_note_written();']}
    out = []
    for i, line in enumerate(lines):
        out.append(line)
        if i in insert_after:
            out.extend(insert_after[i])
        if i == close:
            out.extend(HELPERS)
    out.insert(0, '#include <stdio.h>')
    open(sys.argv[2], 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
    print('count_patch: copy at line %d, written body at line %d, helpers after line %d' % (copies[0] + 1, defs[0] + 2, close + 1))


if __name__ == '__main__':
    main()
