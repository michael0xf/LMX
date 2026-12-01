import io, subprocess
BB = r'C:\Nyasha_Planet\LMX\build2\helper-ports-20261129\p09\build\build'
B = r'C:\Nyasha_Planet\LMX\build2\coder-grammar-20261127\stage-p0a2-fu-02\coder-p0a2f02-feh01\l1trans.exe'
subprocess.run([B, '--unit-root', BB, BB + r'\register_expression_slices_examples.h.lm1', BB + r'\register_expression_slices_examples.lm1.h'], check=True)
subprocess.run([B, '--unit-root', BB, BB + r'\register_expression_slices_examples.lm1', BB + r'\register_expression_slices_examples.c'], check=True)
P = BB + r'\register_expression_slices_examples.c'
t = io.open(P, encoding='utf-8', newline='').read()
NL = chr(92) + 'n'
lines = t.split('\n')
for i, l in enumerate(lines):
    if l.startswith('int rs_rstrip_ws(char *') and i + 1 < len(lines) and lines[i + 1] == '{':
        # entry trace
        lines.insert(i + 2, '    fprintf(stderr, "RSTRIP n=%zu text[0]=%d' + NL + '", n, (int)(unsigned char)text[0]);')
        lines.insert(i + 3, '    fflush(stderr);')
        # exit trace: before the return 0 that closes the function
        for j in range(i, min(i + 40, len(lines))):
            if lines[j] == '    return: 0':
                pass
        break
# find the generated exit of out_len assignment to print keep: the L2 line
# `out_len[0] := keep` becomes `*l2_p2_2_out_len = keep;`
for i, l in enumerate(lines):
    if 'l2_p2_2_out_len' in l and '=' in l and 'keep' in l:
        lines.insert(i + 1, '    fprintf(stderr, "RSTRIP keep=%zu' + NL + '", keep);')
        lines.insert(i + 2, '    fflush(stderr);')
        break
io.open(P, 'w', encoding='utf-8', newline='').write('\n'.join(lines))
print('rstrip traces inserted')
