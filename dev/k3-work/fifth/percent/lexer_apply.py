"""Put the hashes of lexer-hashes.txt (the run of lexer_hashes.sh: a path, `source` N, `answers` N) into a lexer-reference.txt (usage: lexer_apply.py REFERENCE HASHES)."""
import io
import re
import sys

reference, hashes = sys.argv[1], sys.argv[2]
new = {}
path = None
for line in io.open(hashes, encoding='utf-8').read().splitlines():
    found = re.match(r'\s*(source|answers)\D*?(-?\d+)\s*$', line)
    if found:
        new.setdefault(path, {})[found.group(1)] = '%08x' % (int(found.group(2)) & 0xffffffff)
    elif line.strip():
        path = line.strip()
lines = io.open(reference, encoding='utf-8', newline='').read().split('\n')
done = 0
for i, line in enumerate(lines):
    name = line[18:]
    if name in new:
        lines[i] = '%s %s %s' % (new[name]['source'], new[name]['answers'], name)
        done += 1
if done != len(new):
    raise SystemExit('%d of %d paths found' % (done, len(new)))
io.open(reference, 'w', encoding='utf-8', newline='').write('\n'.join(lines))
print('moved %d lexer lines' % done)
