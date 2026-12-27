#!/usr/bin/env python3
# make_held.py (mac-haiku, 27 December 2026): S3-S6 of the step-by-name matrix, for mac-opus's held search. The kind of the place is
# unknown at the translation: `o :@ 0`, then `o := @RecA` and `o := @RecB`, the field n at another slot in RecB (S3 int, S4 pointer).
# S5 and S6 are a loop where the place changes on each step and the read stands in one line: two steps (3 then 5: 35) and four
# steps (3+5+3+5: 16). It writes programs/ and twins/ and adds the expectations to EXPECTED.tsv; the other files stay.
# Run from the repository root: python3 -B dev/k3-work/mac-haiku/step-by-name-227/make_held.py
import pathlib

M = pathlib.Path('dev/k3-work/mac-haiku/step-by-name-227')
P, TW = M / 'programs', M / 'twins'

STRUCT_INT = r'''RecA:
    pad :int 1
    n :int 3
RecB:
    n :int 5
    pad :int 1
'''
STRUCT_PTR = r'''RecA:
    pad :int 1
    n :@ @TgtA
RecB:
    n :@ @TgtB
    pad :int 1
TgtA:
    t :int 3
TgtB:
    t :int 5
'''
UNKNOWN_INT = r'''Probe:
    return: int
    run:
        o :@ 0
        o := @RecA
        first :int o\n
        o := @RecB
        second :int o\n
        return: first * 10 + second
end: Probe
'''
UNKNOWN_PTR = r'''Probe:
    return: int
    run:
        o :@ 0
        o := @RecA
        first :int o\n\t
        o := @RecB
        second :int o\n\t
        return: first * 10 + second
end: Probe
'''
LOOP = r'''Probe:
    return: int
    run:
        o :@ 0
        acc :int 0
        i :int 0
        flip :int 0
        while: i < STEPS
            if: flip = 0
                o := @RecA
            if: flip = 1
                o := @RecB
            acc := ACCUM
            flip := 1 - flip
            i := i + 1
        return: acc
end: Probe
'''
ITEMS = [
    ('S3_int_slots_unknown', 35,
     'the unknown kind: o :@ 0, then o := @RecA and o := @RecB; the field n at another slot in RecB: 35',
     STRUCT_INT + UNKNOWN_INT),
    ('S4_pointer_slots_unknown', 35,
     'the same with a pointer field: RecA.n -> TgtA (3), RecB.n -> TgtB (5) at another slot: 35',
     STRUCT_PTR + UNKNOWN_PTR),
    ('S5_loop_two_steps', 35,
     'a loop of two steps, the place changes on each step, the read in one line: first * 10 + second: 35',
     STRUCT_INT + LOOP.replace('STEPS', '2').replace('ACCUM', r'acc * 10 + o\n')),
    ('S6_loop_four_steps', 16,
     'a loop of four steps, the read in one line: 3 + 5 + 3 + 5 = 16',
     STRUCT_INT + LOOP.replace('STEPS', '4').replace('ACCUM', r'acc + o\n')),
]

expected = []
for name, exp, note, text in ITEMS:
    (P / f'{name}.lm2').write_text(f'# {note}\n' + text, encoding='utf-8', newline='\n')
    twin = '\n'.join(line for line in text.split('\n') if not line.startswith('end: '))
    (TW / f'{name}.lm3').write_text(f'# {note}\n' + twin, encoding='utf-8', newline='\n')
    expected.append(f'{name}\t{exp}')
names = tuple(name for name, *_ in ITEMS)
known = [l for l in (M / 'EXPECTED.tsv').read_text(encoding='utf-8').split('\n') if l and not l.startswith(names)]
(M / 'EXPECTED.tsv').write_text('\n'.join(known + expected) + '\n', encoding='utf-8', newline='\n')
print('written:', ', '.join(names))
