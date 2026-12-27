#!/usr/bin/env python3
# make_programs.py (mac-haiku, 27 December 2026): the step by name through a place whose Structure is known only at run,
# on kernel 227b (mac-opus's bare-local folder is the base). 59 programs with their interpreter twins; the expectations go
# to EXPECTED.tsv. Run from the repository root: python3 -B dev/k3-work/mac-haiku/step-by-name-227/make_programs.py
import pathlib

M = pathlib.Path('dev/k3-work/mac-haiku/step-by-name-227')
P, TW = M / 'programs', M / 'twins'
P.mkdir(parents=True, exist_ok=True)
TW.mkdir(parents=True, exist_ok=True)

TGT = 'Tgt:\n    t :int 37\n'
OTHER = 'Other:\n    t :int 9\n'
ID_GROUP = 'Id:\n    v :int\n    return: int\n    f:\n        return: v\n'

# field kind: (declaration inside Rec, extra Structures for the declaration, read(place), write(place) -> (statements, read after),
#              extra Structures for the write)
KINDS = {
    'int': ('    n :int 37\n', '',
            lambda p: p + '\\n',
            lambda p: ([p + '\\n := 9'], p + '\\n'), ''),
    'char': ('    n :char 37\n', '',
             lambda p: '(cast: (int) ' + p + '\\n)',
             lambda p: ([p + '\\n := 9'], '(cast: (int) ' + p + '\\n)'), ''),
    'double': ('    n :double 37.0\n', '',
               lambda p: '(cast: (int) ' + p + '\\n)',
               lambda p: ([p + '\\n := 9.0'], '(cast: (int) ' + p + '\\n)'), ''),
    'size_t': ('    n :size_t 37\n', '',
               lambda p: '(cast: (int) ' + p + '\\n)',
               lambda p: ([p + '\\n := 9'], '(cast: (int) ' + p + '\\n)'), ''),
    'bigint': ('    n :bigint 37\n', '',
               lambda p: '(cast: (int) ' + p + '\\n)',
               lambda p: ([p + '\\n := 9'], '(cast: (int) ' + p + '\\n)'), ''),
    'pointer': ('    n :@ @Tgt\n', TGT,
                lambda p: p + '\\n\\t',
                lambda p: ([p + '\\n := @Other'], p + '\\n\\t'), OTHER),
    'pointerint': ('    n :@int @Tgt\\t\n', TGT,
                   lambda p: p + '\\n@',
                   lambda p: ([p + '\\n := @Other\\t'], p + '\\n@'), OTHER),
    'inner': ('    inner:\n        n :int 37\n', '',
              lambda p: p + '\\inner\\n',
              lambda p: ([p + '\\inner\\n := 9'], p + '\\inner\\n'), ''),
    'array': ('    n :[]int [37 1 2]\n', '',
              lambda p: p + '\\n[0]',
              lambda p: ([p + '\\n[0] := 9'], p + '\\n[0]'), ''),
}
PLACES = ['L', 'Z', 'I', 'E']


def ind(lines, n):
    return ''.join(' ' * n + line + '\n' for line in lines)


def program(decl, extra, place, body):
    # body(P) gives the lines of the method body (relative indentation), P is the place's name in the text
    head = 'Rec:\n' + decl + extra
    if place == 'L':
        return (head + 'Mk:\n    return: @\n    make:\n        return: @Rec\n'
                + 'Probe:\n    return: int\n    run:\n'
                + ind(['o :@ Mk\\make()'] + body('o'), 8) + 'end: Probe\n')
    if place == 'Z':
        return (head + 'Probe:\n    return: int\n    run:\n'
                + ind(['o :@ 0', 'o := @Rec'] + body('o'), 8) + 'end: Probe\n')
    if place == 'E':
        return (head + 'Probe:\n    return: int\n    run:\n'
                + ind(['a :[]@ [@Rec]'] + body('a[0]'), 8) + 'end: Probe\n')
    # place I: the place is the input p of a method of a group
    return (head + 'Get:\n    p :@\n    return: int\n    take:\n'
            + ind(body('p'), 8)
            + 'Probe:\n    return: int\n    run:\n        return: Get\\take(@Rec)\nend: Probe\n')


items = []
# 1. the read of every kind through every place
for k, (decl, extra, rd, wr, wextra) in KINDS.items():
    for pl in PLACES:
        items.append((f'R_{k}_{pl}',
                      f'read: the field {k} through the place {pl} (L local from a call, Z zero then assigned, I input, E element of []@): 37',
                      37, program(decl, extra, pl, lambda P, rd=rd: ['return: ' + rd(P)])))

# 2. where the read stands (int field, place L)
decl_i, extra_i, rd_i = KINDS['int'][0], '', KINDS['int'][2]
items += [
    ('Q1_declaration', 'the read as the value of a declaration: 37', 37,
     program(decl_i, extra_i, 'L', lambda P: ['x :int ' + rd_i(P), 'return: x'])),
    ('Q2_return', 'the read in return: 37', 37,
     program(decl_i, extra_i, 'L', lambda P: ['return: ' + rd_i(P)])),
    ('Q3_call_argument', 'the read as a call argument, Id\\f(read): 37', 37,
     program(decl_i, ID_GROUP, 'L', lambda P: ['return: Id\\f(' + rd_i(P) + ')'])),
    ('Q4_comparison', 'the read in a comparison: 1 when it equals 37', 1,
     program(decl_i, extra_i, 'L', lambda P: ['return: (cast: (int) (' + rd_i(P) + ' = 37))'])),
    ('Q5_beside_literal', 'the read beside a literal: read + 5 - 5 is 37', 37,
     program(decl_i, extra_i, 'L', lambda P: ['return: ' + rd_i(P) + ' + 5 - 5'])),
    ('Q6_beside_read', 'the read beside another such read: (read) + (read) - 37 is 37', 37,
     program(decl_i, extra_i, 'L', lambda P: ['return: (' + rd_i(P) + ') + (' + rd_i(P) + ') - 37'])),
    ('Q7_index', 'the read as an index: xs[read] with the field 2 gives xs[2] = 30', 30,
     program('    n :int 2\n', extra_i, 'L',
             lambda P: ['xs :[]int [10 20 30 40 50]', 'return: xs[' + rd_i(P) + ']'])),
    ('Q8_condition', 'the bare condition if: read takes the branch when the field is not zero: 1; the translation refuses by words (not written yet)', 1,
     program(decl_i, extra_i, 'L', lambda P: ['if: ' + rd_i(P), '    return: 1', 'return: 2'])),
    ('Q9_while', 'the read in a while condition: 37 < 3 is false, the body is not run, 4', 4,
     program(decl_i, extra_i, 'L', lambda P: ['while: ' + rd_i(P) + ' < 3', '    return: 5', 'return: 4'])),
]

# 3. the field found once, then the place points to another Structure with the field at another slot
items += [
    ('S1_int_slots', 'the field n found in RecA (slot 2), then the place points to RecB (n at slot 1): the second read takes RecB: 35', 35,
     'RecA:\n    pad :int 1\n    n :int 3\n'
     'RecB:\n    n :int 5\n    pad :int 1\n'
     'Probe:\n    return: int\n    run:\n'
     '        o :@ @RecA\n'
     '        first :int o\\n\n'
     '        o := @RecB\n'
     '        second :int o\\n\n'
     '        return: first * 10 + second\n'
     'end: Probe\n'),
    ('S2_pointer_slots', 'the same with a pointer field: RecA.n -> TgtA (3), then RecB.n -> TgtB (5) at another slot: 35', 35,
     'RecA:\n    pad :int 1\n    n :@ @TgtA\n'
     'RecB:\n    n :@ @TgtB\n    pad :int 1\n'
     'TgtA:\n    t :int 3\n'
     'TgtB:\n    t :int 5\n'
     'Probe:\n    return: int\n    run:\n'
     '        o :@ @RecA\n'
     '        first :int o\\n\\t\n'
     '        o := @RecB\n'
     '        second :int o\\n\\t\n'
     '        return: first * 10 + second\n'
     'end: Probe\n'),
]

# 4. errors: the expectation is a stop with words
items += [
    ('F1_field_absent', 'the field missing is not in Rec: a stop with words is expected', 'stop',
     'Rec:\n    n :int 37\n'
     'Mk:\n    return: @\n    make:\n        return: @Rec\n'
     'Probe:\n    return: int\n    run:\n'
     '        o :@ Mk\\make()\n'
     '        return: o\\missing\n'
     'end: Probe\n'),
    ('F2_null_pointer', 'a null pointer, then the field behind it: a stop with words is expected', 'stop',
     'Rec:\n    n :int 37\n'
     'Probe:\n    return: int\n    run:\n'
     '        o :@ 0\n'
     '        return: o\\n\n'
     'end: Probe\n'),
    ('F3_scalar_pointer', 'a pointer to a scalar field (no Structure behind it), then the field behind it: a stop with words', 'stop',
     'Mk3:\n    return: @\n    n :int 5\n    make:\n        return: @n\n'
     'Probe:\n    return: int\n    run:\n'
     '        o :@ Mk3\\make()\n'
     '        return: o\\n\n'
     'end: Probe\n'),
]

# 5. the store of 9 into every kind (C does not build today; the interpreter is asked)
for k, (decl, extra, rd, wr, wextra) in KINDS.items():
    items.append((f'W_{k}', f'write: p\\n := 9 for the field {k} (place L): 9 read back', 9,
                  program(decl, extra + wextra, 'L', lambda P, wr=wr: wr(P)[0] + ['return: ' + wr(P)[1]])))

for pl in PLACES:
    items.append((f'R_bigint_{pl}_pkg', 'the bigint field read through place ' + pl + ' with the package number (the fifth column packages: number): 37', 37,
                  program(KINDS['bigint'][0], KINDS['bigint'][1], pl, lambda P: ['return: ' + KINDS['bigint'][2](P)])))

expected_lines = ['program\texpected']
for name, note, exp, text in items:
    (P / f'{name}.lm2').write_text(f'# {note}\n' + text, encoding='utf-8', newline='\n')
    twin = '\n'.join(line for line in text.split('\n') if not line.startswith('end: '))
    (TW / f'{name}.lm3').write_text(f'# {note}\n' + twin, encoding='utf-8', newline='\n')
    expected_lines.append(f'{name}\t{exp}')
(M / 'EXPECTED.tsv').write_text('\n'.join(expected_lines) + '\n', encoding='utf-8', newline='\n')
print('programs:', len(items), 'twins:', len(items))
