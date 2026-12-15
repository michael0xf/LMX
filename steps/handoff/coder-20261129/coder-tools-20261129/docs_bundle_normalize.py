# coder: normalize the new text files of the compact bundle to LF in the working tree (Sol and Astra,
# CODER-DOCS26-20261125-01-ASTRA-ANSWER: CRLF -> LF applies to the files that no hash pin holds; seven files keep the
# author's bytes by an exact -text attribute). The set is every file of third_party/lmx_c99_compact that is new or
# modified against HEAD and holds CRLF, without the seven pinned files; a file with a bare CR or a NUL stops the
# script. The table records both SHA-256 of every file: the author's bytes and the LF form.
#   python -I docs_bundle_normalize.py REPO OUT_TSV [--write]
import hashlib
import io
import os
import subprocess
import sys

repo, out = sys.argv[1:3]
write = '--write' in sys.argv[3:]
PINNED = (
    'third_party/lmx_c99_compact/vendor/libtess2/Source/geom.c',
    'third_party/lmx_c99_compact/vendor/libtess2/Source/geom.h',
    'third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fix16.h',
    'third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/fract32.h',
    'third_party/lmx_c99_compact/vendor/libfixmath/libfixmath/uint32.h',
    'third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat.h',
    'third_party/lmx_c99_compact/vendor/softfloat/source/include/softfloat_types.h',
)
status = subprocess.run(['git', '-C', repo, 'status', '--porcelain', '--ignored', '--untracked-files=all', '--', 'third_party/lmx_c99_compact'],
                        capture_output=True, text=True, encoding='utf-8').stdout.splitlines()
changed = sorted(line[3:] for line in status if line[:2] in ('??', '!!', ' M', 'M '))
rows = []
stopped = []
for rel in changed:
    data = open(os.path.join(repo, rel), 'rb').read()
    if b'\r' not in data or rel in PINNED:
        continue
    if b'\0' in data[:8000]:
        stopped.append((rel, 'git reads it as binary'))
        continue
    if data.count(b'\r') != data.count(b'\r\n'):
        stopped.append((rel, 'a bare CR'))
        continue
    lf = data.replace(b'\r\n', b'\n')
    rows.append((rel, str(len(data)), str(len(lf)), str(data.count(b'\r\n')), str(lf.count(b'\n') - data.count(b'\r\n')),
                 hashlib.sha256(data).hexdigest(), hashlib.sha256(lf).hexdigest()))
print('changed files of the bundle %d | with CRLF outside the seven pinned %d' % (len(changed), len(rows)))
for rel, why in stopped:
    print('   STOP %s: %s' % (rel, why))
if stopped:
    sys.exit(2)
if write:
    for row in rows:
        full = os.path.join(repo, row[0])
        data = open(full, 'rb').read()
        assert hashlib.sha256(data).hexdigest() == row[5], row[0]
        with open(full, 'wb') as handle:
            handle.write(data.replace(b'\r\n', b'\n'))
    bad = [row[0] for row in rows if hashlib.sha256(open(os.path.join(repo, row[0]), 'rb').read()).hexdigest() != row[6]]
    print('written %d | not equal to the LF form after writing %d' % (len(rows), len(bad)))
    for name in bad[:5]:
        print('   ' + name)
with io.open(out, 'w', encoding='utf-8', newline='\n') as handle:
    handle.write('path\tbytes_author\tbytes_lf\tcrlf_author\tlf_only_author\tsha256_author\tsha256_lf\n')
    for row in rows:
        handle.write('\t'.join(row) + '\n')
print('table written to', out, 'mode', 'write' if write else 'check')
