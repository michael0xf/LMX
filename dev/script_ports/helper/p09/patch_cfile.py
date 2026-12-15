import io, subprocess, re
BB = r'C:\Nyasha_Planet\LMX\build2\helper-ports-20261129\p09\build\build'
B = r'C:\Nyasha_Planet\LMX\build2\coder-grammar-20261127\stage-p0a2-fu-02\coder-p0a2f02-feh01\l1trans.exe'
LOG = r'C:/Nyasha_Planet/LMX/build2/helper-ports-20261129/p09/cmp_new/c_trace.log'.replace('/', chr(92))
subprocess.run([B, '--unit-root', BB, BB + r'\register_expression_slices_examples.h.lm1', BB + r'\register_expression_slices_examples.lm1.h'], check=True)
subprocess.run([B, '--unit-root', BB, BB + r'\register_expression_slices_examples.lm1', BB + r'\register_expression_slices_examples.c'], check=True)
P = BB + r'\register_expression_slices_examples.c'
lines = io.open(P, encoding='utf-8', newline='').read().split('\n')
NL = chr(92) + 'n'

# one shared tracer: void rs_tr(const char * line)
tracer = (
    'void rs_tr(const char * line)\n'
    '{\n'
    '    FILE * f = fopen("C:' + chr(92) + chr(92) + 'Nyasha_Planet' + chr(92) + chr(92) + 'LMX' + chr(92) + chr(92) +
    'build2' + chr(92) + chr(92) + 'helper-ports-20261129' + chr(92) + chr(92) + 'p09' + chr(92) + chr(92) +
    'cmp_new' + chr(92) + chr(92) + 'c_trace.log", "a");\n'
    '    if (f != 0) { fprintf(f, "%s' + NL + '", line); fclose(f); }\n'
    '}\n'
)
# insert the tracer right after the includes (before the first int rs_ line)
for i, l in enumerate(lines):
    if l.startswith('int rs_'):
        lines.insert(i, tracer)
        break

targets = ['rs_find_begin', 'rs_rstrip_ws', 'rs_buf_str', 'rs_buf_put', 'rs_run', 'rs_cli', 'rs_normalized', 'rs_read_text', 'rs_compare_or_write']
n = 0
for name in targets:
    for i, l in enumerate(lines):
        if l.startswith('int ' + name + '(') and i + 1 < len(lines) and lines[i + 1] == '{':
            lines.insert(i + 2, '    rs_tr("ENTER ' + name + NL + '");')
            n += 1
            break
# rs_find_begin exit: print the returned index — after the return-i line
for i, l in enumerate(lines):
    if l.startswith('int rs_find_begin(') and i + 1 < len(lines) and lines[i + 1] == '{':
        for j in range(i, i + 60):
            if lines[j] == '    return 0;':
                break
        # insert exit trace after the function end is hard; instead trace before each return inside
        break
# simpler: trace before 'return: i' equivalent — find the two returns in rs_find_begin
for j, l in enumerate(lines):
    if 'return i;' in l:
        lines.insert(j, '    { char b[64]; sprintf(b, "FIND-RET %zu' + NL + '", i); rs_tr(b); }')
        n += 1
        break
for j, l in enumerate(lines):
    if 'return ((size_t) -1);' in l:
        lines.insert(j, '    rs_tr("FIND-RET -1' + NL + '");')
        n += 1
        break
io.open(P, 'w', encoding='utf-8', newline='').write('\n'.join(lines))
print('file traces:', n)
