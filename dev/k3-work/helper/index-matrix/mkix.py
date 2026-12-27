#!/usr/bin/env python3
"""mkix.py OUTDIR (helper, 27 December 2026): the first batch of the index matrix for p[i] through a pointer (opus's request).

Batch 1: holder local, pointer `p :@` (bare void pointer), target `[6]int` held by it, the six acts and the four indices.
Rule (opus, 27 December): for an Array behind a bare `@`, the element of the Array's own TYPE would be right in 228; today a refusal at
translation or a stop by words is right; a value, a fall without words or C that does not build is WRONG.

Writes OUTDIR/<name>.lm2 for each program and OUTDIR/table.tsv (acceptance rows: name, file, entry, expected, note). The expected exit is 0 for
every row: a program that runs and returns 0 has done what its program says; the verdict per row is read afterwards from the acceptance classes
(refused by the tool, stopped by words, ran with another exit) against the rule above."""
import os
import sys

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

TARGET = {
    'int6': ('values :[6]int [10 20 30 40 50 60]', '@values', 'int'),
}
POINTER = {
    'bare': ('p :@ @values', 'holder local, the bare void pointer'),
}
ACTS = {
    'read': ('got :int p[{i}]\n        if: got != 0\n            return: 1', 'read p[i]'),
    'beyond': ('got :int p[{i}]\\x\n        if: got != 0\n            return: 1', 'read a step beyond p[i]: field x'),
    'write_int': ('p[{i}] := 7', 'write the int 7'),
    'write_double': ('p[{i}] := 2.5', 'write the double 2.5'),
    'write_address': ('p[{i}] := @values', 'write an address'),
    'write_text': ('p[{i}] := "xy"', 'write a text'),
}
INDEX = {
    'zero': '0',
    'last': '5',
    'length': '6',
    'minus1': '-1',
}


def program(pointer, target, act, index):
    decl, init = TARGET[target][0], None
    ptr_line = POINTER[pointer][0]
    act_text = ACTS[act][0].format(i=INDEX[index])
    return ('Probe:\n'
            '    return: int\n'
            '    run:\n'
            f'        {decl}\n'
            f'        {ptr_line}\n'
            f'        {act_text}\n'
            '        return: 0\n')


rows = []
for pointer in POINTER:
    for target in TARGET:
        for act in ACTS:
            for index in INDEX:
                name = f'ix_{pointer}_{target}_{act}_{index}'
                with open(os.path.join(OUT, name + '.lm2'), 'w', encoding='utf-8', newline='\n') as f:
                    f.write(program(pointer, target, act, index))
                note = f'{POINTER[pointer][1]}; {target}; {ACTS[act][1]}; index {INDEX[index]}'
                rows.append((name, name + '.lm2', 'Probe\\run', '0', note))
with open(os.path.join(OUT, 'table.tsv'), 'w', encoding='utf-8', newline='\n') as f:
    for r in rows:
        f.write('\t'.join(r) + '\n')
print(f'{len(rows)} programs and rows written to {OUT}')
