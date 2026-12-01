# coder: find every SHA-256 literal in the bundle's own configuration and reports (cmake, python, json, txt, md outside
# the vendor trees, and the archive documents) that equals the hash of a file of the bundle -- on its working bytes or
# on its CRLF -> LF form -- so that a normalization is checked against every pin, not only the two known manifests.
#   python -I docs_pin_scan.py REPO OUT_TSV
import hashlib
import io
import os
import re
import sys

repo, out = sys.argv[1:3]
bundle_rel = 'third_party/lmx_c99_compact'
bundle = os.path.join(repo, bundle_rel)


def sha(data):
    return hashlib.sha256(data).hexdigest()


by_tree = {}
by_lf = {}
cr_files = {}
for base, dirs, names in os.walk(bundle):
    for name in names:
        full = os.path.join(base, name)
        rel = os.path.relpath(full, repo).replace('\\', '/')
        data = open(full, 'rb').read()
        by_tree[sha(data)] = rel
        if b'\r\n' in data:
            lf = data.replace(b'\r\n', b'\n')
            cr_files[rel] = (sha(data), sha(lf))
            by_lf[sha(lf)] = rel
print('bundle files hashed %d | files with CRLF %d' % (len(by_tree), len(cr_files)))

scanned = 0
pins = []
for root in (bundle, os.path.join(repo, 'docs/c99_archive'), os.path.join(repo, 'docs/core_catalog')):
    for base, dirs, names in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d != '.git')
        for name in sorted(names):
            if not name.endswith(('.cmake', '.py', '.json', '.txt', '.md', '.lmx', '.lm3', '.tsv', '.in')):
                continue
            full = os.path.join(base, name)
            data = open(full, 'rb').read()
            if b'\0' in data[:8000]:
                continue
            scanned += 1
            text = data.decode('utf-8', 'replace')
            for match in re.finditer(r'(?<![0-9a-fA-F])([0-9a-f]{64})(?![0-9a-fA-F])', text):
                digest = match.group(1).lower()
                where = os.path.relpath(full, repo).replace('\\', '/')
                line = text.count('\n', 0, match.start()) + 1
                if digest in by_tree:
                    target = by_tree[digest]
                    form = 'tree bytes' + (' (holds CRLF)' if target in cr_files else '')
                    pins.append((where, line, digest, target, form))
                elif digest in by_lf:
                    pins.append((where, line, digest, by_lf[digest], 'LF form of a file that holds CRLF on disk'))

on_crlf = sorted(set((row[3], row[4]) for row in pins if 'CRLF' in row[4]))
print('files scanned for hash literals %d | literals equal to a bundle file %d | on files that hold CRLF: %d' % (scanned, len(pins), len(on_crlf)))
for target, form in on_crlf:
    holders = sorted(set('%s:%d' % (row[0], row[1]) for row in pins if row[3] == target))
    print('   %s  [%s]  pinned in %d place(s): %s' % (target, form, len(holders), '; '.join(holders[:3])))
outside = sorted(set(row[0].split('/')[0:4][-1] for row in pins))
with io.open(out, 'w', encoding='utf-8', newline='\n') as handle:
    handle.write('holder\tholder_line\tsha256\ttarget\tform\n')
    for row in sorted(set(pins)):
        handle.write('\t'.join(str(item) for item in row) + '\n')
print('table written to', out)
