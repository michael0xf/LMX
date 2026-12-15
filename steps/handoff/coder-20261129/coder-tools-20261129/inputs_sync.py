# coder: bring the input listing of a selfbuild directory up to date for the files of given subtrees: new files are
# added at the end (never sorted), the hash of a listed file is rewritten when the file differs from its record.
# Nothing is removed.
#   python -I inputs_sync.py SELFBUILD_DIR SUBTREE [SUBTREE ...]
import hashlib
import io
import os
import sys

root = sys.argv[1].rstrip('/')
subtrees = sys.argv[2:]
listing = io.open(root + '/inputs.list', 'r', encoding='utf-8', newline='').read()
hashes = io.open(root + '/inputs.sha256', 'r', encoding='utf-8', newline='').read()
assert '\r' not in listing and '\r' not in hashes
listed = [line for line in listing.split('\n') if line]
records = [line for line in hashes.split('\n') if line]
assert len(listed) == len(records), 'the two listings differ in length'
known = dict((line.split('  ', 1)[1], line.split('  ', 1)[0]) for line in records)
order = list(listed)
present = []
for subtree in subtrees:
    for folder, _, files in os.walk(root + '/' + subtree):
        for name in sorted(files):
            rel = os.path.join(folder, name).replace('\\', '/')[len(root) + 1:]
            present.append(rel)
added, rehashed = [], []
for rel in present:
    digest = hashlib.sha256(io.open(root + '/' + rel, 'rb').read()).hexdigest()
    if rel not in known:
        order.append(rel)
        known[rel] = digest
        added.append(rel)
    elif known[rel] != digest:
        known[rel] = digest
        rehashed.append(rel)
new_listing = ''.join(name + '\n' for name in order)
new_hashes = ''.join('%s  %s\n' % (known[name], name) for name in order)
assert new_listing.count('\n') == new_hashes.count('\n') == len(order)
io.open(root + '/inputs.list', 'w', encoding='utf-8', newline='').write(new_listing)
io.open(root + '/inputs.sha256', 'w', encoding='utf-8', newline='').write(new_hashes)
stale = [name for name in order if not os.path.isfile(root + '/' + name)]
print('%d names; added %d; rehashed %d; listed but missing %d' % (len(order), len(added), len(rehashed), len(stale)))
for name in added:
    print('  added    %s' % name)
for name in rehashed:
    print('  rehashed %s' % name)
for name in stale:
    print('  MISSING  %s' % name)
