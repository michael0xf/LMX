# coder: the archival receipt of a packet committed as received (Sol and Astra, CODER-DOCS26-20261125-01-ASTRA-ANSWER:
# take path + SHA-256 of the tree BEFORE staging, then compare the paths and the index blobs with it).
#   python -I docs_archive_receipt.py REPO OUT_TSV snapshot DIR [...]     every file of the directories
#   python -I docs_archive_receipt.py REPO TSV verify                    the staged paths and blobs against the table
import hashlib
import io
import os
import subprocess
import sys

repo = sys.argv[1]


def files_under(root):
    found = []
    for base, dirs, names in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d != '.git')
        for name in sorted(names):
            found.append(os.path.join(base, name))
    return found


def listing(table):
    rows = [line.split('\t') for line in io.open(table, encoding='utf-8').read().splitlines()[1:] if line]
    return {row[0]: (int(row[1]), row[2]) for row in rows}


if sys.argv[3] == 'snapshot':
    out = sys.argv[2]
    rows = []
    for folder in sys.argv[4:]:
        for full in files_under(os.path.join(repo, folder)):
            data = open(full, 'rb').read()
            rows.append((os.path.relpath(full, repo).replace('\\', '/'), str(len(data)), hashlib.sha256(data).hexdigest()))
    rows.sort()
    with io.open(out, 'w', encoding='utf-8', newline='\n') as handle:
        handle.write('path\tbytes\tsha256\n')
        for row in rows:
            handle.write('\t'.join(row) + '\n')
    print('snapshot: %d files, %d bytes' % (len(rows), sum(int(row[1]) for row in rows)))
elif sys.argv[3] == 'verify':
    table = listing(sys.argv[2])
    out = subprocess.run(['git', '-C', repo, 'ls-files', '-s', '-z'], capture_output=True).stdout.split(b'\0')
    staged = {}
    for record in out:
        if not record:
            continue
        head, path = record.split(b'\t', 1)
        name = path.decode('utf-8')
        if name in table:
            staged[name] = head.split()[1].decode()
    missing = sorted(set(table) - set(staged))
    print('table %d paths | staged among them %d | not staged %d' % (len(table), len(staged), len(missing)))
    for name in missing[:10]:
        print('   not staged: ' + name)
    # the content of every staged blob, through one cat-file batch
    names = sorted(staged)
    batch = subprocess.Popen(['git', '-C', repo, 'cat-file', '--batch'], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    differing = []
    for name in names:
        batch.stdin.write((staged[name] + '\n').encode('ascii'))
        batch.stdin.flush()
        head = batch.stdout.readline().split()
        size = int(head[2])
        data = batch.stdout.read(size)
        batch.stdout.read(1)
        if hashlib.sha256(data).hexdigest() != table[name][1] or size != table[name][0]:
            differing.append(name)
    batch.stdin.close()
    batch.wait()
    print('staged blobs compared %d | equal to the snapshot %d | differing %d' % (len(names), len(names) - len(differing), len(differing)))
    for name in differing[:10]:
        print('   differing: ' + name)
    sys.exit(1 if missing or differing else 0)
