#!/usr/bin/env python3
# assignrefs (mac-haiku, 29 December 2026; mac-numbers' request, text only, no runs): a whole array of pointers assigned or declared with a list
# of pointers. The P1 expectation (97) is the value of the helper's f7 (dev/k3-work/helper/bracket-rule/programs/br_f7_at_*): the sum of
# the n of the six Models weighted 1..6 plus length(v) = 6. Forms: root (translator road, entry -), run (translator road, entry Probe\run),
# letter (interpreter road: the Probe group of run and the BookDriver tail of ch14). P3 and P4 are refusals (five and seven elements in [2][3]):
# the expectation column says refused; the words about the form are read from the run.
# Run from the root: python3 -B dev/k3-work/mac-haiku/assignrefs/make.py
import pathlib
ROOT = pathlib.Path(__file__).resolve().parents[4]
D = pathlib.Path(__file__).resolve().parent
TAIL = (ROOT / 'dev/k3-work/mac-haiku/ch13-rows/programs/ch14_group_assign_letter.lm2').read_text(encoding='utf-8').split('\n')
TAIL = '\n'.join(TAIL[TAIL.index('BookDriver:'):])
MODELS = '''Model:
    n :int 0
A:
    n :int 1
B:
    n :int 2
C:
    n :int 3
D:
    n :int 4
E:
    n :int 5
F:
    n :int 6
Z:
    n :int 0
'''
W = '(v[0][0]\\n) * 1 + (v[0][1]\\n) * 2 + (v[0][2]\\n) * 3 + (v[1][0]\\n) * 4 + (v[1][1]\\n) * 5 + (v[1][2]\\n) * 6 + length(v)'
W1 = '(v[0]\\n) * 1 + (v[1]\\n) * 2 + (v[2]\\n) * 3 + (v[3]\\n) * 4 + (v[4]\\n) * 5 + (v[5]\\n) * 6 + length(v)'
STMT = {
    'p1': ['v :[2][3]@Model [@Z @Z @Z @Z @Z @Z]', 'v := [@A @B @C @D @E @F]', W],
    'p2': ['v :[]@Model [@A @B @C @D @E @F]', None, W1],
    'p3': ['v :[2][3]@Model [@A @B @C @D @E]', None, None],
    'p4': ['v :[2][3]@Model [@A @B @C @D @E @F @Z]', None, None],
}
NOTE = {
    'p1': 'declared with six Z, then assigned the list of pointers A..F: 97 (helper f7)',
    'p2': 'one row: v :[]@Model from the list of six pointers: 97 (the same values, read by v[0]..v[5])',
    'p3': 'refusal: five elements into [2][3]: the words about the form',
    'p4': 'refusal: seven elements into [2][3]: the words about the form',
}
EXPECT = {'p1': '97', 'p2': '97', 'p3': 'refused', 'p4': 'refused'}

def body(form, p):
    decl, assign, ret = STMT[p]
    if form == 'root':
        lines = [decl]
        if assign:
            lines.append(assign)
        lines += ['Pick:', '    x :int', '    return: int', '    of:', '        return: x']
        if ret:
            lines.append('Pick\\of(' + ret + ')')
        return MODELS + '\n' + '\n'.join(lines) + '\n'
    inner = ['        ' + decl]
    if assign:
        inner.append('        ' + assign)
    if ret:
        inner.append('        return: ' + ret)
    head = 'Probe:\n    return: int\n    run:\n'
    text = MODELS + '\n' + head + '\n'.join(inner) + '\n'
    if form == 'letter':
        return text + '\n' + TAIL + '\n'
    return text

cases = ['# case\ttest file\tentry\texpected exit\tnote']
for form in ('root', 'run', 'letter'):
    for p in ('p1', 'p2', 'p3', 'p4'):
        name = 'ar_%s_%s' % (form, p)
        (D / (name + '.lm2')).write_text(body(form, p), encoding='utf-8')
        entry = 'Probe\\run' if form == 'run' else '-'
        cases.append('%s\t%s.lm2\t%s\t%s\t%s: %s' % (name, name, entry, EXPECT[p], form, NOTE[p]))
(D / 'cases.tsv').write_text('\n'.join(cases) + '\n', encoding='utf-8')
print('written: 12 programs and cases.tsv')
