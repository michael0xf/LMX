#!/usr/bin/env python3
"""mkix2.py OUTDIR (helper, 27 December 2026): the index matrix of p[i] through a pointer, second generator (opus's request, 27 December).

Lists (opus: the pointer, what it holds, the act):
  P  pointer form, nine: the holder (local, input, field) times the kind (`@`, `lmx`, `@Model`)
  T  what it holds, ten: Plain (a Structure of three plain fields), Nested (a Structure with a Structure inside), []int, []double, []char,
     []@, []lmx, [2][3]int, an int (@n), a null pointer
  A  the act, six: read p[i] as int, read a step beyond p[i]\\a, write the int 7, write the double 2.5, write an address (@n), write a text
  I  the index, four: 0, the last, the length (one past), -1

Covering: 90 programs, one per pair of P and T (9 x 10), each taking an act and an index so that the pairs P-A, T-A, P-I, T-I and A-I meet too.

Expected (the rule of the book and opus, 27 December; the verdict is read from the acceptance class):
  REFUSE  a refusal at translation (11), or a stop by words with exit 16, is right. A run that returns 0 or any other exit is WRONG.
  VALUE   a run that returns 0 is right (the program checks its value); any other exit, a fall or C that does not build is WRONG.

Writes OUTDIR/<name>.lm2 and OUTDIR/table.tsv (name, file, entry, expected 0, note) and OUTDIR/expect.tsv (name, P, T, A, I, expected class)."""
import itertools
import os
import sys

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

P = [(h, k) for h in ('local', 'input', 'field') for k in ('@', 'lmx', '@Model')]
T = ['Plain', 'Nested', 'ints', 'doubles', 'chars', 'addrs', 'links', 'grid', 'scalar', 'null']
A = ['read', 'beyond', 'write_int', 'write_double', 'write_address', 'write_text']
I = ['zero', 'last', 'length', 'minus1']

# how many entries each target has: the last index is entries - 1, the length is entries
ENTRIES = {'Plain': 3, 'Nested': 2, 'ints': 6, 'doubles': 4, 'chars': 4, 'addrs': 3, 'links': 3, 'grid': 2, 'scalar': 1, 'null': 1}
INDEX = {'zero': lambda n: '0', 'last': lambda n: str(n - 1), 'length': lambda n: str(n), 'minus1': lambda n: '-1'}


def pointer_text(kind):
    return {'@': '@', 'lmx': 'lmx', '@Model': '@Model'}[kind]


def target_init(t):
    return {'Plain': '@Plain', 'Nested': '@Nested', 'ints': '@values', 'doubles': '@values', 'chars': '@values',
            'addrs': '@values', 'links': '@values', 'grid': '@values', 'scalar': '@n', 'null': '0'}[t]


def target_decl(t):
    return {
        'ints': ['values :[6]int [10 20 30 40 50 60]'],
        'doubles': ['values :[4]double [1.5 2.5 3.5 4.5]'],
        'chars': ['values :[4]char "abcd"'],
        'addrs': ['values :[3]@ [@n @n @n]'],
        'links': ['values :[3]lmx [0 0 0]'],
        'grid': ['values :[2][3]int [[1 2 3] [4 5 6]]'],
        'scalar': [],
        'Plain': [],
        'Nested': [],
        'null': [],
    }[t]


def structures(t):
    """the group members that a Structure target needs, at indent 4 in the program's group"""
    if t == 'Plain':
        return ['    Plain:', '        a :int 1', '        b :int 2', '        c :int 3']
    if t == 'Nested':
        return ['    Nested:', '        head :int 4', '        Inner:', '            x :int 5', '            y :int 6']
    if t in ('Plain',):
        return []
    return []


def model_structure():
    return ['    Model:', '        a :int 1', '        b :int 2', '        c :int 3']


def act_text(act, index, expr, t):
    n = ENTRIES[t]
    i = INDEX[index](n)
    return {
        'read': f'got :int {expr}[{i}]',
        'beyond': f'got :int {expr}[{i}]\\a',
        'write_int': f'{expr}[{i}] := 7',
        'write_double': f'{expr}[{i}] := 2.5',
        'write_address': f'{expr}[{i}] := @n',
        'write_text': f'{expr}[{i}] := "xy"',
    }[act]


def expect(p, t, a, i='zero'):
    """REFUSE or VALUE. The rule: a bare `@` has no TYPE to index by (every case refuses or stops); lmx and @Model over a Structure index its
    entries, which are addresses: an address is written as a value at an index that is in the entries (zero, last), a number is refused, a scalar
    entry stopped by words; an index beyond the entries (length, minus1) stops by words whatever the act; the other targets refuse or stop by
    words."""
    kind = p[1]
    if kind == '@':
        return 'REFUSE'
    if t in ('Plain', 'Nested'):
        if a == 'write_address' and i in ('zero', 'last'):
            return 'VALUE'
        return 'REFUSE'
    return 'REFUSE'


def program(p, t, a, index, holder_only=False):
    holder, kind = p
    ptr = pointer_text(kind)
    lines = ['Probe:']
    if t in ('Plain', 'Nested'):
        lines += structures(t)
    if kind == '@Model' or kind == 'lmx':
        pass
    if kind == '@Model':
        lines += model_structure()
    if holder == 'input':
        lines += ['    check:', f'        p :{ptr}', '        return: int', '        run:']
        lines.append('            n :int 9')
        lines.append('            ' + act_text(a, index, 'p', t))
        lines.append('            return: 0')
        lines += ['    return: int', '    run:']
        lines.append('        n :int 9')
        for d in target_decl(t):
            lines.append('        ' + d)
        arg ={'null': '0'}.get(t, target_init(t)) if t not in ('Plain', 'Nested') else target_init(t)
        lines.append(f'        return: Probe\\check\\run({arg})')
        return '\n'.join(lines) + '\n'
    if holder == 'field':
        lines += ['    Holder:', f'        p :{ptr} 0', '    return: int', '    run:']
    else:
        lines += ['    return: int', '    run:']
    lines.append('        n :int 9')
    for d in target_decl(t):
        lines.append('        ' + d)
    expr ='Holder\\p' if holder == 'field' else 'p'
    if holder == 'field':
        lines.append(f'        Holder\\p := {target_init(t)}')
    else:
        lines.append(f'        p :{ptr} {target_init(t)}')
    lines.append('        ' + act_text(a, index, expr, t))
    lines.append('        return: 0')
    return '\n'.join(lines) + '\n'


def cover():
    """greedy pairwise choice: for each (P, T) pair one program; the act and the index are chosen to add new pairs"""
    seen = set()
    chosen = []
    for p, t in itertools.product(P, T):
        best = None
        for a, i in itertools.product(A, I):
            new = {(('P', p), ('A', a)), (('T', t), ('A', a)), (('P', p), ('I', i)), (('T', t), ('I', i)), (('A', a), ('I', i))}
            gain = len(new - seen)
            if best is None or gain > best[0]:
                best = (gain, a, i, new)
        seen |= best[3]
        chosen.append((p, t, best[1], best[2]))
    return chosen


def name(p, t, a, i):
    return f'mx_{p[0]}_{p[1].replace("@", "at").replace("lmx", "lmx")}_{t}_{a}_{i}'


rows = []
expects = []
for p, t, a, i in cover():
    nm = name(p, t, a, i)
    exp = expect(p, t, a, i)
    with open(os.path.join(OUT, nm + '.lm2'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(program(p, t, a, i))
    note = f'{p[0]} holder, pointer {p[1]}; {t}; {a}; index {i}; expected {exp}'
    rows.append((nm, nm + '.lm2', 'Probe\\run', '0', note))
    expects.append((nm, p[0], p[1], t, a, i, exp))
with open(os.path.join(OUT, 'table.tsv'), 'w', encoding='utf-8', newline='\n') as f:
    for r in rows:
        f.write('\t'.join(r) + '\n')
with open(os.path.join(OUT, 'expect.tsv'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('name\tholder\tpointer\ttarget\tact\tindex\texpected\n')
    for e in expects:
        f.write('\t'.join(e) + '\n')
print(f'{len(rows)} programs written to {OUT}; pairs of P and T: {len(P) * len(T)}')
