#!/usr/bin/env python3
# merge cases (mac-haiku, 29 December 2026; mac-opus's list, mac-finder's book form): 14.3.2 (line 2589-2594) gives the form
#   Combined:
#       merge(@Original @Replacement)
# and line 3519 says the protection of a branch follows it through merge (no code block there). The immutable case is refused (3519);
# the free case is the control: the write reaches the merged value (8). The created actor is not written: the book has no code for it (15.8.1).
# Part: dev/k3-work/texts/mac-haiku-merge (working tree). Run from the root: python3 -B dev/k3-work/mac-haiku/immutable-cases/make_merge.py
import pathlib
ROOT = pathlib.Path(__file__).resolve().parents[4]
P = ROOT / 'dev/k3-work/texts/mac-haiku-merge'
TAIL = (ROOT / 'dev/k3-work/texts/immutable-address/kernel-3/programs/im_write_letter.lm2').read_text(encoding='utf-8').split('\n')
TAIL = '\n'.join(TAIL[TAIL.index('BookDriver:'):])
IMM = '''# merge over an immutable branch (mac-haiku, 29 December 2026): the protection follows the branch through merge (book 3519; the form 14.3.2, line 2589)
Top:
    immutable:
        Original:
            n :int 7
Replacement:
    y :int 9
Combined:
    merge(@Top\\immutable\\Original @Replacement)
Probe:
    return: int
    run:
        Combined\\n := 8
        return: Top\\immutable\\Original\\n
'''
FREE = '''# merge over a free branch, the control (mac-haiku, 29 December 2026): nothing protects the branch, the write reaches the merged value
Free:
    n :int 3
Replacement:
    y :int 9
Combined:
    merge(@Free @Replacement)
Probe:
    return: int
    run:
        Combined\\n := 8
        return: Combined\\n
'''
rows = ['# case\ttest file\tentry\texpected exit\tnote']
for name, text, expected, note in (
        ('merge_imm', IMM, 'refused', 'book 3519: the protection of an immutable branch follows it through merge'),
        ('merge_free', FREE, '8', 'control: a free branch takes the write; the merged value shows it')):
    (P / 'kernel-3/programs' / ('mh_%s.lm2' % name)).write_text(text, encoding='utf-8')
    (P / 'kernel-3/programs' / ('mh_%s_letter.lm2' % name)).write_text(text + '\n' + TAIL + '\n', encoding='utf-8')
    rows.append('mh_%s_t\t../programs/mh_%s.lm2\tProbe\\run\t%s\t%s' % (name, name, expected, note))
    rows.append('mh_%s_l\t../programs/mh_%s_letter.lm2\t-\t%s\t%s' % (name, name, expected, note))
(P / 'ACCEPTANCE-ROWS.tsv').write_text('\n'.join(rows) + '\n', encoding='utf-8')
print('written: 4 programs, %d rows' % (len(rows) - 1))
