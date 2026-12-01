# coder: the tables of the witness folder of the two packets of 2026-11-25 (2) and (3), copied byte for byte from
# the work directory; the list of the paths added by force is built here.
#   python -I docs_witness_files.py REPO WORKDIR WITNESS_DIR
import io
import os
import shutil
import sys

repo, work, witness = sys.argv[1:4]
os.makedirs(witness, exist_ok=True)
for name in ('normalized.tsv', 'p0-catalog.tsv', 'plan-anchors.tsv'):
    source = work + '/helper-b/anchors.tsv' if name == 'plan-anchors.tsv' else work + '/' + name
    shutil.copyfile(source, witness + '/' + name)
    data = io.open(witness + '/' + name, 'rb').read()
    assert b'\r' not in data, name
    print('%-18s %7d bytes %5d rows' % (name, len(data), data.count(b'\n') - 1))

rows = []
for scope, name in (('archive 2', 'archive-forced-paths.txt'), ('working', 'bundle-ignored-paths.txt')):
    for path in io.open(work + '/' + name, encoding='utf-8').read().split('\n'):
        if not path:
            continue
        if name == 'archive-forced-paths.txt' and not path.startswith('docs/tasks/25-Nov-2026-2/'):
            scope = 'archive 3'
        rows.append((scope, path, os.path.getsize(repo + '/' + path)))
text = 'scope\tpath\tbytes\n' + ''.join('%s\t%s\t%d\n' % row for row in rows)
io.open(witness + '/forced-paths.tsv', 'w', encoding='utf-8', newline='').write(text)
kinds = {}
for scope, path, size in rows:
    kinds.setdefault(scope, [0, 0])
    kinds[scope][0] += 1
    kinds[scope][1] += size
print('forced-paths.tsv  %7d bytes %5d rows %s' % (len(text.encode('utf-8')), len(rows), kinds))
