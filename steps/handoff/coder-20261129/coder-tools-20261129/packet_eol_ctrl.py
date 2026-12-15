# coder: preview of the documentation checker's byte rules (tools/check_docs.py: check_eol and check_ctrl) on files
# that are not tracked yet, by the checker's own logic, without touching the index: a file git reads as binary (a NUL
# in its first 8000 bytes) without the -text attribute, a working copy with CRLF or a lone CR without -text, and a
# control byte other than TAB, LF and CR without -text outside the exceptions by path and byte.
#   python -I packet_eol_ctrl.py REPO OUT.tsv AREA=DIR[:PREFIX] ...
# AREA=DIR names a directory of the working tree; PREFIX remaps it to the path it would take in the repository.
import collections
import io
import os
import subprocess
import sys

repo, out = sys.argv[1:3]
areas = []
for item in sys.argv[3:]:
    area, folder = item.split('=', 1)
    prefix = folder.split(':', 1)[1] + '/' if ':' in folder else ''
    folder = folder.split(':', 1)[0]
    areas.append((area, os.path.join(repo, folder) if not os.path.isabs(folder) else folder, prefix))

ROOT_PREFIX = {
    'third_party/lmx_c99_compact/vendor/libsodium/build-aux/ltmain.sh': {0x1B},
    'third_party/lmx_c99_compact/vendor/libsodium/test/default/Makefile.in': {0x1B},
    'third_party/lmx_c99_compact/vendor/libsodium/configure': {0x07},
    'third_party/lmx_c99_compact/vendor/postgresql/configure': {0x07},
}
CEPHES = 'third_party/lmx_c99_compact/vendor/cephes/'


def allowed_bytes(name):
    allowed = set(ROOT_PREFIX.get(name, set()))
    if name.startswith(CEPHES) and name.endswith(('.c', '.h')):
        allowed |= {0x0C}
    return allowed


def files(folder):
    for base, dirs, names in os.walk(folder):
        dirs[:] = sorted(d for d in dirs if d != '.git')
        for name in sorted(names):
            yield os.path.join(base, name)


rows = []
for area, folder, prefix in areas:
    paths = sorted(files(folder))
    names = [prefix + os.path.relpath(p, folder).replace('\\', '/') for p in paths]
    asked = subprocess.run(['git', '-C', repo, 'check-attr', '--stdin', 'text'], input='\n'.join(names).encode('utf-8'),
                           capture_output=True).stdout.decode('utf-8').splitlines()
    attrs = []
    for line in asked:
        # <path>: text: <value>
        value = line.rsplit(': ', 1)[1]
        attrs.append(value)
    counts = collections.Counter()
    for path, name, attr in zip(paths, names, attrs):
        data = open(path, 'rb').read()
        text = attr != 'unset'
        finding = ''
        if text:
            if b'\0' in data[:8000]:
                finding = 'binary without -text'
            else:
                crlf = data.count(b'\r\n')
                lone = data.count(b'\r') - crlf
                if crlf and data.count(b'\n') > crlf or lone or crlf and data.count(b'\n') > crlf:
                    finding = 'mixed line endings'
                elif crlf:
                    finding = 'CRLF'
                else:
                    allowed = allowed_bytes(name)
                    for number, line in enumerate(data.split(b'\n'), 1):
                        hit = [b for b in line if b < 32 and b not in (9, 13) and b not in allowed]
                        if hit:
                            finding = 'control byte 0x%02X' % hit[0]
                            break
        counts['files'] += 1
        counts['-text' if not text else 'text'] += 1
        if finding:
            counts[finding] += 1
            rows.append((area, finding, name))
    print('%-28s %6d files  %s' % (area, counts['files'], ', '.join('%s %d' % kv for kv in sorted(counts.items()) if kv[0] not in ('files', '-text', 'text')) or 'clean'))

with io.open(out, 'w', encoding='utf-8', newline='\n') as handle:
    for row in rows:
        handle.write('\t'.join(row) + '\n')
print('findings written to', out, len(rows))
