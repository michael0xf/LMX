# coder: update IN PLACE the SHA-256 of files already listed in inputs.sha256 of one selfbuild directory (the file
# changed, the listing keeps its place). The order of the listing is not touched.
#   python -I inputs_rehash.py SELFBUILD_DIR NAME [NAME ...]
import hashlib
import io
import sys

root = sys.argv[1].rstrip('/')
names = sys.argv[2:]
hashes = io.open(root + '/inputs.sha256', 'r', encoding='utf-8', newline='').read()
assert '\r' not in hashes
lines = hashes.split('\n')
done = 0
for name in names:
    hits = [i for i, line in enumerate(lines) if line.endswith('  ' + name)]
    assert len(hits) == 1, (name, len(hits))
    i = hits[0]
    old = lines[i].split('  ')[0]
    new = hashlib.sha256(io.open(root + '/' + name, 'rb').read()).hexdigest()
    lines[i] = '%s  %s' % (new, name)
    done += 1
    print('%-44s %s -> %s' % (name, old[:12], new[:12]))
if done:
    io.open(root + '/inputs.sha256', 'w', encoding='utf-8', newline='').write('\n'.join(lines))
print('%d hashes updated; the listing holds %d lines' % (done, len([l for l in lines if l])))
