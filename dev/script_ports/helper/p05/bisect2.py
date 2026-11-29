import io, subprocess, sys
FE = r'C:\Nyasha_Planet\LMX\build2\coder-grammar-20261127\stage-p0a2-fu-02\coder-p0a2f02-feh01\l2trans.exe'
ST = r'C:\Nyasha_Planet\LMX\build2\coder-grammar-20261127\stage-p0a2-fu-02'
D = r'C:\Nyasha_Planet\LMX\build2\helper-ports-20261129\p05\dbgsrc2'
NL = chr(10)
BS = chr(92)
parts = [ST + r'\tools\text.lm2', ST + r'\tools\docs_json.lm2', ST + r'\tools\docs_text.lm2',
         ST + r'\tools\sha256.lm2', ST + r'\tools\unicode_lower.lm2', ST + r'\tools\os_native_path.lm2',
         ST + r'\tools\os_file_open.lm2', ST + r'\tools\os_filesystem.lm2', ST + r'\tools\os_paths.lm2',
         ST + r'\tools\os_windows_paths.lm2']
t = io.open(D + r'\register_operator_depth_examples.lm2', encoding='utf-8', newline='').read()
lines = t.split(NL)

def run(tag):
    io.open(D + r'\probe.lm2', 'w', encoding='utf-8', newline='').write(NL.join(lines))
    r = subprocess.run([FE, '0', 'entry', '0', '--', '--library', '--machine', 'main',
                        '--header', D + r'\probe.h.lm1', D + r'\probe.lm2'] + parts +
                       [D + r'\l2src\convert.lm2', D + r'\l2src\primitive.lm2', D + r'\probe.lm1'],
                       capture_output=True)
    err = (r.stderr or b'') + (r.stdout or b'')
    bad = b'reads a name of its unit' in err
    line = b''
    for ln in err.split(b'\n'):
        if b'l2trans error' in ln:
            line = ln
            break
    print(tag, 'BAD' if bad else 'ok', line.decode('utf-8', 'replace')[:130])
    return bad

# segment boundaries inside rd_run by marker comments/lines
def span(start_marker, end_marker):
    a = next(i for i, l in enumerate(lines) if start_marker in l)
    b = next(i for i, l in enumerate(lines) if i > a and end_marker in l)
    return a, b

segs = []
segs.append(('receipts', *span('# the receipt objects', 'row[0] := "id"')))
segs.append(('tables+places+valid', *span('row[0] := "id"', 'char@: ex_n txt_int')))
segs.append(('read-loop', *span('size_t: rln 0U', 'rs_normalized(raw, raw_len, @ norm, @ norm_len)')))
segs.append(('dedupe-skip', *span('int: later 0', 'if: check_flag = 0 && c.memchr(ids[i]')))

for name, a, b in segs:
    removed = lines[a:b + 1]
    keep = lines[:a] + ['    return: 0'] if False else lines[:a] + lines[b + 1:]
    # careful: removing a mid-function segment must keep structure; wrap with if: 0? Just test
    saved = lines[:]
    lines[:] = lines[:a] + lines[b + 1:]
    bad = run(name)
    lines[:] = saved
    if not bad:
        print('-> culprit inside segment:', name)
        break
