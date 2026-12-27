#!/usr/bin/env python3
# make_graph.py (mac-haiku, 27 December 2026): a field of the graph (`left :@ @SharedValue`) read and written by name, mac-opus's list
# of 27 December, items 1-8. The rule: WALK-NOTES-20261222.md, section 57, item 3: a field of the graph goes by name; its rows are of
# both kinds (the same Structure gives today's answer, another Structure stored gives the interpreter's). The kinds of item 1 are the
# steps of dev/k3-work/mac-finder/bare-field-steps/STEPS.tsv: read and write of value, damage, x and v. The copy keeps the targets
# (LMX_semantics.en.md:2561); a call is Name\method(args) (LMX_semantics.en.md:402, 803).
# Structure of the matrix (27 December, after the translator's refusal of targets with methods in this slice, exit 11):
#   items 1-7 and the P0 controls use PLAIN Structures (no methods in the targets);
#   item 8 alone uses CALLABLE Structures (SharedValueC, OtherC), whose first DATA entry is k, so a positional actual binds k
#   (LMX_semantics.en.md:606, 3652; a callable's inputs come from its parent's DATA, :914, 1188).
# Not written here: item 3's letter (post). Its form is the thread model (LMX_semantics.en.md:3192, 15.11: ask, answer and serial
# turns), and its expectation depends on the order of the turns; it waits for mac-opus's form (README.md).
# It writes programs/, twins/ and EXPECTED.tsv; the `end:` line names the entry (Probe).
# Run from the repository root: python3 -B dev/k3-work/mac-haiku/graph-field-227/make_graph.py
import pathlib

M = pathlib.Path('dev/k3-work/mac-haiku/graph-field-227')
P, TW = M / 'programs', M / 'twins'
P.mkdir(parents=True, exist_ok=True)
TW.mkdir(parents=True, exist_ok=True)

# PLAIN: the same name stands at another number in Other (pad is first there), so a read by slot gives another field.
SHARED = r'''SharedValue:
    value :int 3
    damage :int 2
    x :int 4
    v :int 1
Other:
    pad :int 9
    value :int 5
    damage :int 7
    x :int 8
    v :int 6
SharedPair:
    left :@ @SharedValue
    right :@ @SharedValue
'''
SHAREDPAIRT = r'''SharedPairT:
    left :@SharedValue @SharedValue
    right :@SharedValue @SharedValue
'''
RETARGET = r'''Retarget:
    p :@SharedPair
    return: int
    take:
        p\left := @Other
        return: 0
'''
RETARGET_T = r'''RetargetT:
    p :@SharedPairT
    return: int
    take:
        p\left := @Other
        return: 0
'''
OWN = r'''Own:
    p :@SharedPair
    return: int
    take:
        p\left := @Other
        return: p\left\value
'''
READER = r'''Reader:
    p :@SharedPair
    return: int
    read:
        return: p\left\value
'''
CHAIN = r'''Leaf:
    value :int 6
Hold:
    right :@ @Leaf
Mid:
    inner :@ 0
Top:
    left :@ 0
'''
HEADIN = r'''Head:
    p :@SharedPair
    return: int
    take:
        return: p\left\value
'''
HOLDER = r'''Holder:
    h :@SharedPair
    return: int
    get:
        return: h\left\value
'''
PAIR2 = r'''Pair2:
    left :@ @Other
'''

# CALLABLE: item 8 only. k is the first DATA entry, so the positional actual 1 binds k; plus: returns value + k (SharedValueC)
# or value * 10 + k (OtherC, which has a method of the same name).
CALLABLE = r'''SharedValueC:
    k :int 0
    value :int 3
    damage :int 2
    x :int 4
    v :int 1
    return: int
    plus:
        return: value + k
OtherC:
    k :int 0
    pad :int 9
    value :int 5
    damage :int 7
    x :int 8
    v :int 6
    return: int
    plus:
        return: value * 10 + k
SharedPairC:
    left :@ @SharedValueC
    right :@ @SharedValueC
'''
SHAREDPAIRTC = r'''SharedPairTC:
    left :@SharedValueC @SharedValueC
    right :@SharedValueC @SharedValueC
'''
RETARGET_C = r'''RetargetC:
    p :@SharedPairC
    return: int
    take:
        p\left := @OtherC
        return: 0
'''

UNTYPED = SHARED
TYPED = SHARED + SHAREDPAIRT
COPY = r'copied :@ (copy(@SharedPair))'
COPY_T = r'copied :@ (copy(@SharedPairT))'
COPY_C = r'copied :@ (copy(@SharedPairC))'
COPY_TC = r'copied :@ (copy(@SharedPairTC))'


def ind(lines, n):
    return ''.join(' ' * n + line + '\n' for line in lines)


def prog(head, run_lines):
    # the Structures (head), then Probe with the given lines in its run
    return head + 'Probe:\n    return: int\n    run:\n' + ind(run_lines, 8) + 'end: Probe\n'


items = []  # (name, note, expected, text); expected: an int, 'stop' or 'record'


def add(name, note, expected, text):
    items.append((name, note, expected, text))


# item 1: the field is not changed; reads and writes through it (the kinds of STEPS.tsv)
add('G1_read_value', 'item 1, read value through the field of a copy: 3', 3,
    prog(UNTYPED, [COPY, r'return: copied\left\value']))
add('G1_write_value', 'item 1, write value through the field, then read it back: 21 (the book: copied\\left\\value := 21)', 21,
    prog(UNTYPED, [COPY, r'copied\left\value := 21', r'return: copied\left\value']))
add('G1_read_damage', 'item 1, read damage through the field: 2', 2,
    prog(UNTYPED, [COPY, r'return: copied\left\damage']))
add('G1_read_x', 'item 1, read x through the field: 4', 4,
    prog(UNTYPED, [COPY, r'return: copied\left\x']))
add('G1_write_x', 'item 1, write x through the field, then read it back: 14', 14,
    prog(UNTYPED, [COPY, r'copied\left\x := 14', r'return: copied\left\x']))
add('G1_write_v', 'item 1, write v through the field, then read it back: 7', 7,
    prog(UNTYPED, [COPY, r'copied\left\v := 7', r'return: copied\left\v']))

# item 7: the TYPE written at the field (the control): the same answers as today
add('G7_typed_read_value', 'item 7, typed field (left :@SharedValue @SharedValue): read value: 3, as today', 3,
    prog(TYPED, [COPY_T, r'return: copied\left\value']))
add('G7_typed_write_value', 'item 7, typed field: write value, then read it back: 21, as today', 21,
    prog(TYPED, [COPY_T, r'copied\left\value := 21', r'return: copied\left\value']))
add('G7_typed_retarget_read', 'item 7, typed field: another method stores Other; the book does not settle whether the typed place admits it (reviewer: unclear); recorded, the raw answer is the difference', 'record',
    prog(TYPED + RETARGET_T, [COPY_T, r'RetargetT\take(copied)', r'return: copied\left\value']))

# item 2: another method stores the address of another Structure in the field; the field's step goes by name
add('G2_retarget_read_value', "item 2, another method stores Other in the field; read value: 5 (Other's value; slot 0 of Other is pad = 9)", 5,
    prog(UNTYPED + RETARGET, [COPY, r'Retarget\take(copied)', r'return: copied\left\value']))
add('G2_retarget_read_damage', 'item 2, the same, read damage: 7', 7,
    prog(UNTYPED + RETARGET, [COPY, r'Retarget\take(copied)', r'return: copied\left\damage']))
add('G2_retarget_read_x', 'item 2, the same, read x: 8', 8,
    prog(UNTYPED + RETARGET, [COPY, r'Retarget\take(copied)', r'return: copied\left\x']))
add('G2_retarget_read_v', 'item 2, the same, read v: 6', 6,
    prog(UNTYPED + RETARGET, [COPY, r'Retarget\take(copied)', r'return: copied\left\v']))
add('G2_retarget_write_value', 'item 2, the same, write value through the field: the write goes to Other; read Other\\value: 50', 50,
    prog(UNTYPED + RETARGET, [COPY, r'Retarget\take(copied)', r'copied\left\value := 50', r'return: Other\value']))

# item 3: the same method changes the field and reads it; a foreign method reads through a pointer after another method's change
add('G3_same_method_retarget_read', 'item 3, the method changes the field and reads it in one call: 5', 5,
    prog(UNTYPED + OWN, [COPY, r'return: Own\take(copied)']))
add('G3_foreign_reader_after_retarget', 'item 3, a foreign method reads the field through its pointer input after another method changed it: 5', 5,
    prog(UNTYPED + RETARGET + READER, [COPY, r'Retarget\take(copied)', r'return: Reader\read(copied)']))

# item 4: the field holds 0, or the address of an int: a stop in words
add('G4_null_field', 'item 4, the field holds 0: a stop in words (a dereference of a null pointer)', 'stop',
    prog(UNTYPED, [COPY, r'copied\left := 0', r'return: copied\left\value']))
add('G4_non_structure_field', 'item 4, the field holds the address of an int: a stop in words', 'stop',
    prog(UNTYPED, ['z :int 9', COPY, r'copied\left := @z', r'return: copied\left\value']))

# item 5: a longer path with two bare fields (left and inner): a\left\inner\right\value
add('G5_long_path_two_bare', 'item 5, a\\left\\inner\\right\\value with two bare fields (left, inner): 6', 6,
    prog(CHAIN, ['hold :@ (copy(@Hold))', 'mid :@ (copy(@Mid))', 'top :@ (copy(@Top))',
                 r'mid\inner := hold', r'top\left := mid', r'return: top\left\inner\right\value']))

# item 6: the head of the path: a Structure by name, a local of a written TYPE, an input, a bare name inside a group, S\left\value
add('G6_head_structure_by_name', 'item 6, head: a Structure by name (the graph value SharedPair): 3', 3,
    prog(UNTYPED, [r'return: SharedPair\left\value']))
add('G6_head_typed_local', 'item 6, head: a local of TYPE :@SharedPair set to the graph value: 3', 3,
    prog(UNTYPED, ['p :@SharedPair', 'p := @SharedPair', r'return: p\left\value']))
add('G6_head_input', 'item 6, head: the input p :@SharedPair of another method, given the graph value: 3', 3,
    prog(UNTYPED + HEADIN, [r'return: Head\take(@SharedPair)']))
add('G6_head_bare_name_in_group', 'item 6, head: the bare name h inside the group Holder, set from outside: 3', 3,
    prog(UNTYPED + HOLDER, [r'Holder\h := @SharedPair', r'return: Holder\get()']))
add('G6_head_S_left_value', 'item 6, head S: the graph value Pair2 whose left is Other: 5', 5,
    prog(UNTYPED + PAIR2, [r'return: Pair2\left\value']))

# item 8: a call through the field, x\left\method(1), on CALLABLE Structures (the methods are in the targets only here)
add('G8_call_through_field', 'item 8, a call through the field: copied\\left\\plus(1) runs SharedValueC.plus with k = 1: 3 + 1 = 4', 4,
    prog(CALLABLE, [COPY_C, r'return: copied\left\plus(1)']))
add('G8_call_after_retarget', 'item 8, the field holds OtherC, which has a method of the same name: OtherC.plus(1) = 5 * 10 + 1 = 51', 51,
    prog(CALLABLE + RETARGET_C, [COPY_C, r'RetargetC\take(copied)', r'return: copied\left\plus(1)']))
add('G8_call_typed_field', 'item 8, typed field (control): 4, as today', 4,
    prog(CALLABLE + SHAREDPAIRTC, [COPY_TC, r'return: copied\left\plus(1)']))

# P0: controls on plain Structures, the form of mac-opus's acceptance rows: the bare field on its own (27 December: the translator
# answers 3 on this form, and refuses the same reads when the target carries plus:, exit 11).
PLAIN = r'''PlainValue:
    value :int 3
    damage :int 2
    x :int 4
    v :int 1
PlainOther:
    pad :int 9
    value :int 5
    damage :int 7
    x :int 8
    v :int 6
PlainPair:
    left :@ @PlainValue
    right :@ @PlainValue
'''
RETARGET_PLAIN = r'''RetargetPlain:
    p :@PlainPair
    return: int
    take:
        p\left := @PlainOther
        return: 0
'''
COPY_PLAIN = r'copied :@ (copy(@PlainPair))'
add('P0_plain_read_value', 'control: the bare field on plain Structures, read value: 3', 3,
    prog(PLAIN, [COPY_PLAIN, r'return: copied\left\value']))
add('P0_plain_write_value', 'control: the bare field on plain Structures, write value, read back: 21', 21,
    prog(PLAIN, [COPY_PLAIN, r'copied\left\value := 21', r'return: copied\left\value']))
add('P0_plain_retarget_read', 'control: another method stores PlainOther in the field; read value by name: 5', 5,
    prog(PLAIN + RETARGET_PLAIN, [COPY_PLAIN, r'RetargetPlain\take(copied)', r'return: copied\left\value']))

# M: the reads of items 1-7 on targets that carry a method, one feature at a time. mac-opus (27 December): GmFirst, with fields, return: int
# and a method in the Structure, reads 3 on g3. These rows keep the programs as they are, with their expected numbers; a refusal in
# one of them is a gap to report, not a reason to rewrite it.
MFIRST = r'''MFirst:
    value :int 3
    damage :int 2
    x :int 4
    v :int 1
    return: int
    more:
        return: value
MPair:
    left :@ @MFirst
    right :@ @MFirst
'''
MIN = r'''MIn:
    k :int 0
    value :int 3
    damage :int 2
    x :int 4
    v :int 1
MInPair:
    left :@ @MIn
    right :@ @MIn
'''
MINM = r'''MInM:
    k :int 0
    value :int 3
    damage :int 2
    x :int 4
    v :int 1
    return: int
    plus:
        return: value + k
MInMPair:
    left :@ @MInM
    right :@ @MInM
'''
MNOK = r'''MNoK:
    value :int 3
    damage :int 2
    x :int 4
    v :int 1
    return: int
    plus:
        return: value + 1
MNoKPair:
    left :@ @MNoK
    right :@ @MNoK
'''
add('M0a_method_only', 'a method in the target, no input (the GmFirst form): read value: 3', 3,
    prog(MFIRST, [r'copied :@ (copy(@MPair))', r'return: copied\left\value']))
add('M0b_input_only', 'an input k in the target, no method: read value: 3', 3,
    prog(MIN, [r'copied :@ (copy(@MInPair))', r'return: copied\left\value']))
add('M0c_method_with_input', 'an input k in the target and a method that uses it (the form of G1 with methods): read value: 3', 3,
    prog(MINM, [r'copied :@ (copy(@MInMPair))', r'return: copied\left\value']))
add('M0d_method_no_input', 'a method in the target that uses no input: read value: 3', 3,
    prog(MNOK, [r'copied :@ (copy(@MNoKPair))', r'return: copied\left\value']))

# M0e and M0f: the two method forms with the head as the graph value itself (no copy), the form of mac-opus's GmPair\left\value.
add('M0e_method_global_head', 'M0a without the copy: the head is the graph value MPair (the GmPair\\left\\value form): read value: 3', 3,
    prog(MFIRST, [r'return: MPair\left\value']))
add('M0f_method_no_input_global_head', 'M0d without the copy: the head is the graph value MNoKPair: read value: 3', 3,
    prog(MNOK, [r'return: MNoKPair\left\value']))

# M0g: the shortest form that refuses (27 December): a value, return: int and one method in the target, reached through a copy.
MMIN = r'''MNoK:
    value :int 3
    return: int
    plus:
        return: value + 1
MNoKPair:
    left :@ @MNoK
'''
add('M0g_shortest_copy_method', 'the shortest form of the refusal: one value, return: int and a method in the target, read through a copy: 3', 3,
    prog(MMIN, [r'copied :@ (copy(@MNoKPair))', r'return: copied\left\value']))

expected_lines = ['program\texpected']
for name, note, expected, text in items:
    (P / f'{name}.lm2').write_text(f'# {note}\n' + text, encoding='utf-8', newline='\n')
    twin = '\n'.join(line for line in text.split('\n') if not line.startswith('end: '))
    (TW / f'{name}.lm3').write_text(f'# {note}\n' + twin, encoding='utf-8', newline='\n')
    expected_lines.append(f'{name}\t{expected}')
(M / 'EXPECTED.tsv').write_text('\n'.join(expected_lines) + '\n', encoding='utf-8', newline='\n')
print('programs:', len(items), 'twins:', len(items))
