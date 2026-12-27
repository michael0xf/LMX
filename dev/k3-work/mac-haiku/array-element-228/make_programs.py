#!/usr/bin/env python3
# make_programs.py (mac-haiku, 27 December 2026): the element matrix for kernel 228 — `source[index]` through `source :@`, and
# `target[index] := value` — as 31 programs with their interpreter twins; the expectations go to EXPECTED.tsv.
# Run from the repository root: python3 -B dev/k3-work/mac-haiku/array-element-228/make_programs.py
import pathlib

M = pathlib.Path('dev/k3-work/mac-haiku/array-element-228')
P, TW = M / 'programs', M / 'twins'
P.mkdir(parents=True, exist_ok=True)
TW.mkdir(parents=True, exist_ok=True)

# element type: (four values, three values, the value written, check o0 and o2 of the three, the check of the written value, read answer)
TYPES = {
    'int':      ('[10 20 37 40]', '[5 6 7]', '40', 5, 7, 40, 37),
    'byte':     ('[10 20 37 40]', '[5 6 7]', '40', 5, 7, 40, 37),
    'short':    ('[10 20 37 40]', '[5 6 7]', '40', 5, 7, 40, 37),
    'longlong': ('[10 20 37 40]', '[5 6 7]', '40', 5, 7, 40, 37),
    'size_t':   ('[10 20 37 40]', '[5 6 7]', '40', 5, 7, 40, 37),
    'float':    ('[10.0 20.0 37.0 40.0]', '[5.0 6.0 7.0]', '40.0', 5, 7, 40, 37),
    'double':   ('[10.0 20.0 37.0 40.0]', '[5.0 6.0 7.0]', '40.0', 5, 7, 40, 37),
    'char':     ('"abz"', '"abc"', '122', 97, 99, 122, 122),
}

READ = r'''Get:
    source :@
    int: index
    return: {T}
    read:
        return: source[index]
Probe:
    return: int
    run:
        a :[]{T} {LIT}
        x :{T} Get\read(@a 2)
        return: (cast: (int) x)
end: Probe
'''

WRITE = r'''Set:
    target :@
    int: index
    {T}: value
    return: int
    at:
        target[index] := value
        return: 0
Probe:
    return: int
    run:
        a :[]{T} {LIT3}
        v :{T} {NEW}
        Set\at(@a 1 v)
        return: 10 * ((cast: (int) ((cast: (int) a[0]) = {O0})) + 2 * (cast: (int) ((cast: (int) a[2]) = {O2}))) + (cast: (int) ((cast: (int) a[1]) = {NV}))
end: Probe
'''

BREAD = r'''Get:
    source :@
    int: index
    return: int
    read:
        return: source[index]
Probe:
    return: int
    run:
        a :[]int [10 20 37 40]
        return: Get\read(@a {IDX})
end: Probe
'''

BWRITE = r'''Set:
    target :@
    int: index
    int: value
    return: int
    at:
        target[index] := value
        return: 0
Probe:
    return: int
    run:
        a :[]int [5 6 7]
        Set\at(@a {IDX} 40)
        return: (cast: (int) a[0])
end: Probe
'''

D_ADDRESS_INTO_INT = r'''Set:
    target :@
    int: index
    @int: value
    return: int
    at:
        target[index] := value
        return: 0
Probe:
    return: int
    run:
        a :[]int [5 6 7]
        x :int 9
        Set\at(@a 1 @x)
        return: 0
end: Probe
'''

D_NUMBER_INTO_POINTERS = r'''Set:
    target :@
    int: index
    int: value
    return: int
    at:
        target[index] := value
        return: 0
Probe:
    return: int
    run:
        x :int 9
        y :int 37
        a :[]@ [@x @y]
        Set\at(@a 1 40)
        return: 0
end: Probe
'''

E_POINTERS = r'''Get:
    source :@
    int: index
    return: @
    read:
        return: source[index]
Probe:
    return: int
    run:
        x :int 8
        y :int 37
        a :[]@ [@x @y]
        p :@int Get\read(@a 1)
        return: p@
end: Probe
'''

E_POINTERS_INT = r'''Get:
    source :@
    int: index
    return: @
    read:
        return: source[index]
Probe:
    return: int
    run:
        x :int 8
        y :int 37
        a :[]@int [@x @y]
        p :@int Get\read(@a 1)
        return: p@
end: Probe
'''

E_STRUCTURE = r'''Rec:
    first :int 8
    second :int 37
Get:
    source :@
    int: index
    return: Rec
    read:
        return: source[index]
Probe:
    return: int
    run:
        r0 :Rec
        r1 :Rec
        a :[]Rec [r0 r1]
        x :Rec Get\read(@a 1)
        return: x\second
end: Probe
'''

E_BIGINT = r'''Get:
    source :@
    int: index
    return: bigint
    read:
        return: source[index]
Probe:
    return: int
    run:
        a :[]bigint [5 37 7]
        x :bigint Get\read(@a 1)
        return: (cast: (int) x)
end: Probe
'''

COPY = r'''Copy:
    source :@
    target :@
    int: count
    return: int
    all:
        i :int 0
        while: i < count
            target[i] := source[i]
            i := i + 1
        return: 0
Probe:
    return: int
    run:
        a :[]{SRC} {SRCLIT}
        b :[]{DST} [0 0 0]
        Copy\all(@a @b 3)
        return: {FLAGS}
end: Probe
'''


def fill(template, **kwargs):
    for key, value in kwargs.items():
        template = template.replace('{' + key + '}', str(value))
    return template


def copy_flags(values):
    # 1, 2, 4: the three target elements are right; 8, 16, 32: the three source elements are unchanged; 63 is all right
    parts = [f'{2 ** i} * (cast: (int) ((cast: (int) b[{i}]) = {v}))' for i, v in enumerate(values)]
    parts += [f'{8 * 2 ** i} * (cast: (int) ((cast: (int) a[{i}]) = {v}))' for i, v in enumerate(values)]
    return ' + '.join(parts)


items = []
for t, (lit4, lit3, new, o0, o2, nv, rd) in TYPES.items():
    items.append((f'R_{t}', f'read: index 2 of a []{t} {lit4} is {rd}; the neighbours 20 and 40 would be wrong answers',
                  rd, fill(READ, T=t, LIT=lit4)))
    items.append((f'W_{t}', f'write: index 1 of a []{t} {lit3} takes {new}; 31 = 10 * (a[0] and a[2] unchanged) + a[1] written',
                  31, fill(WRITE, T=t, LIT3=lit3, NEW=new, O0=o0, O2=o2, NV=nv)))
items += [
    ('B_read_neg', 'read at index -1 of a []int of four: a stop with words is expected', 'stop', fill(BREAD, IDX='-1')),
    ('B_read_len', 'read at index 4, the length of the four: a stop with words is expected', 'stop', fill(BREAD, IDX='4')),
    ('B_write_neg', 'write at index -1 into a []int of three: a stop with words is expected', 'stop', fill(BWRITE, IDX='-1')),
    ('B_write_len', 'write at index 3, the length of the three: a stop with words is expected', 'stop', fill(BWRITE, IDX='3')),
    ('D_address_into_int', 'an address written into a []int element: refusal with words is expected', 'refusal', D_ADDRESS_INTO_INT),
    ('D_number_into_pointers', 'a number written into a []@ element: refusal with words is expected', 'refusal', D_NUMBER_INTO_POINTERS),
    ('E_pointers', 'read of a []@ element, dereferenced: 37; the neighbour 8 would be a wrong answer', 37, E_POINTERS),
    ('E_pointers_int', 'read of a []@int element, dereferenced: 37', 37, E_POINTERS_INT),
    ('E_structure', 'read of a []Rec element (a Structure), its second field: 37', 37, E_STRUCTURE),
    ('E_bigint', 'read of a []bigint element: 37', 37, E_BIGINT),
    ('C_int_to_int', 'copy loop target[i] := source[i], []int into []int: 63 = the three copied and the source unchanged',
     63, fill(COPY, SRC='int', SRCLIT='[5 6 7]', DST='int', FLAGS=copy_flags([5, 6, 7]))),
    ('C_int_to_longlong', 'copy loop, []int into []longlong: 63 = the three copied and the source unchanged',
     63, fill(COPY, SRC='int', SRCLIT='[5 6 7]', DST='longlong', FLAGS=copy_flags([5, 6, 7]))),
    ('C_char_to_int', 'copy loop, []char "abc" into []int: 63 = the three codes 97, 98, 99 copied and the source unchanged',
     63, fill(COPY, SRC='char', SRCLIT='"abc"', DST='int', FLAGS=copy_flags([97, 98, 99]))),
    ('K_read_declared', 'control: the read of R_int with the declared type source :[]int (not :@): 37',
     37, fill(READ, T='int', LIT='[10 20 37 40]').replace('source :@', 'source :[]int')),
    ('K_write_declared', 'control: the write of W_int with the declared type target :[]int (not :@): 31',
     31, fill(WRITE, T='int', LIT3='[5 6 7]', NEW='40', O0=5, O2=7, NV=40).replace('target :@', 'target :[]int')),
]

items += [
    ('K_read_value', 'control: the read with the declared source :[]int and the plain array actual a (no @): 37', 37,
     fill(READ, T='int', LIT='[10 20 37 40]').replace('source :@', 'source :[]int').replace(r'Get\read(@a 2)', r'Get\read(a 2)')),
    ('K_write_value', 'control: the write with the declared target :[]int and the plain array actual a (no @): 30 (an own array of the call: the write is not seen by the caller, LMX_semantics 17.2)', 30,
     fill(WRITE, T='int', LIT3='[5 6 7]', NEW='40', O0=5, O2=7, NV=40).replace('target :@', 'target :[]int').replace(r'Set\at(@a 1 v)', r'Set\at(a 1 v)')),
]
items += [
    ('K_write_pointer', 'control: the write through the pointer input target :@[]int, called with @a: 31 and a[1] = 40 (LMX_semantics 17.2: a pointer input refers to a shared target)', 31,
     fill(WRITE, T='int', LIT3='[5 6 7]', NEW='40', O0=5, O2=7, NV=40).replace('target :@', 'target :@[]int')),
]
expected_lines = ['program\texpected']
for name, note, exp, text in items:
    (P / f'{name}.lm2').write_text(f'# {note}\n' + text, encoding='utf-8', newline='\n')
    twin = '\n'.join(line for line in text.split('\n') if not line.startswith('end: '))
    (TW / f'{name}.lm3').write_text(f'# {note}\n' + twin, encoding='utf-8', newline='\n')
    expected_lines.append(f'{name}\t{exp}')
(M / 'EXPECTED.tsv').write_text('\n'.join(expected_lines) + '\n', encoding='utf-8', newline='\n')
print('programs:', len(items), 'twins:', len(items))
