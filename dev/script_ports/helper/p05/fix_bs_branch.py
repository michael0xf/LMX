import io
P = r'C:\Nyasha_Planet\LMX\build2\helper-ports-20261129\part\register_examples_common.lm2'
BS = chr(92)
NL = chr(10)
t = io.open(P, encoding='utf-8', newline='').read()
lines = t.split(NL)
old = '            if: rs_buf_str(out, len, cap, "' + BS*2 + '") != 0'
new = '            if: rs_buf_str(out, len, cap, "' + BS*4 + '") != 0'
hits = [i for i, l in enumerate(lines) if l == old]
print('hits at lines', [h+1 for h in hits])
assert len(hits) == 1, 'expected exactly one occurrence of the 2-backslash branch'
lines[hits[0]] = new
io.open(P, 'w', encoding='utf-8', newline='').write(NL.join(lines))
# verify
v = io.open(P, encoding='utf-8', newline='').read().split(NL)
print('line', hits[0]+1, 'now:', repr(v[hits[0]]))
for j in range(hits[0]-1, hits[0]+2):
    print(j+1, repr(v[j]))
