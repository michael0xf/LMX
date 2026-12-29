#!/usr/bin/env python3
# rowrefs (mac-haiku, 29 December 2026; mac-numbers' request from opus): rows of pointers and rows of numbers, both roads, texts only.
# 1. ptr_read: t :[][3]@ [[@A @B @C] [@D @E @F]]; reads t[1][0] and compares it with @D (expected 1).
# 2. ptr_write: the same t; t[1][:] := [@A @B @C]; then t[1][2] is @C (expected 1).
# 3. int_write: m :[][3]int [[1 2 3] [4 5 6]]; m[1][:] := [7 8 9]; returns m[1][0] * 100 + m[1][1] * 10 + m[1][2] (expected 789).
# 4. ptr_row_bare, int_row_bare: the same row written with one index, t[1] := [@A @B @C] and m[1] := [7 8 9]: refused:11 on both roads;
#    the exact words are not known yet and are read from the run (mac-numbers).
# The row is written as [1][:]: one index is a flat element by the book. The value expectations: the translator refuses today with 15
# (the debt of the library). Texts only; nothing is run here.
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[3]
BLOCK = ROOT / 'dev/k3-work/mac-haiku/group-literal/programs/literal_merge_char_letter.lm2'
OUT = HERE / 'programs'
HEAD = 'include: "<stddef.h>"\n\n'
NAMES = ('    A :int 1\n    B :int 2\n    C :int 3\n    D :int 4\n    E :int 5\n    F :int 6\n')
DEBT = '; the translator refuses with 15 today (debt)'
CASES = [
    ('ptr_read', 'Probe:\n    return: int\n' + NAMES + '    run:\n'
                 '        t :[][3]@ [[@A @B @C] [@D @E @F]]\n'
                 '        if: t[1][0] = @D\n            return: 1\n        return: 0\n',
     '1', 'an array of pointers with its initial literal: t[1][0] is @D' + DEBT),
    ('ptr_write', 'Probe:\n    return: int\n' + NAMES + '    run:\n'
                  '        t :[][3]@ [[@A @B @C] [@D @E @F]]\n'
                  '        t[1][:] := [@A @B @C]\n'
                  '        if: t[1][2] = @C\n            return: 1\n        return: 0\n',
     '1', 'a whole row of pointers written: t[1][:] := [@A @B @C], then t[1][2] is @C' + DEBT),
    ('int_write', 'Probe:\n    return: int\n    run:\n'
                  '        m :[][3]int [[1 2 3] [4 5 6]]\n'
                  '        m[1][:] := [7 8 9]\n'
                  '        return: m[1][0] * 100 + m[1][1] * 10 + m[1][2]\n',
     '789', 'the same row written with numbers: m[1][:] := [7 8 9]' + DEBT),
    ('ptr_row_bare', 'Probe:\n    return: int\n' + NAMES + '    run:\n'
                     '        t :[][3]@ [[@A @B @C] [@D @E @F]]\n'
                     '        t[1] := [@A @B @C]\n'
                     '        if: t[1][2] = @C\n            return: 1\n        return: 0\n',
     'refused:11', 'the row written with one index, t[1] := [@A @B @C]: the words must name t[1][:]; the exact words are read from the run'),
    ('int_row_bare', 'Probe:\n    return: int\n    run:\n'
                     '        m :[][3]int [[1 2 3] [4 5 6]]\n'
                     '        m[1] := [7 8 9]\n'
                     '        return: m[1][0] * 100 + m[1][1] * 10 + m[1][2]\n',
     'refused:11', 'the number row written with one index, m[1] := [7 8 9]: the words must name m[1][:]; the exact words are read from the run'),
]


def block():
    text = BLOCK.read_text(encoding='utf-8')
    return text[text.index('BookDriver:'):].rstrip('\n') + '\n'


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rows = ['name\tfile\tentry\texpected\tnote']
    for name, probe, expected, note in CASES:
        (OUT / (name + '.lm2')).write_text(HEAD + probe + 'end: Probe\n', encoding='utf-8')
        (OUT / (name + '_letter.lm2')).write_text(HEAD + probe + '\n' + block(), encoding='utf-8')
        rows.append('%s_translator\tprograms/%s.lm2\tProbe\\run\t%s\t%s' % (name, name, expected, note))
        rows.append('%s_letter\tprograms/%s_letter.lm2\t-\t%s\t%s; the letter road' % (name, name, expected, note))
    (HERE / 'ROWS.tsv').write_text('\n'.join(rows) + '\n', encoding='utf-8')
    print('written', 2 * len(CASES), 'programs and', len(rows) - 1, 'rows')


if __name__ == '__main__':
    main()
