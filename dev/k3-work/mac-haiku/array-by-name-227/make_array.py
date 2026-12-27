#!/usr/bin/env python3
# make_array.py (mac-haiku, 27 December 2026): an array field of a Structure read and written by name, mac-opus's list of 27 December,
# item B: the element read o\arr[1], length(o\arr), an element write, a fill with one value, a whole array into the field, and the
# source after such a copy. Place kinds: Z (o :@ 0, then o := @Rec), T (the TYPE written: o :@Rec), I (the input p of a method, given
# @Rec). The book: an Array assignment copies elements into existing storage (LMX_semantics.en.md:1593); an Array of a fixed length
# takes only an Array of the same length (:1996); length(array) is the total element count (:2183); a scalar on an Array applies
# element by element (:742). The expectations are mac-opus's to check against the book.
# It writes programs/, twins/ and EXPECTED.tsv; the `end:` line names the entry (Probe).
# Run from the repository root: python3 -B dev/k3-work/mac-haiku/array-by-name-227/make_array.py
import pathlib

M = pathlib.Path('dev/k3-work/mac-haiku/array-by-name-227')
P, TW = M / 'programs', M / 'twins'
P.mkdir(parents=True, exist_ok=True)
TW.mkdir(parents=True, exist_ok=True)

REC = r'''Rec:
    before :int 5
    arr :[]int [1 2 3]
    after :int 7
'''


def ind(lines, n):
    return ''.join(' ' * n + line + '\n' for line in lines)


def prog(head, run_lines):
    return head + 'Probe:\n    return: int\n    run:\n' + ind(run_lines, 8) + 'end: Probe\n'


def z_prog(op):  # place Z: o :@ 0, then o := @Rec
    return prog(REC, ['o :@ 0', 'o := @Rec'] + op('o'))


def t_prog(op):  # place T: the TYPE written at the place, o :@Rec
    return prog(REC, ['o :@Rec', 'o := @Rec'] + op('o'))


def i_prog(op):  # place I: the input p of a method, given @Rec
    return (REC + 'Get:\n    p :@\n    return: int\n    take:\n' + ind(op('p'), 8)
            + 'Probe:\n    return: int\n    run:\n        return: Get\\take(@Rec)\nend: Probe\n')


def el(P, i):
    return f'(cast: (int) {P}\\arr[{i}])'


# each operation: (the expected answer, its note, the body given the place's name)
OPS = [
    ('read', 2, 'element read o\\arr[1]: 2',
     lambda P: [f'return: (cast: (int) {P}\\arr[1])']),
    ('length', 3, 'length(o\\arr): 3, the total element count',
     lambda P: [f'return: (cast: (int) length({P}\\arr))']),
    ('write_elem', 193, 'element write o\\arr[1] := 9; the elements read back 1, 9, 3: 1 * 100 + 9 * 10 + 3 = 193',
     lambda P: [f'{P}\\arr[1] := 9', 'return: ' + el(P, 0) + ' * 100 + ' + el(P, 1) + ' * 10 + ' + el(P, 2)]),
    ('fill', 27, 'one value fills every element: o\\arr := 9, then 9 + 9 + 9 = 27',
     lambda P: [f'{P}\\arr := 9', 'return: ' + el(P, 0) + ' + ' + el(P, 1) + ' + ' + el(P, 2)]),
    ('whole', 46, 'a whole array into the field: o\\arr := src copies the elements; 4 * 10 + 6 = 46',
     lambda P: ['src :[]int [4 5 6]', f'{P}\\arr := src', 'return: ' + el(P, 0) + ' * 10 + ' + el(P, 2)]),
    ('whole_src', 46, 'the same copy, then an element write into the copy: the source stays 4 and 6: 46',
     lambda P: ['src :[]int [4 5 6]', f'{P}\\arr := src', f'{P}\\arr[0] := 0',
                'return: (cast: (int) src[0]) * 10 + (cast: (int) src[2])']),
]

items = []  # (name, note, expected, text)
for op, exp, note, body in OPS:
    items.append((f'A_{op}_Z', f'place Z (o :@ 0, o := @Rec); {note}', exp, z_prog(body)))
    items.append((f'A_{op}_T', f'place T (o :@Rec); {note}', exp, t_prog(body)))
    items.append((f'A_{op}_I', f'place I (the input p of take, given @Rec); {note}', exp, i_prog(body)))

expected_lines = ['program\texpected']
for name, note, expected, text in items:
    (P / f'{name}.lm2').write_text(f'# {note}\n' + text, encoding='utf-8', newline='\n')
    twin = '\n'.join(line for line in text.split('\n') if not line.startswith('end: '))
    (TW / f'{name}.lm3').write_text(f'# {note}\n' + twin, encoding='utf-8', newline='\n')
    expected_lines.append(f'{name}\t{expected}')
(M / 'EXPECTED.tsv').write_text('\n'.join(expected_lines) + '\n', encoding='utf-8', newline='\n')
print('programs:', len(items), 'twins:', len(items))
