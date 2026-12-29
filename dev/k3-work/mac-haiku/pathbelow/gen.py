#!/usr/bin/env python3
# pathbelow (mac-haiku, 29 December 2026; mac-numbers' requests from opus): a name declared BELOW the place where it is used.
# Class D (a name written by a path, \b, to a later declaration: legal): a_initial, c_pointer. Class A (a bare name) is refused and is
# not written into the acceptance (mac-numbers, 29 December). Class C (the code of a method names by a bare name what its own DATA
# declares below run:): c_later_field, c_later_method, c_later_sum (the field, the method, and their sum). Texts only: the runs come after
# mac's table. Class E is not written here: the book has the catch forms (en 1281, 1894-1909, rules 1838-1871) but no example where a
# caught name is written below (mac-finder, 29 December); mac-numbers gets one line.
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[3]
BLOCK = ROOT / 'dev/k3-work/mac-haiku/group-literal/programs/literal_merge_char_letter.lm2'
OUT = HERE / 'programs'
HEAD = 'include: "<stddef.h>"\n\n'
# name, the Probe (its lines, then end: Probe in the translator file), expected value, note
CASES = [
    ('a_initial', 'Probe:\n    a :int \\b\n    b :int 5\n    return: int\n    run:\n        return: a\n', '5',
     'class D: a path (\\b) names a field declared below, legal'),
    ('c_pointer', 'Probe:\n    c :@int @(\\b)\n    b :int 5\n    return: int\n    run:\n        return: c@\n', '5',
     'class D: a pointer whose path (\\b) names a field declared below, legal'),
    ('c_later_field', 'Probe:\n    return: int\n    run:\n        return: later\n    later :int 5\n', '5',
     'class C: the code of run names by its bare name the field declared below run:'),
    ('c_later_method', 'Probe:\n    return: int\n    run:\n        return: helper()\n    helper:\n        return: 2\n', '2',
     'class C: the code of run calls by its bare name the method declared below run:'),
    ('c_later_sum', 'Probe:\n    return: int\n    run:\n        return: later + helper()\n    later :int 5\n    helper:\n        return: 2\n',
     '7', 'class C: the sum of the field and the method, both declared below run:'),
]


def block():
    text = BLOCK.read_text(encoding='utf-8')
    return text[text.index('BookDriver:'):].rstrip('\n') + '\n'


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rows = ['# name\tfile\tentry\texpected\tnote']
    for name, probe, expected, note in CASES:
        (OUT / (name + '.lm2')).write_text(HEAD + probe + 'end: Probe\n', encoding='utf-8')
        (OUT / (name + '_letter.lm2')).write_text(HEAD + probe + '\n' + block(), encoding='utf-8')
        rows.append('%s_translator\tprograms/%s.lm2\tProbe\\run\t%s\t%s' % (name, name, expected, note))
        rows.append('%s_letter\tprograms/%s_letter.lm2\t-\t%s\t%s; the letter road' % (name, name, expected, note))
    (HERE / 'ROWS.tsv').write_text('\n'.join(rows) + '\n', encoding='utf-8')
    print('written', 2 * len(CASES), 'programs and', len(rows) - 1, 'rows')


if __name__ == '__main__':
    main()
