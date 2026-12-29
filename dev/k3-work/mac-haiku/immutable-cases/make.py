#!/usr/bin/env python3
# immutable cases (mac-haiku, 29 December 2026; mac-opus's list, both roads): the part dev/k3-work/texts/mac-haiku-immutable/ with its rows.
# Expectations come from the book only where the book says it (mac-finder's search, checked): 1679 (a write into immutable is refused before the
# value changes), 2478 (prefix and suffix changes write once), 2494 (group assignment: the count, shape and permission are checked before the
# first store), 1599 (a formal pointer keeps the common target: alias; immutable forbids the change), 2186 and 1679 (a pointer to an element writes
# through the checked wrapper). Where the book is silent the expectation is '-' and the answer is recorded.
# Run from the root: python3 -B dev/k3-work/mac-haiku/immutable-cases/make.py
import pathlib
ROOT = pathlib.Path(__file__).resolve().parents[4]
P = ROOT / 'dev/k3-work/texts/mac-haiku-immutable'
TAIL = (ROOT / 'dev/k3-work/texts/immutable-address/kernel-3/programs/im_write_letter.lm2').read_text(encoding='utf-8').split('\n')
TAIL = '\n'.join(TAIL[TAIL.index('BookDriver:'):])
TOP = '''Top:
    immutable:
        Data:
            n :int 7
            row :[2]int [4 5]
    free :int 3
    free2 :int 4
    freerow :[2]int [4 5]
'''
WRITER = '''Writer:
    x :@int
    return: int
    put:
        x@ := 8
        return: 0
'''
CASES = [
    # name, note, body (translator road, indented to the run method), expected, extra block
    ('pp_inc_imm', 'a write into an immutable value through p@ ++ (book 1679; 2478 for prefix and suffix changes)',
     ['p :@int @(Top\\immutable\\Data\\n)', 'p@ ++', 'return: Top\\immutable\\Data\\n'], 'refused', ''),
    ('pp_inc_free', 'p@ ++ on a free value writes once, as before (book 2478; im_write_free)',
     ['p :@int @(Top\\free)', 'p@ ++', 'return: Top\\free'], '4', ''),
    ('ptr_inc_self', 'the ++ over the pointer itself: the book gives a separate rule for pointer assignment (1978); the answer is recorded',
     ['p :@int @(Top\\free)', 'p ++', 'return: Top\\free'], '-', ''),
    ('group_imm', 'a group assignment through two immutable pointers is refused before the first store (book 2494, 1679)',
     ['p :@int @(Top\\immutable\\Data\\n)', 'q :@int @(Top\\immutable\\Data\\row[0])', '(p@ q@) := (1 2)', 'return: Top\\immutable\\Data\\n'], 'refused', ''),
    ('group_free', 'a group assignment through two free pointers stores 1 and 2 after the check (book 2494): 1 * 10 + 2',
     ['p :@int @(Top\\free)', 'q :@int @(Top\\free2)', '(p@ q@) := (1 2)', 'return: Top\\free * 10 + Top\\free2'], '12', ''),
    ('input_imm', 'a method writes through its pointer input: the immutable target refuses the change (book 1599)',
     ['p :@int @(Top\\immutable\\Data\\n)', 'Writer\\put(p)', 'return: Top\\immutable\\Data\\n'], 'refused', WRITER),
    ('input_free', 'a method writes through its pointer input into a free value: the caller sees it (book 1599, alias): 8',
     ['p :@int @(Top\\free)', 'Writer\\put(p)', 'return: Top\\free'], '8', WRITER),
    ('elem_free', 'a write through a pointer to an element of an ordinary Array (book 2186, 1679): 9',
     ['p :@int @(Top\\freerow[1])', 'p@ := 9', 'return: Top\\freerow[1]'], '9', ''),
]
CONST = '''D:
    const:
        a :int 5
Probe:
    return: int
    run:
        p :@int @(D\\const\\a)
        return: p@
'''
rows = ['# case\ttest file\tentry\texpected exit\tnote']
for name, note, body, expected, extra in CASES:
    head = '# %s (mac-haiku, 29 December 2026): %s\n' % (name, note)
    run = 'Probe:\n    return: int\n    run:\n' + '\n'.join('        ' + s for s in body) + '\n'
    tree = head + TOP + extra + run
    (P / 'kernel-3/programs' / ('im2_%s.lm2' % name)).write_text(tree, encoding='utf-8')
    (P / 'kernel-3/programs' / ('im2_%s_letter.lm2' % name)).write_text(tree + '\n' + TAIL + '\n', encoding='utf-8')
    rows.append('im2_%s_t\t../programs/im2_%s.lm2\tProbe\\run\t%s\t%s' % (name, name, expected, note))
    rows.append('im2_%s_l\t../programs/im2_%s_letter.lm2\t-\t%s\t%s' % (name, name, expected, note))
head = '# const address (book 2461 names D\\const\\value; the book does not say the read through @(...)): the answer is recorded\n'
(P / 'kernel-3/programs/im2_const_read.lm2').write_text(head + CONST, encoding='utf-8')
(P / 'kernel-3/programs/im2_const_read_letter.lm2').write_text(head + CONST + '\n' + TAIL + '\n', encoding='utf-8')
rows.append('im2_const_read_t\t../programs/im2_const_read.lm2\tProbe\\run\t-\tbook silent: the read of a const number through its address; the answer is recorded')
rows.append('im2_const_read_l\t../programs/im2_const_read_letter.lm2\t-\t-\tthe same, letter road')
(P / 'ACCEPTANCE-ROWS.tsv').write_text('\n'.join(rows) + '\n', encoding='utf-8')
print('written: %d programs, %d rows' % (2 * len(CASES) + 2, len(rows) - 1))
