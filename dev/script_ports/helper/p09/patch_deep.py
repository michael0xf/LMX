import io, subprocess, re
BB = r'C:\Nyasha_Planet\LMX\build2\helper-ports-20261129\p09\build\build'
B = r'C:\Nyasha_Planet\LMX\build2\coder-grammar-20261127\stage-p0a2-fu-02\coder-p0a2f02-feh01\l1trans.exe'
subprocess.run([B, '--unit-root', BB, BB + r'\register_expression_slices_examples.h.lm1', BB + r'\register_expression_slices_examples.lm1.h'], check=True)
subprocess.run([B, '--unit-root', BB, BB + r'\register_expression_slices_examples.lm1', BB + r'\register_expression_slices_examples.c'], check=True)
P = BB + r'\register_expression_slices_examples.c'
t = io.open(P, encoding='utf-8', newline='').read()
NL = chr(92) + 'n'

# 1. rs_buf_put body: trace at entry and at the memcpy.
m = re.search(r'int rs_buf_put\(char \*\* l2_p0_0_data, size_t \* l2_p0_1_len, size_t \* l2_p0_2_cap, char \* l2_p0_3_text, size_t l2_p0_4_n\)\s*\{', t)
assert m, 'buf_put signature not found'
ins_at = m.end()
trace = (
    '    fprintf(stderr, "BPUT enter data=%p len=%zu cap=%zu text=%p n=%zu' + NL + '",'
    ' (void*)(*l2_p0_0_data), *l2_p0_1_len, *l2_p0_2_cap, (void*)l2_p0_3_text, l2_p0_4_n);'
    ' fflush(stderr);\n'
)
t = t[:ins_at] + trace + t[ins_at:]

# 2. before the head buf_str call in rs_run: print head and its strlen.
m2 = re.search(r'(\w+) = rs_buf_str\((\w+), (& ?\w+), (& ?\w+), (\w+)\);', t)
assert m2, 'head buf_str call not found'
head_var = m2.group(5)
call_line_start = t.rfind('\n', 0, m2.start()) + 1
trace2 = (
    '    fprintf(stderr, "HEAD var=' + head_var + ' ptr=%p strlen=%zu' + NL + '",'
    ' (void*)' + head_var + ', strlen(' + head_var + ')); fflush(stderr);\n'
)
t = t[:call_line_start] + trace2 + t[call_line_start:]

# 3. after the inlined begin_at assignment(s): trace begin_at and head at creation.
for pat in [r'(l2_q52_begin_at = .+;)', r'(l2_q53_head = .+;)']:
    m3 = re.search(pat, t)
    if m3:
        var = pat.split('=')[0].strip('r(').strip()
        line_end = t.find('\n', m3.start())
        trace3 = (
            '\n    fprintf(stderr, "TR set ' + var + ' done' + NL + '"); fflush(stderr);'
        )
        t = t[:line_end] + trace3 + t[line_end:]

io.open(P, 'w', encoding='utf-8', newline='').write(t)
print('deep traces inserted')
