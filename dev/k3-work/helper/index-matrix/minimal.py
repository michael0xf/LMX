#!/usr/bin/env python3
"""minimal.py OUTDIR (helper, 27 December 2026): the minimal reproductions of the WRONG rows of the second party of the index matrix (opus wants
each as a program of ten lines or fewer), one per family, with the expectation of each (REFUSE or VALUE) and a table of acceptance rows.

Families: (1) C that does not build: a double written into an lmx pointer over an Array of int; (2) a number written into a Structure's entry
through an lmx pointer, silently accepted; (3) an address written over an Array of double through lmx, silently accepted; (4) a text written at -1
over chars through lmx, silently accepted; (5) an int written over a 2-D Array through lmx, silently accepted; (6) a text written into an
Array of lmx behind a bare `@` input, silently accepted; (7) a text written over ints at -1 through lmx, silently accepted; (8) an int written
into an Array of lmx through lmx, silently accepted; (9) an address written into a 2-D Array's element through lmx, silently accepted; (10) a
text written into a Model entry through an @Model input, silently accepted; (11) a step beyond a scalar through a bare `@` input, a fall without
words (139); (12) an address written through an lmx input that holds null, a fall without words (139)."""
import os
import sys

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

PROGRAMS = {
    'min_f01_lmx_double_over_ints': ('REFUSE', '''Probe:
    return: int
    run:
        values :[3]int [10 20 30]
        p :lmx @values
        p[2] := 2.5
        return: 0
'''),
    'min_f02_lmx_int_into_entry': ('REFUSE', '''Probe:
    Nested:
        head :int 4
        Inner:
            x :int 5
    return: int
    run:
        p :lmx @Nested
        p[0] := 7
        return: 0
'''),
    'min_f03_lmx_address_over_doubles': ('REFUSE', '''Probe:
    return: int
    run:
        values :[4]double [1.5 2.5 3.5 4.5]
        n :int 9
        p :lmx @values
        p[3] := @n
        return: 0
'''),
    'min_f04_lmx_text_over_chars_minus1': ('REFUSE', '''Probe:
    return: int
    run:
        values :[4]char "abcd"
        p :lmx @values
        p[-1] := "xy"
        return: 0
'''),
    'min_f05_lmx_int_over_grid_last': ('REFUSE', '''Probe:
    return: int
    run:
        values :[2][3]int [[1 2 3] [4 5 6]]
        p :lmx @values
        p[1] := 7
        return: 0
'''),
    'min_f06_at_input_text_over_links': ('REFUSE', '''Probe:
    check:
        p :@
        return: int
        run:
            p[0] := "xy"
            return: 0
    return: int
    run:
        values :[3]lmx [0 0 0]
        return: Probe\\check\\run(@values)
'''),
    'min_f07_lmx_text_over_ints_minus1': ('REFUSE', '''Probe:
    return: int
    run:
        values :[6]int [10 20 30 40 50 60]
        p :lmx @values
        p[-1] := "xy"
        return: 0
'''),
    'min_f08_lmx_int_over_links': ('REFUSE', '''Probe:
    return: int
    run:
        values :[3]lmx [0 0 0]
        p :lmx @values
        p[0] := 7
        return: 0
'''),
    'min_f09_lmx_address_over_grid': ('REFUSE', '''Probe:
    return: int
    run:
        values :[2][3]int [[1 2 3] [4 5 6]]
        n :int 9
        p :lmx @values
        p[0] := @n
        return: 0
'''),
    'min_f10_atmodel_input_text_into_model': ('REFUSE', '''Probe:
    Model:
        a :int 1
        b :int 2
        c :int 3
    check:
        p :@Model
        return: int
        run:
            p[0] := "xy"
            return: 0
    return: int
    run:
        return: Probe\\check\\run(@Model)
'''),
    'min_f11_at_input_beyond_scalar': ('REFUSE', '''Probe:
    check:
        p :@
        return: int
        run:
            got :int p[0]\\a
            return: 0
    return: int
    run:
        n :int 9
        return: Probe\\check\\run(@n)
'''),
    'min_f12_lmx_input_null_address': ('REFUSE', '''Probe:
    check:
        p :lmx
        return: int
        run:
            n :int 9
            p[0] := @n
            return: 0
    return: int
    run:
        return: Probe\\check\\run(0)
'''),
}

rows = []
expects = []
for name, (expected, text) in PROGRAMS.items():
    with open(os.path.join(OUT, name + '.lm2'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)
    rows.append((name, name + '.lm2', 'Probe\\run', '0', f'minimal reproduction; expected {expected}'))
    expects.append((name, expected))
with open(os.path.join(OUT, 'table.tsv'), 'w', encoding='utf-8', newline='\n') as f:
    for r in rows:
        f.write('\t'.join(r) + '\n')
with open(os.path.join(OUT, 'expect.tsv'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('name\tholder\tpointer\ttarget\tact\tindex\texpected\n')
    for name, expected in expects:
        f.write(f'{name}\t-\t-\t-\t-\t-\t{expected}\n')
print(f'{len(rows)} minimal programs written to {OUT}')
