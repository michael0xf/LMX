# coder: verify the hash pins of the compact bundle against the working tree's bytes and against an imagined
# CRLF -> LF normalization (read-only):
#   1. extensions/text_hash_extra/PROVENANCE.json -- every entry's SHA-256 and size on the tree bytes and on LF bytes;
#   2. the C99SourceCoverage rows of the author's catalogue (catalog/schema.lmx, Headers/hN) -- path, SHA-256 and size
#      against the tree bytes and LF bytes;
#   3. the new files of the bundle (untracked or ignored by git): bare CR, NUL, C0 bytes;
#   4. sizes of the two packets and of the new bundle files.
#   python -I docs_pins.py REPO CATALOG_DIR OUT_TSV
import hashlib
import io
import json
import os
import re
import subprocess
import sys

repo, catalog, out = sys.argv[1:4]
bundle = os.path.join(repo, 'third_party/lmx_c99_compact')


def sha(data):
    return hashlib.sha256(data).hexdigest()


def report(title, rows):
    """rows: (label, relative path under sourceRoot, sha256, bytes)"""
    ok_tree = ok_lf = 0
    missing = []
    cr = []
    table = []
    for label, rel, digest, size in rows:
        full = os.path.join(repo, rel)
        if not os.path.isfile(full):
            missing.append(rel)
            table.append((title, rel, 'missing', '', digest))
            continue
        data = open(full, 'rb').read()
        lf = data.replace(b'\r\n', b'\n')
        a = sha(data) == digest and len(data) == size
        b = sha(lf) == digest and len(lf) == size
        ok_tree += a
        ok_lf += b
        table.append((title, rel, 'tree ' + ('ok' if a else 'DIFF') + ' / lf ' + ('ok' if b else 'DIFF'), sha(data), digest))
        if b'\r' in data:
            cr.append((rel, len(data), data.count(b'\r\n'), data.count(b'\r') - data.count(b'\r\n'), a, b))
    print('%s: %d rows | pass on the tree bytes %d | pass after CRLF -> LF %d | file missing %d' % (title, len(rows), ok_tree, ok_lf, len(missing)))
    for rel in missing[:8]:
        print('   missing: ' + rel)
    for rel, size, crlf, bare, a, b in cr:
        print('   holds CR: %s  bytes %d  CRLF %d  bare CR %d  tree %s  lf %s' % (rel, size, crlf, bare, 'ok' if a else 'DIFF', 'ok' if b else 'DIFF'))
    return table


print('== 1. extensions/text_hash_extra/PROVENANCE.json')
prov = json.load(io.open(os.path.join(bundle, 'extensions/text_hash_extra/PROVENANCE.json'), encoding='utf-8'))
rows = []
for library, record in sorted(prov.items()):
    for entry in record.get('files', []):
        rows.append(('provenance', 'third_party/lmx_c99_compact/vendor/%s/%s' % (library, entry['path']), entry['sha256'], int(entry.get('bytes', -1))))
table = report('PROVENANCE.json', rows)

print('== 2. C99SourceCoverage of the catalogue')
schema = io.open(os.path.join(catalog, 'catalog/schema.lmx'), encoding='utf-8').read()
start = schema.index('C99SourceCoverage:')
block = schema[start:]
rows = []
for line in block.split('\n'):
    if not re.match(r'\s*@: h\d+ \(', line):
        if rows:
            break
        continue
    for match in re.finditer(r'\((\d+);"([^"]+)";(\d+);"([0-9a-f]{64})";(\d+);(\d+);(\d+)\)', line):
        rows.append(('coverage', 'third_party/lmx_c99_compact/' + match.group(2), match.group(4), int(match.group(5))))
table += report('C99SourceCoverage.Headers', rows)

print('== 3. new files of the bundle (untracked or ignored)')
status = subprocess.run(['git', '-C', repo, 'status', '--porcelain', '--ignored', '--untracked-files=all', '--', 'third_party/lmx_c99_compact'],
                        capture_output=True, text=True, encoding='utf-8').stdout.splitlines()
new = [line[3:] for line in status if line.startswith('??') or line.startswith('!!')]
bare = nul = c0 = 0
total = 0
largest = (0, '')
for rel in new:
    data = open(os.path.join(repo, rel), 'rb').read()
    total += len(data)
    if len(data) > largest[0]:
        largest = (len(data), rel)
    if data.count(b'\r') - data.count(b'\r\n'):
        bare += 1
    if b'\0' in data:
        nul += 1
    if [b for b in data if b < 32 and b not in (9, 10, 13)]:
        c0 += 1
print('new or ignored files %d | %d bytes (%.1f MiB) | with a bare CR %d | with NUL %d | with a C0 byte %d | largest %d bytes %s' % (
    len(new), total, total / 1048576.0, bare, nul, c0, largest[0], largest[1]))

print('== 4. sizes of the packets')
for name in ('25-Nov-2026-2', '25-Nov-2026-3'):
    total = count = 0
    biggest = (0, '')
    for base, dirs, names in os.walk(os.path.join(repo, 'docs/tasks', name)):
        for item in names:
            full = os.path.join(base, item)
            size = os.path.getsize(full)
            total += size
            count += 1
            if size > biggest[0]:
                biggest = (size, os.path.relpath(full, os.path.join(repo, 'docs/tasks', name)))
    print('%s: %d files, %d bytes (%.1f MiB), largest %d bytes (%.1f MiB) %s' % (name, count, total, total / 1048576.0, biggest[0], biggest[0] / 1048576.0, biggest[1]))

with io.open(out, 'w', encoding='utf-8', newline='\n') as handle:
    handle.write('table\tpath\tstatus\tsha_tree\tsha_pin\n')
    for row in table:
        handle.write('\t'.join(row) + '\n')
print('table written to', out, len(table), 'rows')
