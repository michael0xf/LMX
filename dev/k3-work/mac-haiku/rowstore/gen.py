#!/usr/bin/env python3
# mac-haiku, rowstore (mac-numbers' request, 29 December 2026): the store of a row or a column of an Array, on both roads.
#
# Forms (samples: dev/k3-work/mac-numbers/list-element/probes/k_*.lm2):
#   m[1][0:3] := u          a row slice from a whole Array
#   m[1][:] := u            a whole row
#   m[:][1] := c            a column
#   m[0][1:3] := u[0:2]     a row slice from a slice
#   m[1][:] := 4            a fill of a row (the list's ".:" read as ":=", as in k_fill)
#   m[1][0:3:2] := c        a step
#   wrong count             m[1][0:3] := c with two elements: abort (run time)
#   row outside             m[2][:] := u on [2][3]: abort (run time)
#   [0][3] is [1][0]        a read and a write on [2][3] (book ARRAY_STORAGE :540: both give k = 3)
#
# Expected values: each case returns the value written; abort cases expect "abort" (134). Both roads: the translator (name) and the
# letter road (name_letter, BookDriver, no end:). The letter road's abort is also written "abort" here until the first run says more.
#   python3 gen.py      writes programs/ and ROWS.tsv in this folder; it changes nothing else
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[3]
BLOCK_SRC = ROOT / 'dev/k3-work/mac-haiku/group-literal/programs/literal_merge_char_letter.lm2'
OUT = HERE / 'programs'
HEAD = 'Probe:\n    return: int\n    run:\n        throws: copy(@`=`\\throws)\n'


def probe(lines):
    return HEAD + ''.join('        ' + line + '\n' for line in lines) + 'end: Probe\n'


ROWS = {
    'range_assign': ('31', 'm[1][0:3] := u, then u changes: the row keeps 1 2 3 (31)', probe([
        'u :[3]int [1 2 3]', 'm :[2][3]int', 'm[1][0:3] := u', 'u[0] := 9', 'return: m[1][2] * 10 + m[1][0]'])),
    'row_assign': ('31', 'm[1][:] := u, the whole row, then u changes (31)', probe([
        'u :[3]int [1 2 3]', 'm :[2][3]int', 'm[1][:] := u', 'u[0] := 9', 'return: m[1][2] * 10 + m[1][0]'])),
    'col_assign': ('78', 'm[:][1] := c: column 1 becomes 7 and 8 (78)', probe([
        'c :[2]int [7 8]', 'm :[2][3]int', 'm[:][1] := c', 'return: m[0][1] * 10 + m[1][1]'])),
    'part_assign': ('12', 'm[0][1:3] := u[0:2]: a slice from a slice (12)', probe([
        'u :[3]int [1 2 3]', 'm :[2][3]int', 'm[0][1:3] := u[0:2]', 'return: m[0][1] * 10 + m[0][2]'])),
    'fill_row': ('40', 'm[1][:] := 4 fills the row; m[0][0] stays 0 (40)', probe([
        'm :[2][3]int', 'm[1][:] := 4', 'return: m[1][2] * 10 + m[0][0]'])),
    'step_assign': ('78', 'm[1][0:3:2] := c writes indexes 0 and 2 (78)', probe([
        'c :[2]int [7 8]', 'm :[2][3]int', 'm[1][0:3:2] := c', 'return: m[1][0] * 10 + m[1][2]'])),
    'count_abort': ('abort', 'm[1][0:3] := c with two elements against three: abort at run time', probe([
        'c :[2]int [7 8]', 'm :[2][3]int', 'm[1][0:3] := c', 'return: m[1][0]'])),
    'outside_abort': ('abort', 'm[2][:] := u on [2][3]: row 2 is outside the Array: abort at run time', probe([
        'u :[3]int [1 2 3]', 'm :[2][3]int', 'm[2][:] := u', 'return: m[0][0]'])),
    'chain_read': ('4', 'm[0][3] is the element m[1][0] (book ARRAY_STORAGE :540): 4', probe([
        'm :[2][3]int [[1 2 3] [4 5 6]]', 'return: m[0][3]'])),
    'chain_write': ('9', 'm[0][3] := 9 writes m[1][0] (the same k = 3): 9', probe([
        'm :[2][3]int [[1 2 3] [4 5 6]]', 'm[0][3] := 9', 'return: m[1][0]'])),
}


def letter_of(text):
    block = BLOCK_SRC.read_text(encoding='utf-8')
    block = block[block.index('BookDriver:'):]
    return text.replace('end: Probe\n', '').rstrip('\n') + '\n\n' + block.rstrip('\n') + '\n'


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rows = ['# name\tfile\tentry\texpected\tnote']
    for name, (expected, note, text) in ROWS.items():
        (OUT / f'{name}.lm2').write_text(text, encoding='utf-8')
        (OUT / f'{name}_letter.lm2').write_text(letter_of(text), encoding='utf-8')
        if expected == 'abort':
            exp_t, exp_l = 'abort:134', 'abort'
        else:
            exp_t = exp_l = expected
        rows.append(f'{name}\tprograms/{name}.lm2\tProbe\\run\t{exp_t}\t{note}; the translator road')
        rows.append(f'{name}_letter\tprograms/{name}_letter.lm2\t-\t{exp_l}\t{note}; the letter road (BookDriver)')
    (HERE / 'ROWS.tsv').write_text('\n'.join(rows) + '\n', encoding='utf-8')
    print('written', len(ROWS), 'cases on two roads:', len(rows) - 1, 'rows')


if __name__ == '__main__':
    main()
