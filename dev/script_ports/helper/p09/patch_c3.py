import io, subprocess
BB = r'C:\Nyasha_Planet\LMX\build2\helper-ports-20261129\p09\build\build'
B = r'C:\Nyasha_Planet\LMX\build2\coder-grammar-20261127\stage-p0a2-fu-02\coder-p0a2f02-feh01\l1trans.exe'
subprocess.run([B, '--unit-root', BB, BB + r'\register_expression_slices_examples.h.lm1', BB + r'\register_expression_slices_examples.lm1.h'], check=True)
subprocess.run([B, '--unit-root', BB, BB + r'\register_expression_slices_examples.lm1', BB + r'\register_expression_slices_examples.c'], check=True)
P = BB + r'\register_expression_slices_examples.c'
t = io.open(P, encoding='utf-8', newline='').read()
NL = chr(92) + 'n'
lines = t.split('\n')
out = []
for i, l in enumerate(lines):
    out.append(l)
    if l.startswith('int rs_run(char *') and i + 1 < len(lines) and lines[i + 1] == '{':
        out.append(lines[i + 1])
        out.append('    fprintf(stderr, "TR rs_run enter tools=%s' + NL + '", l2_p15_0_tools_dir);')
        out.append('    fflush(stderr);')
        break
t = '\n'.join(out)

def insert_before(t, anchor, tag):
    idx = t.find(anchor)
    while idx >= 0:
        line_start = t.rfind('\n', 0, idx) + 1
        # top-level prototype guard: the line before this one must not be a
        # prototype terminator; require the anchor to sit inside a function,
        # which we detect by the presence of an assignment on the same line.
        line = t[line_start:idx]
        if '= ' in line or '!= ' in line:
            ins = '    fprintf(stderr, "TR ' + tag + NL + '");\n    fflush(stderr);\n'
            return t[:line_start] + ins + t[line_start:], line_start
        idx = t.find(anchor, idx + 1)
    return t, -1

n = 0
for anchor, tag in [
    ('rs_find_begin(l2_t', 'TR before-find-begin'),
    ('sha256_bytes(l2_t', 'TR before-sha'),
    ('rs_read_text(l2_t', 'TR first-read'),
    ('rs_compare_or_write(l2_t', 'TR first-compare'),
    ('rs_rstrip_ws(l2_t', 'TR before-rstrip'),
    ('rs_csv_row(l2_t', 'TR before-csv'),
]:
    t, at = insert_before(t, anchor, tag)
    if at >= 0:
        n += 1
if 'BUFSTR' not in t:
    lines = t.split('\n')
    for i, l in enumerate(lines):
        if l.startswith('int rs_buf_str(char **') and i + 1 < len(lines) and lines[i + 1] == '{':
            lines.insert(i + 2, '    fprintf(stderr, "BUFSTR text=%p len=%zu' + NL + '", (void*) l2_p1_3_text, *l2_p1_1_len);')
            lines.insert(i + 3, '    fflush(stderr);')
            break
    t = '\n'.join(lines)
io.open(P, 'w', encoding='utf-8', newline='').write(t)
print('inserted', n, 'stage traces')
