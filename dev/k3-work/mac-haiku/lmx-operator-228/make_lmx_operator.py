#!/usr/bin/env python3
# make_lmx_operator.py (mac-haiku, 27 December 2026): the programs examples asked for (their request of 27 December 2026): an operator
# over a variable of TYPE lmx under an operator (WALK-NOTES-20261222, section 67). Each program has Probe with run and return: int, and
# its end: line names Probe. It writes programs/, twins/ (the program without its end: line) and EXPECTED.tsv beside them.
# The Structures carry names that no test file of the kernel copies declares: Lo228S (examples' S), Lo228T (T), Lo228Box (Box) and
# Lo228F (the method f). The reason: the case preparation takes in the test files that declare the same root names (the owed run
# showed it for S and Box). The expected values follow the book: an operator follows its template, and an operand is grouped as its
# contents (11.1, line 1956; 6.2.1, line 667), so S is 5 as an operand; the translator refusals keep their book values.
# Run from the repository root:
#   python3 -B dev/k3-work/mac-haiku/lmx-operator-228/make_lmx_operator.py
import pathlib

M = pathlib.Path('dev/k3-work/mac-haiku/lmx-operator-228')
P, TW = M / 'programs', M / 'twins'
P.mkdir(parents=True, exist_ok=True)
TW.mkdir(parents=True, exist_ok=True)

S = 'Lo228S: 2 + 3\n'
T = 'Lo228T: 3 + 4\n'
BOX = 'Lo228Box:\n    a :int 5\n'
F = 'Lo228F:\n    v :lmx\n    return: int\n    f:\n        return: v + 1\n'


def prog(head, body):
    return head + 'Probe:\n    return: int\n    run:\n' + body + 'end: Probe\n'


def lmx(op):
    return f'        x :lmx @Lo228S\n        sum :int {op}\n        return: sum\n'


def bare(op):
    return f'        sum :int {op}\n        return: sum\n'


ITEMS = [
    # the variable of TYPE lmx under the operator: the target S: 2 + 3 (5 as an operand)
    ('lmx_mul2', 'x * 2 with x :lmx @Lo228S', '10', prog(S, lmx('x * 2'))),
    ('lmx_eq5', 'x = 5 with x :lmx @Lo228S', '1', prog(S, lmx('x = 5'))),
    ('lmx_lt7', 'x < 7 with x :lmx @Lo228S', '1', prog(S, lmx('x < 7'))),
    ('lmx_and1', 'x && 1 with x :lmx @Lo228S', '1', prog(S, lmx('x && 1'))),
    ('lmx_neg', '-x with x :lmx @Lo228S', '-5', prog(S, lmx('-x'))),
    # the same operators on the bare Structure: the answers must match the variable's
    ('bare_mul2', 'Lo228S * 2, the bare Structure', '10', prog(S, bare('Lo228S * 2'))),
    ('bare_eq5', 'Lo228S = 5, the bare Structure', '1', prog(S, bare('Lo228S = 5'))),
    ('bare_lt7', 'Lo228S < 7, the bare Structure', '1', prog(S, bare('Lo228S < 7'))),
    ('bare_and1', 'Lo228S && 1, the bare Structure', '1', prog(S, bare('Lo228S && 1'))),
    ('bare_neg', '-Lo228S, the bare Structure', '-5', prog(S, bare('-Lo228S'))),
    # declarations only: the target has no value, so both are refused
    ('box_bare_plus1', 'Lo228Box + 1, the bare Structure with declarations only', 'refusal',
     prog(BOX, bare('Lo228Box + 1'))),
    ('box_lmx_plus1', 'x + 1 with x :lmx @Lo228Box, declarations only', 'refusal',
     prog(BOX, '        x :lmx @Lo228Box\n        sum :int x + 1\n        return: sum\n')),
    # the translator refusals: a reassigned variable, an address taken, an input of TYPE lmx
    ('refuse_reassign', 'x :lmx @Lo228S, then x := @Lo228T (another target), then x + 1', '8',
     prog(S + T, '        x :lmx @Lo228S\n        x := @Lo228T\n        sum :int x + 1\n        return: sum\n')),
    ('refuse_address', 'x :lmx @Lo228S, then p :@@ @x (the address of x is taken), then x + 1', '6',
     prog(S, '        x :lmx @Lo228S\n        p :@@ @x\n        sum :int x + 1\n        return: sum\n')),
    ('refuse_input', 'f with the input v :lmx: return v + 1, called with the address of Lo228S', '6',
     prog(S + F, r'        return: Lo228F\f(@Lo228S)' + '\n')),
]

expected_lines = ['program\texpected']
for name, note, expected, text in ITEMS:
    body = f'# lmx-operator-228; {name}; section 67 (WALK-NOTES-20261222): {note}\n' + text
    (P / f'{name}.lm2').write_text(body, encoding='utf-8', newline='\n')
    twin = '\n'.join(line for line in body.split('\n') if not line.startswith('end: '))
    (TW / f'{name}.lm3').write_text(twin, encoding='utf-8', newline='\n')
    expected_lines.append(f'{name}\t{expected}')
(M / 'EXPECTED.tsv').write_text('\n'.join(expected_lines) + '\n', encoding='utf-8', newline='\n')
print('programs:', len(ITEMS), 'twins:', len(ITEMS))
