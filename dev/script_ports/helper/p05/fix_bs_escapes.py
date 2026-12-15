import io
P = r'C:\Nyasha_Planet\LMX\build2\helper-ports-20261129\part\register_examples_common.lm2'
BS = chr(92)
NL = chr(10)
t = io.open(P, encoding='utf-8', newline='').read()
lines = t.split(NL)
# inside rs_jstr_encode the short escapes must emit TWO chars: backslash + letter
# so the L2 literal bytes need double backslash (C sees \\b etc.)
pairs = [
    ('            if: rs_buf_str(out, len, cap, "' + BS + 'b") != 0',
     '            if: rs_buf_str(out, len, cap, "' + BS*2 + 'b") != 0'),
    ('            if: rs_buf_str(out, len, cap, "' + BS + 't") != 0',
     '            if: rs_buf_str(out, len, cap, "' + BS*2 + 't") != 0'),
    ('            if: rs_buf_str(out, len, cap, "' + BS + 'n") != 0',
     '            if: rs_buf_str(out, len, cap, "' + BS*2 + 'n") != 0'),
    ('            if: rs_buf_str(out, len, cap, "' + BS + 'f") != 0',
     '            if: rs_buf_str(out, len, cap, "' + BS*2 + 'f") != 0'),
    ('            if: rs_buf_str(out, len, cap, "' + BS + 'r") != 0',
     '            if: rs_buf_str(out, len, cap, "' + BS*2 + 'r") != 0'),
]
fixed = 0
for i, l in enumerate(lines):
    for old, new in pairs:
        if l == old:
            lines[i] = new
            fixed += 1
            print('fixed line', i + 1, '->', repr(new.strip()))
print('total fixed:', fixed)
assert fixed == 5, 'expected exactly 5 short-escape branches'
io.open(P, 'w', encoding='utf-8', newline='').write(NL.join(lines))
# verify: dump the whole escape ladder of rs_jstr_encode
start = next(i for i, l in enumerate(lines) if l.startswith('fn: rs_jstr_encode '))
for j in range(start, start + 70):
    if BS in lines[j]:
        print(j + 1, repr(lines[j]))
