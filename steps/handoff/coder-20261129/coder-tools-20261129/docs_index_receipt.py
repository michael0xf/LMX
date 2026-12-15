# coder: compare every staged path of a list with the working tree byte for byte: the blob of the index against the
# file on disk; for paths already in HEAD also the blob of HEAD against the index blob (what the commit changes).
#   python -I docs_index_receipt.py REPO STAGED_LIST OUT_TSV
# OUT_TSV columns: status(e/s) path bytes_head bytes_index bytes_tree sha256_head sha256_index sha256_tree
#   status e = index bytes equal to the tree bytes, s = they differ (a conversion attribute or a concurrent change).
import hashlib
import io
import subprocess
import sys

repo, staged, out = sys.argv[1:4]
paths = [line for line in io.open(staged, encoding='utf-8').read().split('\n') if line]


def blobs(specs):
    """sha256 and size of every `spec:path` asked from one `git cat-file --batch` process, in the order given."""
    want = {}
    for path in paths:
        for spec in specs:
            want[spec + path] = None
    order = list(want)
    run = subprocess.run(['git', '-C', repo, 'cat-file', '--batch=%(objectname) %(objecttype) %(objectsize)'],
                         input=('\n'.join(order) + '\n').encode('utf-8'), stdout=subprocess.PIPE)
    data = run.stdout
    pos = 0
    for key in order:
        end = data.index(b'\n', pos)
        header = data[pos:end].split()
        pos = end + 1
        if len(header) < 3:             # `<spec> missing`
            continue
        size = int(header[2])
        want[key] = (hashlib.sha256(data[pos:pos + size]).hexdigest(), size)
        pos += size + 1
    return want


head = blobs(['HEAD:'])
index = blobs([':'])
rows = []
equal = differ = 0
for path in paths:
    disk = io.open(repo + '/' + path, 'rb').read()
    tree = (hashlib.sha256(disk).hexdigest(), len(disk))
    idx = index[':' + path]
    was = head['HEAD:' + path]
    status = 'e' if idx == tree else 's'
    equal += status == 'e'
    differ += status == 's'
    rows.append('\t'.join([status, path,
                           str(was[1]) if was else '0',
                           str(idx[1]) if idx else '0', str(tree[1]),
                           was[0] if was else '-', idx[0] if idx else '-', tree[0]]))
io.open(out, 'w', encoding='utf-8', newline='').write(
    'status\tpath\tbytes_head\tbytes_index\tbytes_tree\tsha256_head\tsha256_index\tsha256_tree\n'
    + '\n'.join(rows) + '\n')
new = sum(1 for r in rows if r.split('\t')[2] == '0')
changed = sum(1 for r in rows if r.split('\t')[2] != '0' and r.split('\t')[5] != r.split('\t')[6])
print('staged paths %d | new in HEAD %d | changed against HEAD %d | index == tree bytes %d | differ %d'
      % (len(rows), new, changed, equal, differ))
for r in rows:
    if r.startswith('s'):
        print('   differ:', r.split('\t')[1])
sys.exit(1 if differ else 0)
