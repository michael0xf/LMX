#!/usr/bin/env python3
# mac-haiku, array-init (examples' request, 29 December 2026): the array initializer built from structures, texts only, no runs.
# Expected values are by the book (html/LMX_semantics.en.md 12.1.1 to 12.1.3), blind. Examples decided the structural cases by
# the author's word «a structural element gives its own fields as one group» (they fill a row); examples (29 December): (1 2 3) is a
# row-group like [1 2 3], so the parenthesized case is decided too. A refusal is written as refused:11 on the translator road and 126 on the letter road.
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[3]
BLOCK = ROOT / 'dev/k3-work/mac-haiku/group-literal/programs/literal_merge_char_letter.lm2'
OUT = HERE / 'programs'
ROWS_DATA = ('Row1:\n    x :int 1\n    y :int 2\n    z :int 3\n'
             'Row2:\n    x :int 4\n    y :int 5\n    z :int 6\n')
HOLDER = 'Holder:\n    arr :[3]int [1 2 3]\n'
SUM = ('Sum:\n    x :[2][3]int\n    return: int\n    of:\n        return: x[0][1] * 10 + x[1][2]\n')
VALUE_XS = 'return: xs[0][1] * 10 + xs[1][2]'
VALUE_YS = 'return: ys[0][1][2] * 10 + ys[1][1][0]'
DECIDED = 'decided by examples: a structural element gives its own fields as one group (it fills a row)'

# name, the run lines of Probe (8-space indent), expected (value or refused), note, extra top-level text
CASES = [
    ('xs_semicolon_rows', ['xs :[2][3]int [1 2 3; 4 5 6]', VALUE_XS], '26', 'by 12.1.2: written row boundaries flatten a rectangle', ''),
    ('xs_paren_rows', ['xs :[2][3]int [(1 2 3) (4 5 6)]', VALUE_XS], '26', '(1 2 3) is a row-group like [1 2 3] (examples, 29 December): 26 on both roads', ''),
    ('xs_nested_brackets', ['xs :[2][3]int [[1 2 3] [4 5 6]]', VALUE_XS], '26', 'by 12.1.2 (the nested form of its own examples)', ''),
    ('xs_structs', ['xs :[2][3]int [Row1 Row2]', VALUE_XS], '26', DECIDED, ''),
    ('xs_mixed_structs_flat', ['xs :[2][3]int [Row1; 4 5 6]', VALUE_XS], '26', DECIDED, ''),
    ('xs_flat_six', ['xs :[2][3]int [1 2 3 4 5 6]', VALUE_XS], '26', 'by 12.1.2: six elements fill both rows', ''),
    ('ys_four_structs', ['ys :[2][2][3]int [Row1 Row2 Row2 Row1]', VALUE_YS], '61', DECIDED, ''),
    ('ys_nested_structs', ['ys :[2][2][3]int [[Row1 Row2] [Row2 Row1]]', VALUE_YS], '61', DECIDED, ''),
    ('xs_ragged_rows', ['xs :[2][3]int [[1 2 3] [4 5]]', VALUE_XS], 'refused', 'by 12.1.2: contradictory rows are invalid', ''),
    ('xs_structs_wrong_shape', ['xs :[3][2]int [Row1 Row2]', 'return: 0'], 'refused', 'by 12.1.2: a list must hold exactly the extents', ''),
    ('xs_struct_with_array_field', ['xs :[1][3]int [Holder]', 'return: 0'], 'refused', 'decided by examples: a structure with an array field is a refusal', ''),
    ('xs_assign_structs', ['xs :[2][3]int [1 2 3 4 5 6]', 'xs := [Row1 Row2]', VALUE_XS], '26', DECIDED + '; the assignment compares the TYPEs (12.1.3)', ''),
    ('xs_call_sum', ['return: Sum\\of([Row1 Row2])'], '26', "examples' form: Sum\\of([Row1 Row2]), input [2][3]int, not [6]int; " + DECIDED, SUM),
]


def body_text(lines):
    return ''.join('        ' + line + '\n' for line in lines)


def program(lines, translator, extra):
    head = 'include: "<stddef.h>"\n\n' + ROWS_DATA + HOLDER + extra
    text = head + 'Probe:\n    return: int\n    run:\n' + body_text(lines)
    if translator:
        return text + 'end: Probe\n'
    return text


def block():
    text = BLOCK.read_text(encoding='utf-8')
    return text[text.index('BookDriver:'):].rstrip('\n') + '\n'


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rows = ['# name\tfile\tentry\texpected\tnote']
    for name, lines, expected, note, extra in CASES:
        (OUT / f'{name}.lm2').write_text(program(lines, True, extra), encoding='utf-8')
        (OUT / f'{name}_letter.lm2').write_text(program(lines, False, extra) + '\n' + block(), encoding='utf-8')
        tr = 'refused:11' if expected == 'refused' else expected
        lt = '126' if expected == 'refused' else expected
        rows.append(f'{name}_translator\tprograms/{name}.lm2\tProbe\\run\t{tr}\t{note}')
        rows.append(f'{name}_letter\tprograms/{name}_letter.lm2\t-\t{lt}\t{note}; the letter road')
    (HERE / 'ROWS.tsv').write_text('\n'.join(rows) + '\n', encoding='utf-8')
    print('written', 2 * len(CASES), 'programs,', len(rows) - 1, 'rows')


if __name__ == '__main__':
    main()
