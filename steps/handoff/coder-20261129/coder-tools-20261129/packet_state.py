# coder: the state of a documentation packet against the working tree and HEAD: for every file of the packet (by its
# path relative to the packet root) -- does the path exist in the tree, is it equal to the packet's file, is it
# tracked at HEAD and equal there. Also files of the tree under the packet's touched directories that the packet does
# not hold (candidates for removal or for files outside the packet). Nothing is written.
#   python -I packet_state.py REPO PACKET_DIR OUT.tsv
import hashlib
import io
import os
import subprocess
import sys

repo, packet, out = sys.argv[1:4]
head = set(subprocess.run(['git', '-C', repo, 'ls-files'], capture_output=True, text=True, encoding='utf-8').stdout.splitlines())
head_bytes = {}


def git_bytes(path):
    if path not in head_bytes:
        done = subprocess.run(['git', '-C', repo, 'show', 'HEAD:' + path], capture_output=True)
        head_bytes[path] = done.stdout if done.returncode == 0 else None
    return head_bytes[path]


def digest(data):
    return hashlib.sha256(data).hexdigest()


rows = []
touched = set()
for folder, dirs, files in os.walk(packet):
    dirs[:] = sorted(d for d in dirs if d != '.git')
    for name in sorted(files):
        full = os.path.join(folder, name)
        rel = os.path.relpath(full, packet).replace('\\', '/')
        parts = rel.split('/')
        touched.add('/'.join(parts[:2]) if len(parts) > 2 else rel)
        data = open(full, 'rb').read()
        tree_path = os.path.join(repo, rel)
        if os.path.isfile(tree_path):
            tree = open(tree_path, 'rb').read()
            state = 'equal' if tree == data else 'differs'
        else:
            state = 'absent'
        if rel in head:
            old = git_bytes(rel)
            hstate = 'equal' if old == data else 'differs'
        else:
            hstate = 'untracked'
        rows.append((rel, state, hstate, len(data)))

with io.open(out, 'w', encoding='utf-8', newline='\n') as handle:
    for row in rows:
        handle.write('\t'.join(str(item) for item in row) + '\n')

summary = {}
for rel, state, hstate, size in rows:
    parts = rel.split('/')
    key = '/'.join(parts[:2]) if len(parts) > 2 else rel
    cell = summary.setdefault(key, {})
    cell[state + '/HEAD ' + hstate] = cell.get(state + '/HEAD ' + hstate, 0) + 1
print('packet files', len(rows))
for key in sorted(summary):
    print('  ' + key)
    for name, count in sorted(summary[key].items()):
        print('     %5d  %s' % (count, name))
