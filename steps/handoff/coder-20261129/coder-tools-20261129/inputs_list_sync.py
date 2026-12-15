# coder: put into selfbuild/inputs.list the fixture files of tests/graph that stand in the tree and are not listed,
# and the files given as arguments; every added line is reported. Nothing is removed.
#   python -I inputs_list_sync.py SELFBUILD_DIR [path ...]
import io
import os
import sys

root = sys.argv[1]
extra = sys.argv[2:]
path = os.path.join(root, 'inputs.list')
text = io.open(path, 'r', encoding='utf-8', newline='').read()
assert '\r' not in text, 'inputs.list holds CR'
lines = [line for line in text.split('\n') if line]
listed = set(lines)
assert len(listed) == len(lines), 'a line of inputs.list repeats'
have = set()
for folder in ('tests/graph', 'tests/dyn'):
    for name in os.listdir(os.path.join(root, folder)):
        if name.endswith('.py') or name.endswith('.pyc'):
            continue
        have.add(folder + '/' + name)
missing = sorted(have - listed)
add = missing + [item for item in extra if item not in listed]
out = ''.join(line + '\n' for line in lines) + ''.join(line + '\n' for line in add)
if add:
    io.open(path, 'w', encoding='utf-8', newline='').write(out)
print('listed before', len(lines), 'added', len(add), 'listed after', len(lines) + len(add))
for line in add:
    print('  ' + line)
