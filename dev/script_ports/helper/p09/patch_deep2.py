import io, subprocess, re
BB = r'C:\Nyasha_Planet\LMX\build2\helper-ports-20261129\p09\build\build'
B = r'C:\Nyasha_Planet\LMX\build2\coder-grammar-20261127\stage-p0a2-fu-02\coder-p0a2f02-feh01\l1trans.exe'
subprocess.run([B, '--unit-root', BB, BB + r'\register_expression_slices_examples.h.lm1', BB + r'\register_expression_slices_examples.lm1.h'], check=True)
subprocess.run([B, '--unit-root', BB, BB + r'\register_expression_slices_examples.lm1', BB + r'\register_expression_slices_examples.c'], check=True)
P = BB + r'\register_expression_slices_examples.c'
t = io.open(P, encoding='utf-8', newline='').read()
NL = chr(92) + 'n'

m = re.search(r'int rs_buf_put\(char \*\* (l2_p0_0_data), size_t \* (l2_p0_1_len), size_t \* (l2_p0_2_cap), char \* (l2_p0_3_text), size_t (l2_p0_4_n)\)\s*\{', t)
assert m, 'buf_put not found'
d, l, c, x, nn = m.group(1), m.group(2), m.group(3), m.group(4), m.group(5)
trace = (
    '    fprintf(stderr, "BPUT data=%p len=%zu cap=%zu text=%p n=%zu' + NL + '",'
    ' (void*)(*' + d + '), *' + l + ', *' + c + ', (void*)' + x + ', ' + nn + ');'
    ' fflush(stderr);\n'
)
t = t[:m.end()] + trace + t[m.end():]

m2 = re.search(r'l2_t141 = rs_buf_put\(l2_t136, l2_t137, l2_t138, l2_t139, l2_t140\);', t)
assert m2, 'head buf_put call not found'
line_start = t.rfind('\n', 0, m2.start()) + 1
trace2 = (
    '    fprintf(stderr, "HEADCALL strlen(head)=%zu head_len=%zu' + NL + '",'
    ' strlen(l2_q53_head), l2_q54_head_len); fflush(stderr);\n'
)
t = t[:line_start] + trace2 + t[line_start:]

for var in ['l2_t128', 'l2_t131']:
    idx = t.find(var + ' = txt_ndup(')
    if idx >= 0:
        line_end = t.find('\n', idx)
        tr = '\n    fprintf(stderr, "TR ndup ' + var + '=%p' + NL + '", (void*)' + var + '); fflush(stderr);'
        t = t[:line_end] + tr + t[line_end:]

io.open(P, 'w', encoding='utf-8', newline='').write(t)
print('deep2 traces inserted')
