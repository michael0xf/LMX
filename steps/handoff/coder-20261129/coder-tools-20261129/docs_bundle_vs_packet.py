# coder: every changed bundle path of the staged apply commit against the archived packet 3 (HEAD holds it byte for
# byte under docs/tasks/25-Nov-2026-3/): the staged blob must be either the author's bytes or, for a row of the
# normalization table, the LF form recorded there with its SHA-256.
#   python -I docs_bundle_vs_packet.py REPO INDEX_TSV NORMALIZED_TSV OUT_TSV
import hashlib
import io
import subprocess
import sys

repo, index_tsv, normalized_tsv, out = sys.argv[1:5]
prefix = 'third_party/lmx_c99_compact/'
archived = 'docs/tasks/25-Nov-2026-3/'
lf = {}
for line in io.open(normalized_tsv, encoding='utf-8').read().split('\n')[1:]:
    if line:
        cells = line.split('\t')
        lf[cells[0]] = cells[6]
paths = []
for line in io.open(index_tsv, encoding='utf-8').read().split('\n')[1:]:
    if line:
        cells = line.split('\t')
        if cells[1].startswith(prefix):
            paths.append(cells[1])
run = subprocess.run(['git', '-C', repo, 'cat-file', '--batch=%(objectname) %(objecttype) %(objectsize)'],
                     input=''.join('HEAD:' + archived + path + '\n' for path in paths).encode('utf-8'),
                     stdout=subprocess.PIPE)
data = run.stdout
pos = 0
author = {}
for path in paths:
    end = data.index(b'\n', pos)
    header = data[pos:end].split()
    pos = end + 1
    if len(header) < 3:
        continue
    size = int(header[2])
    author[path] = (hashlib.sha256(data[pos:pos + size]).hexdigest(), size)
    pos += size + 1
same = converted = other = 0
rows = []
for line in io.open(index_tsv, encoding='utf-8').read().split('\n')[1:]:
    if not line:
        continue
    cells = line.split('\t')
    path = cells[1]
    if not path.startswith(prefix):
        continue
    staged = cells[6]
    if path in lf:
        kind = 'lf' if staged == lf[path] else 'OTHER'
    else:
        kind = 'author' if path in author and staged == author[path][0] else 'OTHER'
    same += kind == 'author'
    converted += kind == 'lf'
    other += kind == 'OTHER'
    rows.append('\t'.join([kind, path, str(author[path][1]) if path in author else '0', cells[4],
                           author[path][0] if path in author else '-', staged]))
io.open(out, 'w', encoding='utf-8', newline='').write(
    'kind\tpath\tbytes_author\tbytes_staged\tsha256_author\tsha256_staged\n' + '\n'.join(rows) + '\n')
print('changed bundle paths %d | author bytes %d | LF form of the author bytes %d | other %d'
      % (len(rows), same, converted, other))
sys.exit(1 if other or same + converted != len(rows) else 0)
