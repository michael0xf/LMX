# dev/k3-work/haiku/translator-matrix/gen_types.py (haiku, 22 December 2026): the third matrix, the TYPES among themselves
# (opus, 22 December): the types char, uchar, short, uint, long, longlong, ulonglong, float in place of int, and pairs of
# DIFFERENT types in one operation. The expected value of every cell is computed here by the C99 rules before any run:
# the common TYPE of the pair (the usual arithmetic conversions, C99 6.3.1.8), then the value in that TYPE, then the
# conversion into the place (a cell prints an int: the low 32 bits, html/LMX_semantics :209).
#   python -I -B gen_types.py <folder for the cells> <folder for the manifest> <file for the explanations>
import io
import os
import struct
import sys

# name: (bits, signed, kind) on the LP64 platform of the tests; kind 'i' integer, 'f' floating
TYPES = {
    'char': (8, True, 'i'), 'uchar': (8, False, 'i'), 'short': (16, True, 'i'),
    'int': (32, True, 'i'), 'uint': (32, False, 'i'), 'long': (64, True, 'i'),
    'longlong': (64, True, 'i'), 'ulonglong': (64, False, 'i'),
    'float': (32, True, 'f'), 'double': (64, True, 'f'),
}
RANK = {'int': 1, 'uint': 1, 'long': 2, 'longlong': 3, 'ulonglong': 3}
FAMILY_TYPES = ['char', 'uchar', 'short', 'uint', 'long', 'longlong', 'ulonglong', 'float']
PAIRS = [('int', 'uint'), ('uint', 'longlong'), ('int', 'double'), ('char', 'char'), ('float', 'double')]
OPS = ['+', '-', '*', '/', '%', '<', '=', '&', '<<', '?:']
OPNAME = {'+': 'add', '-': 'sub', '*': 'mul', '/': 'div', '%': 'mod', '<': 'lt', '=': 'eq', '&': 'and', '<<': 'shl', '?:': 'cond'}
INT_ONLY = {'%', '&', '<<'}
COLS = ['V', 'F', 'L']  # a local, a field of the graph, a literal of the type (the operand columns)
OPA, OPB = 6, 4


def promote(t):
    return 'int' if t in ('char', 'uchar', 'short') else t


def common(t1, t2):
    """the common TYPE of a pair (C99 6.3.1.8) for the TYPES of this matrix"""
    if 'double' in (t1, t2):
        return 'double'
    if 'float' in (t1, t2):
        return 'float'
    a, b = promote(t1), promote(t2)
    if a == b:
        return a
    sa, sb = TYPES[a][1], TYPES[b][1]
    if sa == sb:
        return a if RANK[a] >= RANK[b] else b
    u, s = (a, b) if not sa else (b, a)
    if RANK[u] >= RANK[s]:
        return u
    if TYPES[s][0] > TYPES[u][0]:
        return s
    raise ValueError('no unsigned counterpart in this matrix: %s %s' % (t1, t2))


def wrap(v, t):
    """the integer conversion: the low bits in two's complement"""
    bits, signed, _ = TYPES[t]
    m = 1 << bits
    v %= m
    if signed and v >= (m >> 1):
        v -= m
    return v


def to_float(v, t):
    if t == 'float':
        return struct.unpack('f', struct.pack('f', float(v)))[0]
    return float(v)


def convert(v, src, dst):
    if dst == src:
        return v
    if TYPES[dst][2] == 'f':
        return to_float(v, dst)
    if TYPES[src][2] == 'f':
        assert abs(v) < (1 << (TYPES[dst][0] - 1)), 'a float out of the integer range is undefined in C'
        return wrap(int(v), dst)  # truncation toward zero
    return wrap(v, dst)


def trunc_div(a, b):
    q = abs(a) // abs(b)
    return q if (a >= 0) == (b >= 0) else -q


def expr(op, ta, a, tb, b):
    """the value and the TYPE of `a op b`; a and b are values of the TYPES ta and tb"""
    if op in ('<', '=', '<=', '>', '>=', '!='):
        c = common(ta, tb)
        x, y = convert(a, ta, c), convert(b, tb, c)
        r = {'<': x < y, '=': x == y, '<=': x <= y, '>': x > y, '>=': x >= y, '!=': x != y}[op]
        return (1 if r else 0), 'int'
    if op == '<<':
        t = promote(ta)
        assert TYPES[t][2] == 'i' and 0 <= b < TYPES[t][0]
        return wrap(convert(a, ta, t) << b, t), t
    c = common(ta, tb)
    x, y = convert(a, ta, c), convert(b, tb, c)
    if TYPES[c][2] == 'f':
        if op == '+':
            r = x + y
        elif op == '-':
            r = x - y
        elif op == '*':
            r = x * y
        elif op == '/':
            r = x / y
        else:
            raise ValueError('operator %s is not for a floating operand' % op)
        return to_float(r, c), c
    if op == '+':
        r = x + y
    elif op == '-':
        r = x - y
    elif op == '*':
        r = x * y
    elif op == '/':
        r = trunc_div(x, y)
    elif op == '%':
        r = x - y * trunc_div(x, y)
    elif op == '&':
        r = x & y
    else:
        raise ValueError(op)
    return wrap(r, c), c


def printed(v, t):
    """the value a cell prints: the int conversion of the value (the low bits)"""
    return convert(v, t, 'int')


def lit(v, t):
    """a literal of the TYPE t in LMX: a conversion written as cast: (opus, 22 December): (cast: (char) 6), not (char) 6"""
    return '(cast: (%s) %s)' % (t, repr(v) if TYPES[t][2] == 'f' else str(v))


def program(key, col, t1, v1, t2, v2, op, body_return):
    """the LMX program of one cell: the operands as the column gives them, then the return of the expression"""
    lines = ['# matrix cell %s: the types %s and %s, operator %s, operand column %s; generated by gen_types.py' % (key, t1, t2, op, col)]
    holder = []
    if col == 'F':
        holder = ['    holder:', '        fa :%s %s' % (t1, repr(v1) if TYPES[t1][2] == 'f' else v1),
                  '        fb :%s %s' % (t2, repr(v2) if TYPES[t2][2] == 'f' else v2)]
    lines += ['Cell:', '    import: @layout', '    return: int'] + holder
    lines += ['    getA:', '        return: int', '        value:', '            return: 6',
              '    id:', '        ida :int', '        return: int', '        form:', '            return: ida']
    lines += ['    calc:']
    ind = '        '
    if col == 'V':
        lines += [ind + 'opa :%s %s' % (t1, repr(v1) if TYPES[t1][2] == 'f' else v1),
                  ind + 'opb :%s %s' % (t2, repr(v2) if TYPES[t2][2] == 'f' else v2)]
    lines += [ind + body_return]
    lines += ['    run:', '        value :int Cell\\calc()',
              '        Platform\\text_code\\line("matrix value" value)', '        return: 0', '']
    return '\n'.join(lines)


def operand_names(col, t1, t2):
    if col == 'V':
        return 'opa', 'opb'
    if col == 'F':
        return 'Cell\\holder\\fa', 'Cell\\holder\\fb'
    return lit(OPA, t1), lit(OPB, t2)  # L: a cast literal of each operand's TYPE


def body_for(op, col, t1, t2):
    a, b = operand_names(col, t1, t2)
    if op == '?:':
        return 'return: (%s) ? %s : %s' % (a, a, b)
    return 'return: %s %s %s' % (a, op, b)


HARD = [
    ('1. -1 < 1U', ['m :int -1', 'u :uint 1U', 'return: m < u'], 0,
     'the pair int, uint: the common TYPE is uint (equal rank, unsigned); m = -1 becomes 4294967295U; 4294967295U < 1U is false (both operands are declared places: a bare number is open, html/LMX_semantics :181)'),
    ('2. char + char past 127', ['c1 :char 100', 'c2 :char 100', 'return: c1 + c2'], 200,
     'both promote to int: 100 + 100 = 200 in int, no wrap; the return gives int'),
    ('3. uint - uint below 0 into a longlong', ['u1 :uint 3U', 'u2 :uint 5U', 'l :longlong u1 - u2', 'return: l'], -2,
     'uint 3U - 5U wraps to 4294967294U; the conversion into longlong keeps 4294967294; the print of the int conversion (low 32 bits) is -2'),
    ('4. 1U << 31 << 1', ['return: 1U << 31 << 1'], 0,
     'the type of a shift is the promoted left operand (uint): 1U << 31 = 2147483648U; then << 1 wraps to 0'),
    ('5. int / uint, negative left side', ['a :int -7', 'b :uint 2U', 'return: a / b'], 2147483644,
     'the common TYPE is uint: -7 becomes 4294967289U; 4294967289U / 2U = 2147483644 (truncation toward zero)'),
    ('6. (uchar) 200 + (uchar) 100 into a uchar', ['u :uchar (cast: (uchar) 200) + (cast: (uchar) 100)', 'return: u'], 44,
     'both promote to int: 300; the conversion into uchar keeps 300 mod 256 = 44'),
    ('7. 3000000000U into an int', ['i :int 3000000000U', 'return: i'], -1294967296,
     'the conversion of uint 3000000000 into int keeps the low 32 bits read as signed: 3000000000 - 4294967296 = -1294967296'),
    ('8. float against the double 0.1', ['f :float 0.1', 'd :double 0.1', 'return: f = d'], 0,
     'the common TYPE is double: the float f is 0.100000001490116119... (float rounding); it is not the double d = 0.1; the equality is 0 (both operands are declared places)'),
    ('9. c ? -1 : 1U compared with 0 (c = 1)', ['c :int 1', 'm :int -1', 'u :uint 1U', 'return: (c ? m : u) < 0'], 0,
     'the conditional has the common TYPE uint: m = -1 becomes 4294967295U; compared with 0 (converted to uint): 4294967295U < 0 is false; the value 0'),
    ('10. ulonglong past 2^53 into a double and back', ['x :ulonglong 9007199254740993', 'd :double x', 'y :ulonglong d', 'return: y = x'], 0,
     'the ulonglong 2^53 + 1 converts to double as 2^53 (round to even); back to ulonglong it is 2^53, which differs from 2^53 + 1: the equality is 0'),
]


def hard_program(key, body, label):
    lines = ['# hard cell %s; generated by gen_types.py' % label, 'Cell:', '    import: @layout', '    return: int',
             '    holder:', '        fa :int 6', '        fb :int 4', '    getA:', '        return: int', '        value:', '            return: 6',
             '    id:', '        ida :int', '        return: int', '        form:', '            return: ida',
             '    calc:']
    lines += ['        ' + b for b in body]
    lines += ['    run:', '        value :int Cell\\calc()',
              '        Platform\\text_code\\line("matrix value" value)', '        return: 0', '']
    return '\n'.join(lines)


def main():
    cells_dir, manifest_dir, explain_path = sys.argv[1], sys.argv[2], sys.argv[3]
    os.makedirs(cells_dir, exist_ok=True)
    os.makedirs(manifest_dir, exist_ok=True)
    man, explain = [], []
    n = 0
    # family 1: each type in place of int (both operands of the type)
    for t in FAMILY_TYPES:
        for op in OPS:
            for col in COLS:
                key = 'type_%s_%s_%s' % (t, OPNAME[op], col)
                if TYPES[t][2] == 'f' and (op in INT_ONLY):
                    man.append((key, col, '', '', 'NA')); continue
                v1, v2 = (OPA, OPB) if TYPES[t][2] == 'i' else (float(OPA), float(OPB))
                if op == '?:':
                    rt, val = t, convert(v1, t, t)
                    rule = 'the conditional (a) ? a : b with both TYPE %s: the value a = %s' % (t, v1)
                else:
                    val, rt = expr(op, t, v1, t, v2)
                    rule = 'the common TYPE of %s and %s is %s; the value %s' % (t, t, rt, val)
                shown = printed(val, rt)
                sub = key
                os.makedirs(os.path.join(cells_dir, sub), exist_ok=True)
                io.open(os.path.join(cells_dir, sub, 'cell.lm2'), 'w', encoding='utf-8', newline='\n').write(
                    program(key, col, t, v1, t, v2, op, body_for(op, col, t, t)))
                n += 1
                man.append((key, col, str(shown), sub + '/cell.lm2', 'RUN'))
                explain.append((key, col, '%s; the print converts it to int: %s' % (rule, shown)))
    # family 2: pairs of different types in one operation
    for ta, tb in PAIRS:
        for op in OPS:
            for col in COLS:
                key = 'pair_%s_%s_%s_%s' % (ta, tb, OPNAME[op], col)
                if op in INT_ONLY and ('float' in (ta, tb) or 'double' in (ta, tb)):
                    man.append((key, col, '', '', 'NA')); continue
                v1, v2 = (OPA, OPB) if TYPES[ta][2] == 'i' else (float(OPA), float(OPB))
                w2 = v2 if TYPES[tb][2] == 'f' else v2
                if op == '?:':
                    c = common(ta, tb)
                    val, rt = convert(v1, ta, c), c
                    rule = 'the conditional: the common TYPE of %s and %s is %s; the value a in %s' % (ta, tb, c, c)
                else:
                    val, rt = expr(op, ta, v1, tb, w2)
                    rule = 'the common TYPE of %s and %s is %s; the value %s' % (ta, tb, rt, val)
                shown = printed(val, rt)
                os.makedirs(os.path.join(cells_dir, key), exist_ok=True)
                io.open(os.path.join(cells_dir, key, 'cell.lm2'), 'w', encoding='utf-8', newline='\n').write(
                    program(key, col, ta, v1, tb, w2, op, body_for(op, col, ta, tb)))
                n += 1
                man.append((key, col, str(shown), key + '/cell.lm2', 'RUN'))
                explain.append((key, col, '%s; the print converts it to int: %s' % (rule, shown)))
    # the ten hardest cells: each program and its expected value by the rule (computed by hand here, see the rule text)
    for i, (label, body, shown, rule) in enumerate(HARD, 1):
        key = 'hard%02d' % i
        os.makedirs(os.path.join(cells_dir, key), exist_ok=True)
        io.open(os.path.join(cells_dir, key, 'cell.lm2'), 'w', encoding='utf-8', newline='\n').write(hard_program(key, body, label))
        man.append((key, 'H', str(shown), key + '/cell.lm2', 'RUN'))
        explain.append((key, 'H', '%s | %s | expected printed %s' % (label, rule, shown)))
    io.open(os.path.join(manifest_dir, 'cells.psv'), 'w', encoding='utf-8', newline='\n').write(
        'row|column|expected|file|state\n' + '\n'.join('|'.join(x[:5]) for x in man) + '\n')
    io.open(explain_path, 'w', encoding='utf-8', newline='\n').write(
        'row|column|rule and expected\n' + '\n'.join('%s|%s|%s' % (r, c, t) for r, c, t in explain) + '\n')
    print('cells written', n, 'manifest rows', len(man), 'hard', len(HARD))


if __name__ == '__main__':
    main()
