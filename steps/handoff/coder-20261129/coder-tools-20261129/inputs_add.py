# coder: add files to the input listing of one selfbuild directory (the repository tree or a private stage): the
# names go to the END of inputs.list, never sorted, with their SHA-256 in inputs.sha256. Files already listed are
# reported and left alone. Nothing is removed.
#   python -I inputs_add.py SELFBUILD_DIR NAME [NAME ...]
import hashlib
import io
import sys

root = sys.argv[1].rstrip('/')
names = sys.argv[2:]
listing = io.open(root + '/inputs.list', 'r', encoding='utf-8', newline='').read()
hashes = io.open(root + '/inputs.sha256', 'r', encoding='utf-8', newline='').read()
assert '\r' not in listing and '\r' not in hashes, 'CR in the listing'
listed = [line for line in listing.split('\n') if line]
assert len(listed) == len([line for line in hashes.split('\n') if line]), 'the two listings differ in length'
assert listing.endswith('\n') and hashes.endswith('\n'), 'no final newline'
known = set(listed)
added = 0
for name in names:
    if name in known:
        print('listed already: ' + name)
        continue
    digest = hashlib.sha256(io.open(root + '/' + name, 'rb').read()).hexdigest()
    listing += name + '\n'
    hashes += '%s  %s\n' % (digest, name)
    known.add(name)
    added += 1
    print('added %s  %s' % (digest[:16], name))
if added:
    io.open(root + '/inputs.list', 'w', encoding='utf-8', newline='').write(listing)
    io.open(root + '/inputs.sha256', 'w', encoding='utf-8', newline='').write(hashes)
print('%d added; the listing holds %d names' % (added, len(known)))
