import io, subprocess
BB = r'C:\Nyasha_Planet\LMX\build2\helper-ports-20261129\p09\build\build'
B = r'C:\Nyasha_Planet\LMX\build2\coder-grammar-20261127\stage-p0a2-fu-02\coder-p0a2f02-feh01\l1trans.exe'
subprocess.run([B, '--unit-root', BB, BB + r'\register_expression_slices_examples.h.lm1', BB + r'\register_expression_slices_examples.lm1.h'], check=True)
subprocess.run([B, '--unit-root', BB, BB + r'\register_expression_slices_examples.lm1', BB + r'\register_expression_slices_examples.c'], check=True)
P = BB + r'\register_expression_slices_examples.c'
NL = chr(92) + 'n'
t = io.open(P, encoding='utf-8', newline='').read()

def insert_before_call(t, call, tag, occurrence):
    """Insert a stderr marker before the Nth occurrence of `call(` whose line
    also contains an assignment (i.e. a body call, not a prototype)."""
    idx = -1
    for _ in range(occurrence):
        idx = t.find(call + '(', idx + 1)
        if idx < 0:
            return t, False
    line_start = t.rfind('\n', 0, idx) + 1
    line = t[line_start:idx]
    if '=' not in line:
        # prototype line: find the next occurrence that is a body call
        while True:
            idx = t.find(call + '(', idx + 1)
            if idx < 0:
                return t, False
            line_start = t.rfind('\n', 0, idx) + 1
            line = t[line_start:idx]
            if '=' in line:
                break
    ins = '    fprintf(stderr, "TR ' + tag + NL + '");\n    fflush(stderr);\n'
    return t[:line_start] + ins + t[line_start:], True

n = 0
t, ok = insert_before_call(t, 'os_directory_entries(l2', 'T1-before-enum', 1)
n += ok
t, ok = insert_before_call(t, 'sha256_bytes(l2', 'T2-before-sha', 1)
n += ok
t, ok = insert_before_call(t, 'rs_read_text(l2', 'T3-first-read', 1)
n += ok
t, ok = insert_before_call(t, 'rs_read_text(l2', 'T4-before-readme', 2)
n += ok
t, ok = insert_before_call(t, 'rs_find_begin(l2', 'T5-before-find-begin', 1)
n += ok
t, ok = insert_before_call(t, 'rs_rstrip_ws(l2', 'T6-before-rstrip', 1)
n += ok
t, ok = insert_before_call(t, 'rs_buf_str(l2', 'T7-before-first-bufstr', 1)
n += ok
t, ok = insert_before_call(t, 'rs_compare_or_write(l2', 'T8-before-compare', 1)
n += ok

# cli entry marker: after the argv calloc-null check in main is complex; use the
# generated main's call to rs_cli: insert before `rc := rs_cli` equivalent.
idx = t.find('= rs_cli(')
if idx >= 0:
    line_start = t.rfind('\n', 0, idx) + 1
    ins = '    fprintf(stderr, "TR T0-cli-enter' + NL + '");\n    fflush(stderr);\n'
    t = t[:line_start] + ins + t[line_start:]
    n += 1
io.open(P, 'w', encoding='utf-8', newline='').write(t)
print('inserted', n, 'markers')
