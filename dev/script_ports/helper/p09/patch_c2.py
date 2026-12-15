import io, subprocess
BB = r'C:\Nyasha_Planet\LMX\build2\helper-ports-20261129\p09\build\build'
B = r'C:\Nyasha_Planet\LMX\build2\coder-grammar-20261127\stage-p0a2-fu-02\coder-p0a2f02-feh01\l1trans.exe'
# 1. regenerate the C file cleanly from .lm1
subprocess.run([B, '--unit-root', BB, BB + r'\register_expression_slices_examples.h.lm1', BB + r'\register_expression_slices_examples.lm1.h'], check=True)
subprocess.run([B, '--unit-root', BB, BB + r'\register_expression_slices_examples.lm1', BB + r'\register_expression_slices_examples.c'], check=True)
# 2. insert the trace inside the rs_buf_str definition body
P = BB + r'\register_expression_slices_examples.c'
lines = io.open(P, encoding='utf-8', newline='').read().split('\n')
NL = chr(92) + 'n'
for i, l in enumerate(lines):
    if l.startswith('int rs_buf_str(char **') and i + 1 < len(lines) and lines[i + 1] == '{':
        lines.insert(i + 2, '    fprintf(stderr, "BUFSTR text=%p len=%zu' + NL + '", (void*) l2_p1_3_text, *l2_p1_1_len);')
        break
else:
    raise SystemExit('definition not found')
io.open(P, 'w', encoding='utf-8', newline='').write('\n'.join(lines))
print('patched inside body')
