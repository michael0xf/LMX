import io, subprocess
BB = r'C:\Nyasha_Planet\LMX\build2\helper-ports-20261129\p09\build\build'
B = r'C:\Nyasha_Planet\LMX\build2\coder-grammar-20261127\stage-p0a2-fu-02\coder-p0a2f02-feh01\l1trans.exe'
subprocess.run([B, '--unit-root', BB, BB + r'\register_expression_slices_examples.h.lm1', BB + r'\register_expression_slices_examples.lm1.h'], check=True)
subprocess.run([B, '--unit-root', BB, BB + r'\register_expression_slices_examples.lm1', BB + r'\register_expression_slices_examples.c'], check=True)
P = BB + r'\register_expression_slices_examples.c'
lines = io.open(P, encoding='utf-8', newline='').read().split('\n')
# find the rs_run definition body range
start = end = None
for i, l in enumerate(lines):
    if l.startswith('int rs_run(char *') and i + 1 < len(lines) and lines[i + 1] == '{':
        start = i + 2
        break
j = start
while j < len(lines) and lines[j] != '}':
    j += 1
end = j
NL = chr(92) + 'n'
cnt = 0
out = []
step = 0
for i, l in enumerate(lines):
    if start <= i < end:
        out.append(l)
        if ('rs_buf_str(' in l or 'rs_csv_row(' in l or 'rs_compare_or_write(' in l or 'rs_buf_put(' in l) and '=' in l:
            step += 1
            out.append('    fprintf(stderr, "RS step ' + str(step) + NL + '");')
            out.append('    fflush(stderr);')
            cnt += 1
    else:
        out.append(l)
io.open(P, 'w', encoding='utf-8', newline='').write('\n'.join(out))
print('rs_run steps marked:', cnt, 'body lines', start, '..', end)
