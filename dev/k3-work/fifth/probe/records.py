"""Records of parser-set-reference.txt: `list N..` writes the paths of the records N to a file; `diff FILE N..` compares the probe's dumps in FILE with the reference."""
import io
import os
import sys
import difflib

REF = os.environ.get('LMX_REF', 'lmx-dev/kernel-3/tests/parser-set-reference.txt')


def records():
    data = io.open(REF, 'rb').read()
    at = 0
    out = {}
    while at < len(data):
        end = data.index(b'\n', at)
        head = data[at:end].split()
        number, path_len, tree_len = int(head[1]), int(head[2]), int(head[3])
        start = end + 1
        path = data[start:start + path_len].decode('utf-8')
        tree = data[start + path_len:start + path_len + tree_len].decode('utf-8')
        out[number] = (path, tree)
        at = start + path_len + tree_len
    return out


def main():
    mode = sys.argv[1]
    all_records = records()
    if mode == 'list':
        for n in sys.argv[2:]:
            print(all_records[int(n)][0])
        return
    text = io.open(sys.argv[2], encoding='utf-8', errors='replace').read()
    dumps = {}
    for block in text.split('\n\n'):
        lines = block.strip('\n').split('\n')
        if lines and lines[0]:
            dumps[lines[0]] = '\n'.join(lines[1:]) + '\n'
    for n in sys.argv[3:]:
        path, tree = all_records[int(n)]
        got = dumps.get(path)
        if got is None:
            print(n, path, 'NOT PROBED')
        elif got.rstrip('\n') == tree.rstrip('\n'):
            print(n, path, 'EQUAL')
        else:
            print(n, path, 'DIFFERS')
            sys.stdout.write('\n'.join(difflib.unified_diff(tree.rstrip('\n').split('\n'), got.rstrip('\n').split('\n'), 'reference', 'read', lineterm='', n=2)) + '\n')


main()
