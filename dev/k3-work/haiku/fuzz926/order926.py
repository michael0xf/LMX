"""Two copies of the product's C of program 926 that differ only in the order of the two calls in the initialisation of v0 (method C4, the
interpreter's I4\\f): v0 = C0_f(record 719) ^ (C3_f(record 722, p2) ? (p2 & 0) : (p2 - p2)). C leaves the order of the two calls open;
left-first computes C0_f first, right-first computes the conditional first. Nothing else in the C changes (the line is split in two).
Usage: python3 -I -B order926.py <product lmx.c> <left-first out.c> <right-first out.c>
"""
import sys

src_path, left_out, right_out = sys.argv[1:4]
raw = open(src_path, 'rb').read().decode('latin-1')
lines = raw.split('\n')
prefix = '    int v0 = '
sep = ' ^ ((((((l_lm_program__C3_C3_f_7aa6e89321d4c47b'
hits = [i for i, text in enumerate(lines) if text.startswith(prefix + '((l_lm_program__C0_C0_f_16270f25079bb7e1(') and sep in text]
assert len(hits) == 1, hits
i = hits[0]
text = lines[i]
assert text.count(sep) == 1
cut = text.index(sep)
left = text[len(prefix):cut]
rest = text[cut + len(' ^ '):]
assert rest.endswith(';'), rest[-20:]
right = rest[:-1]
first = [
    '    int v0_left = ' + left + ';',
    '    int v0 = v0_left ^ ' + right + ';',
]
second = [
    '    int v0_right = ' + right + ';',
    '    int v0 = ' + left + ' ^ v0_right;',
]


def write(path, replacement):
    new = lines[:i] + replacement + lines[i + 1:]
    with open(path, 'wb') as f:
        f.write('\n'.join(new).encode('latin-1'))


write(left_out, first)
write(right_out, second)
print('line', i + 1, 'left operand', len(left), 'characters; right operand', len(right), 'characters')
