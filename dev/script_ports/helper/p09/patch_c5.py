import io
BB = r'C:\Nyasha_Planet\LMX\build2\helper-ports-20261129\p09\build\build'
B = r'C:\Nyasha_Planet\LMX\build2\coder-grammar-20261127\stage-p0a2-fu-02\coder-p0a2f02-feh01\l1trans.exe'
import subprocess
subprocess.run([B, '--unit-root', BB, BB + r'\register_expression_slices_examples.h.lm1', BB + r'\register_expression_slices_examples.lm1.h'], check=True)
subprocess.run([B, '--unit-root', BB, BB + r'\register_expression_slices_examples.lm1', BB + r'\register_expression_slices_examples.c'], check=True)
P = BB + r'\register_expression_slices_examples.c'
NL = chr(92) + 'n'
lines = io.open(P, encoding='utf-8', newline='').read().split('\n')

# Per-line markers: insert before the FIRST body line containing the call text.
targets = [
    ('os_directory_entries(', 'T1-before-enum'),
    ('sha256_bytes(', 'T2-before-sha'),
    ('rs_read_text(', 'T3-first-read'),
    ('rs_find_begin(', 'T4-before-find-begin'),
    ('rs_rstrip_ws(', 'T5-before-rstrip'),
    ('rs_buf_str(', 'T6-before-first-bufstr'),
    ('rs_compare_or_write(', 'T7-before-compare'),
]
inserted = 0
for call, tag in targets:
    for i, l in enumerate(lines):
        if call in l and '=' in l:
            lines.insert(i, '    fprintf(stderr, "TR ' + tag + NL + '");')
            lines.insert(i + 1, '    fflush(stderr);')
            inserted += 1
            break
# cli entry: before the line that calls rs_cli.
for i, l in enumerate(lines):
    if '= rs_cli(' in l:
        lines.insert(i, '    fprintf(stderr, "TR T0-cli-enter' + NL + '");')
        lines.insert(i + 1, '    fflush(stderr);')
        inserted += 1
        break
io.open(P, 'w', encoding='utf-8', newline='').write('\n'.join(lines))
print('inserted', inserted, 'of', len(targets) + 1)
