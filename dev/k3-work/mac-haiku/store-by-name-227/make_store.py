#!/usr/bin/env python3
# make_store.py (mac-haiku, 27 December 2026): the write by name, `p\n := value`, into a place of unknown kind (`o :@ 0`, then
# `o := @Rec`, or an input p of a method): mac-opus's matrix (WALK-NOTES-20261222, the end, point 2), items 1-9, with mac-opus's
# rulings of 27 December: a direct named store under const: applies (LMX_semantics.en.md:2453), so `o\const\n := 9` reads back 9 in
# all three kinds; one value into an array fills every element (`arr := 9` gives 9 9 9, sum 27); immutable: refuses in all places,
# also for a field of a Structure that stands under immutable:. The typed places (o :@Rec) let the translator reach the check.
# It writes programs/, twins/ and EXPECTED.tsv; the `end:` line names the entry (Probe, or SharingProbe for the book's example).
# Run from the repository root: python3 -B dev/k3-work/mac-haiku/store-by-name-227/make_store.py
import pathlib

M = pathlib.Path('dev/k3-work/mac-haiku/store-by-name-227')
P, TW = M / 'programs', M / 'twins'
P.mkdir(parents=True, exist_ok=True)
TW.mkdir(parents=True, exist_ok=True)

TYPES = {
    'int': 'n :int 2', 'char': 'n :char 2', 'byte': 'n :byte 2', 'short': 'n :short 2',
    'longlong': 'n :longlong 2', 'size_t': 'n :size_t 2', 'float': 'n :float 2.0', 'double': 'n :double 2.0',
}
CONST_REC = 'Rec:\n    before :int 5\n    const:\n        n :int 2\n    after :int 7\n'
IMM_REC = 'Rec:\n    before :int 5\n    immutable:\n        n :int 2\n    after :int 7\n'
SUB_IMM_REC = 'Sub:\n    k :int 1\nRec:\n    before :int 5\n    immutable:\n        sub :Sub\n    after :int 7\n'
SHARED_HEAD = ('SharedValue:\n    value :int 7\n\n'
               'SharedPair:\n    left :@ @SharedValue\n    right :@ @SharedValue\n\n')


def ind(lines, n):
    return ''.join(' ' * n + line + '\n' for line in lines)


def rec(field_lines):
    # Rec with before and after; the field lines are given at indent 4 (a nested group keeps its own indent)
    return 'Rec:\n    before :int 5\n' + ''.join('    ' + line + '\n' for line in field_lines) + '    after :int 7\n'


def check(p, value):
    # 39 when before and after are unchanged and the field holds 9 (10 * before + 20 * after + value)
    return f'10 * (cast: (int) ({p}\\before = 5)) + 20 * (cast: (int) ({p}\\after = 7)) + (cast: (int) {value})'


def prog(head, run_lines):
    # the text before Probe (head: the Structures), then Probe with the given lines in its run
    return head + 'Probe:\n    return: int\n    run:\n' + ind(run_lines, 8) + 'end: Probe\n'


def z_prog(head, body):
    # the place o is a local of unknown kind: o :@ 0, then o := @Rec; body(P) gives the lines of run, with the place named P
    return prog(head, ['o :@ 0', 'o := @Rec'] + body('o'))


def i_prog(head, body):
    # the place is the input p of a method of a group: Get\take(@Rec)
    return (head + 'Get:\n    p :@\n    return: int\n    take:\n' + ind(body('p'), 8)
            + 'Probe:\n    return: int\n    run:\n        return: Get\\take(@Rec)\nend: Probe\n')


items = []  # (name, note, expected, text); expected: an int, 'stop', 'refusal', 'record' or 'refusal/record'

# 1. a field of each numeric TYPE gets each kind of value; the field must hold a number, not bytes; neighbours unchanged: 39.
#    A double into an integer TYPE has no route in the table (mac-opus, 27 December): refused, a loss is written with cast:.
VALUES = {
    'int': (['v :int 9'], lambda P: [f'{P}\\n := v']),
    'lit': ([], lambda P: [f'{P}\\n := 9']),
    'double': (['d :double 9.0'], lambda P: [f'{P}\\n := d']),
    'char': (['c :char 9'], lambda P: [f'{P}\\n := c']),
}
for t, fld in TYPES.items():
    for v, (setup, write) in VALUES.items():
        exp = 'refusal' if v == 'double' and t not in ('float', 'double') else 39
        note = ('item 1: a double into an integer field: no route in the table, refused' if exp == 'refusal'
                else f'item 1: a field {t} gets {v} through o :@ 0 then o := @Rec; 39 = 9 in the field, both neighbours unchanged')

        def body(P, setup=setup, write=write):
            return setup + write(P) + ['return: ' + check(P, f'{P}\\n')]
        items.append((f'W1_{t}_{v}_Z', note, exp, z_prog(rec([fld]), body)))
    items.append((f'W1_{t}_int_I', f'item 1: a field {t} gets an int through the input p of a method; 39', 39,
                  i_prog(rec([fld]), lambda P: ['v :int 9', f'{P}\\n := v', 'return: ' + check(P, f'{P}\\n')])))

# 2. a fraction into an int field: the table decides; the interpreter answer is recorded
items += [
    ('W2a_fraction_into_int', 'item 2: 2.7 into the int field: the interpreter answer is recorded', 'record',
     z_prog(rec(['n :int 2']), lambda P: [f'{P}\\n := 2.7', 'return: ' + check(P, f'{P}\\n')])),
    ('W2b_double_variable_into_int', 'item 2: a double variable 2.7 into the int field: recorded', 'record',
     z_prog(rec(['n :int 2']), lambda P: ['d :double 2.7', f'{P}\\n := d', 'return: ' + check(P, f'{P}\\n')])),
]

# 3. a pointer field: a bare @ takes any address, a written 0 is null; :@int takes the address of an int
items += [
    ('W3a_pointer_address', 'item 3: a bare @ field gets the address of a Structure; the pointee is read through the field: 39', 39,
     'Tgt:\n    t :int 9\n' + prog('Rec:\n    before :int 5\n    n :@ 0\n    after :int 7\n',
                                   ['o :@ 0', 'o := @Rec', 'o\\n := @Tgt',
                                    'return: 10 * (cast: (int) (o\\before = 5)) + 20 * (cast: (int) (o\\after = 7)) + (cast: (int) o\\n\\t)'])),
    ('W3b_pointer_null', 'item 3: a field :@ gets 0: 31 = neighbours and the test for null', 31,
     z_prog(rec(['n :@ 0']), lambda P: [f'{P}\\n := 0',
                                        'return: 10 * (cast: (int) (' + P + '\\before = 5)) + 20 * (cast: (int) (' + P + '\\after = 7)) + (cast: (int) (' + P + '\\n = 0))'])),
    ('W3c_intptr_address', 'item 3: a :@int field gets the address of an int: 31 = neighbours and the test that the field is the address of x', 31,
     prog('Rec:\n    before :int 5\n    n :@int 0\n    after :int 7\n',
          ['o :@ 0', 'o := @Rec', 'x :int 9', 'o\\n := @x',
           'return: 10 * (cast: (int) (o\\before = 5)) + 20 * (cast: (int) (o\\after = 7)) + (cast: (int) (o\\n = @x))'])),
    ('W3d_intptr_null', 'item 3: a field :@int gets 0: 31', 31,
     z_prog(rec(['n :@int 0']), lambda P: [f'{P}\\n := 0',
                                        'return: 10 * (cast: (int) (' + P + '\\before = 5)) + 20 * (cast: (int) (' + P + '\\after = 7)) + (cast: (int) (' + P + '\\n = 0))'])),
    ('W3e_intptr_double_address', 'item 3: a field :@int gets the address of a double: a refusal (the TYPE is no int)', 'refusal',
     z_prog(rec(['n :@int 0']), lambda P: ['d :double 9.0', f'{P}\\n := @d', 'return: 0'])),
]

# 4. no route: a stop with words. A field that is an array takes one value into every element (the language rule): the sum of the
#    three elements reads 27 (9 + 9 + 9); the translator stops in words for a field of an array by name (not written yet).
items += [
    ('W4a_address_into_int', 'item 4: an address into an int field: a stop with words', 'stop',
     z_prog(rec(['n :int 2']), lambda P: ['x :int 9', f'{P}\\n := @x', 'return: 0'])),
    ('W4b_text_into_int', 'item 4: a text into an int field: a stop with words', 'stop',
     z_prog(rec(['n :int 2']), lambda P: [f'{P}\\n := "ab"', 'return: 0'])),
    ('W4c_number_into_structure', 'item 4: a number into a field that is a Structure: a stop with words', 'stop',
     z_prog(rec(['sub :Sub']) + 'Sub:\n    k :int 1\n', lambda P: [f'{P}\\sub := 9', 'return: 0'])),
    ('W4d_number_into_array', 'item 4: arr := 9 fills every element (the language rule): the sum of the three reads 27 (9 + 9 + 9)', 27,
     z_prog(rec(['arr :[]int [1 2 3]']),
            lambda P: [f'{P}\\arr := 9',
                       f'return: (cast: (int) {P}\\arr[0]) + (cast: (int) {P}\\arr[1]) + (cast: (int) {P}\\arr[2])'])),
]

# 5. no field, 0 behind the place, a place that is no Structure: a stop with words
items += [
    ('W5a_no_field', 'item 5: the field nope is not in Rec: a stop with words', 'stop',
     z_prog(rec(['n :int 2']), lambda P: [f'{P}\\nope := 9', 'return: 0'])),
    ('W5b_null_place', 'item 5: the place is 0 (o :@ 0 and no o := @Rec): a stop with words', 'stop',
     prog('Rec:\n    before :int 5\n    n :int 2\n    after :int 7\n', ['o :@ 0', 'o\\n := 9', 'return: 0'])),
    ('W5c_not_structure', 'item 5: the place is a pointer to a scalar (no Structure behind it): a stop with words', 'stop',
     'Mk3:\n    return: @\n    n :int 5\n    make:\n        return: @n\n'
     + prog('', ['o :@ Mk3\\make()', 'o\\n := 9', 'return: 0'])),
]

# 6. two steps: o\link\n := 9 through a :@ link; the book's example (LMX_semantics.en.md:2561): copied\left\value := 21 answers 2121
items += [
    ('W6a_link_two_steps', 'item 6: o\\link\\n := 9 through a link that is :@ (two steps): 39', 39,
     'Rec:\n    before :int 5\n    link :@ @Inner\n    after :int 7\nInner:\n    n :int 2\n'
     + prog('', ['o :@ 0', 'o := @Rec', 'o\\link\\n := 9',
                 'return: 10 * (cast: (int) (o\\before = 5)) + 20 * (cast: (int) (o\\after = 7)) + (cast: (int) o\\link\\n)'])),
    ('W6b_book_sharing', 'item 6: the book example (LMX_semantics.en.md:2561): copied\\left\\value := 21 answers 2121', 2121,
     SHARED_HEAD + 'SharingProbe:\n    return: int\n    run:\n'
     '        copied :@ (copy(@SharedPair))\n'
     '        copied\\left\\value := 21\n'
     '        return: copied\\right\\value * 100 + SharedValue\\value\n'
     'end: SharingProbe\n'),
    ('W6c_book_sharing_42', 'item 6, in range for the exit code: both fields hold the one target, 21 + 21 = 42', 42,
     SHARED_HEAD + 'SharingProbe:\n    return: int\n    run:\n'
     '        copied :@ (copy(@SharedPair))\n'
     '        copied\\left\\value := 21\n'
     '        return: copied\\right\\value + SharedValue\\value\n'
     'end: SharingProbe\n'),
]

# 7. a loop of four steps where the place changes its Structure on each step: RecA gets 1 and 3, RecB gets 2 and 4: 3 * 10 + 4 = 34
items.append(('W7_loop_changing_structure',
              'item 7: a loop of four steps, the place changes on each step, o\\n := i + 1: RecA holds 3, RecB holds 4: 34', 34,
              'RecA:\n    n :int 0\nRecB:\n    n :int 0\n'
              + prog('', ['o :@ 0', 'i :int 0', 'flip :int 0',
                          'while: i < 4',
                          '    if: flip = 0',
                          '        o := @RecA',
                          '    if: flip = 1',
                          '        o := @RecB',
                          '    o\\n := i + 1',
                          '    flip := 1 - flip',
                          '    i := i + 1',
                          'return: RecA\\n * 10 + RecB\\n'])))

# 8. const: applies to a direct named store (LMX_semantics.en.md:2453): 9 is read back in all three kinds (the translator refuses the
#    typed one in words about conversion: a gap, not a silent answer). immutable: refuses in every place, also for a field of a
#    Structure that stands under immutable: (mac-opus, 27 December: "Immutable value protection remains a separate guarantee").
items += [
    ('W8a_immutable', 'item 8: a field inside immutable: must refuse, through the unknown place', 'refusal',
     IMM_REC + prog('', ['o :@ 0', 'o := @Rec', 'o\\immutable\\n := 9', 'return: 0'])),
    ('W8b_const', 'item 8: a field under const: a direct named store applies: o\\const\\n := 9 reads back 9', 9,
     CONST_REC + prog('', ['o :@ 0', 'o := @Rec', 'o\\const\\n := 9', 'return: (cast: (int) o\\const\\n)'])),
    ('W8c_const_typed', 'item 8, typed place (o :@Rec): the same store reads back 9; the translator refuses in words about conversion: a gap', 9,
     CONST_REC + prog('', ['o :@Rec', 'o := @Rec', 'o\\const\\n := 9', 'return: (cast: (int) o\\const\\n)'])),
    ('W8d_immutable_typed', 'item 8, typed place: a store into an immutable field must refuse', 'refusal',
     IMM_REC + prog('', ['o :@Rec', 'o := @Rec', 'o\\immutable\\n := 9', 'return: 0'])),
    ('W8e_const_input', 'item 8, input place: the store through the input reads back 9', 9,
     i_prog(CONST_REC, lambda P: [f'{P}\\const\\n := 9', f'return: (cast: (int) {P}\\const\\n)'])),
    ('W8f_immutable_input', 'item 8, input place: a store into an immutable field through the input must refuse', 'refusal',
     i_prog(IMM_REC, lambda P: [f'{P}\\immutable\\n := 9', 'return: 0'])),
    ('W8a_immutable_readback', 'item 8 readback through the unknown place: 9 = written silently, 2 = dropped silently', 'record',
     IMM_REC + prog('', ['o :@ 0', 'o := @Rec', 'o\\immutable\\n := 9', 'return: (cast: (int) o\\immutable\\n)'])),
    ('W8f_immutable_input_readback', 'item 8 readback through the input: 9 = written silently, 2 = dropped silently', 'record',
     i_prog(IMM_REC, lambda P: [f'{P}\\immutable\\n := 9', f'return: (cast: (int) {P}\\immutable\\n)'])),
    ('W8g_immutable_struct_field', 'item 8: a field of a Structure under immutable: (o\\immutable\\sub\\k := 9, unknown place): must refuse', 'refusal',
     SUB_IMM_REC + prog('', ['o :@ 0', 'o := @Rec', 'o\\immutable\\sub\\k := 9', 'return: 0'])),
    ('W8h_immutable_struct_field_typed', 'item 8, typed place: the same store into the Structure under immutable: must refuse', 'refusal',
     SUB_IMM_REC + prog('', ['o :@Rec', 'o := @Rec', 'o\\immutable\\sub\\k := 9', 'return: 0'])),
]

# 9. p\n += 1, ++p\n, (p\a p\b) := (1 2): translation refuses in words today; the interpreter answer is recorded
items += [
    ('W9a_plus_assign', 'item 9: p\\n += 1: the translator refuses in words, a form not yet written (known); the interpreter answer is the expectation', 33,
     z_prog(rec(['n :int 2']), lambda P: [f'{P}\\n += 1', 'return: ' + check(P, f'{P}\\n')])),
    ('W9b_prefix_increment', 'item 9: ++p\\n: the translator refuses in words, a form not yet written (known); the interpreter answer is the expectation', 33,
     z_prog(rec(['n :int 2']), lambda P: [f'++{P}\\n', 'return: ' + check(P, f'{P}\\n')])),
    ('W9c_tuple_assign', 'item 9: (p\\a p\\b) := (1 2): the translator refuses in words, a form not yet written (known); the interpreter answer is the expectation', 12,
     z_prog(rec(['a :int 0', 'b :int 0']),
            lambda P: [f'({P}\\a {P}\\b) := (1 2)', f'return: (cast: (int) {P}\\a) * 10 + (cast: (int) {P}\\b)'])),
]

expected_lines = ['program\texpected']
for name, note, exp, text in items:
    (P / f'{name}.lm2').write_text(f'# {note}\n' + text, encoding='utf-8', newline='\n')
    twin = '\n'.join(line for line in text.split('\n') if not line.startswith('end: '))
    (TW / f'{name}.lm3').write_text(f'# {note}\n' + twin, encoding='utf-8', newline='\n')
    expected_lines.append(f'{name}\t{exp}')
(M / 'EXPECTED.tsv').write_text('\n'.join(expected_lines) + '\n', encoding='utf-8', newline='\n')
print('programs:', len(items), 'twins:', len(items))
