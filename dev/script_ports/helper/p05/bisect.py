import io, subprocess, sys
FE = r'C:\Nyasha_Planet\LMX\build2\coder-grammar-20261127\stage-p0a2-fu-02\coder-p0a2f02-feh01\l2trans.exe'
ST = r'C:\Nyasha_Planet\LMX\build2\coder-grammar-20261127\stage-p0a2-fu-02'
D = r'C:\Nyasha_Planet\LMX\build2\helper-ports-20261129\p05\dbgsrc'
body = io.open(D + r'\body.txt', encoding='utf-8', newline='').read().split('\n')
src = io.open(D + r'\register_operator_depth_examples.lm2', encoding='utf-8', newline='').read()
head = src[:src.index('fn: rd_run ')]
tail = src[src.index('end: rd_run'):]
parts = [ST + r'\tools\text.lm2', ST + r'\tools\docs_json.lm2', ST + r'\tools\docs_text.lm2',
         ST + r'\tools\sha256.lm2', ST + r'\tools\unicode_lower.lm2', ST + r'\tools\os_native_path.lm2',
         ST + r'\tools\os_file_open.lm2', ST + r'\tools\os_filesystem.lm2', ST + r'\tools\os_paths.lm2',
         ST + r'\tools\os_windows_paths.lm2']
NL = chr(10)
BS = chr(92)

def fails(n):
    n = min(n, len(body) - 1)
    text = head + 'fn: rd_run (char@: tools_dir; int: check_flag) int' + NL + NL.join(body[:n]) + NL + '    return: 0' + NL + 'end: rd_run' + NL + tail
    io.open(D + r'\probe.lm2', 'w', encoding='utf-8', newline='').write(text)
    r = subprocess.run([FE, '0', 'entry', '0', '--', '--library', '--machine', 'main',
                        '--header', D + r'\probe.h.lm1', D + r'\probe.lm2'] + parts + [D + r'\l2src\convert.lm2', D + r'\l2src\primitive.lm2', D + r'\probe.lm1'],
                       capture_output=True)
    err = (r.stderr or b'') + (r.stdout or b'')
    return b'reads a name of its unit' in err

lo, hi = 1, len(body) - 1
if not fails(hi):
    print('FULL BODY PASSES - failure outside rd_run body')
    sys.exit(0)
while lo < hi:
    mid = (lo + hi) // 2
    if fails(mid):
        hi = mid
    else:
        lo = mid + 1
print('first failing kept-lines count:', lo)
print('offending next line:', repr(body[lo - 1]))
print('context:', body[max(0, lo - 4):lo + 2])
