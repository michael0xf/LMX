"""Write a candidate commit without changing any ref. Only the two distribution directories are filtered."""
import functools
import hashlib
import os
from pathlib import Path
import subprocess
import sys
import zlib


def git(*args):
    return subprocess.check_output(['git', *args]).strip()


if len(sys.argv) != 2 or git('rev-parse', '--is-shallow-repository') != b'false':
    sys.exit('Usage: python3 drop_packages.py REVISION (full history required)')
tip = git('rev-parse', '--verify', sys.argv[1]+'^{commit}')
objects = Path(os.fsdecode(git('rev-parse', '--git-path', 'objects')))
reader = subprocess.Popen(['git', 'cat-file', '--batch'], stdin=subprocess.PIPE, stdout=subprocess.PIPE)


def read(oid, kind):
    reader.stdin.write(oid+b'\n')
    reader.stdin.flush()
    name, actual, count = reader.stdout.readline().split()
    assert (name, actual) == (oid, kind)
    data = reader.stdout.read(int(count))
    assert reader.stdout.read(1) == b'\n'
    return data


def write(kind, data):
    raw = kind+b' '+str(len(data)).encode()+b'\0'+data
    name = hashlib.sha1(raw).hexdigest()
    path = objects/name[:2]/name[2:]
    path.parent.mkdir(exist_ok=True)
    if not path.exists():
        tmp = path.with_suffix('.tmp-'+str(os.getpid()))
        tmp.write_bytes(zlib.compress(raw))
        os.replace(tmp, path)
    return name.encode()


removed = set()


@functools.lru_cache(None)
def clean(oid, prefix):
    data = read(oid, b'tree')
    out = bytearray()
    at = 0
    while at < len(data):
        end = data.index(b'\0', at)
        mode, name = data[at:end].split(b' ', 1)
        child = data[end+1:end+21]
        at = end+21
        path = prefix+name+b'/'
        if mode == b'40000' and any(root.startswith(path) or path.startswith(root) for root in roots):
            new = clean(child.hex().encode(), path)
            if not new:
                continue
            child = bytes.fromhex(new.decode())
        elif prefix.startswith(roots) and name.lower().endswith((b'.zip', b'.apk', b'.sig')):
            removed.add(child.hex())
            continue
        out.extend(mode+b' '+name+b'\0'+child)
    if data == out:
        return oid
    return write(b'tree', bytes(out)) if out else None


roots = (b'html/downloads/', b'dev/commander/releases/')
mapping = {}
for line in git('rev-list', '--reverse', '--topo-order', '--parents', tip).splitlines():
    old, *parents = line.split()
    data = read(old, b'commit')
    header, message = data.split(b'\n\n', 1)
    fields = header.split(b'\n')
    tree = fields[0].split()[1]
    after = clean(tree, b'')
    if tree == after and all(mapping[p] == p for p in parents):
        mapping[old] = old
        continue
    result = [b'tree '+after]
    skip = False
    for field in fields[1:]:
        if not field.startswith(b' '):
            skip = field.startswith((b'gpgsig ', b'gpgsig-sha256 ', b'mergetag '))
        if not skip:
            result.append(b'parent '+mapping[field[7:]] if field.startswith(b'parent ') else field)
    mapping[old] = write(b'commit', b'\n'.join(result)+b'\n\n'+message)
reader.stdin.close()
assert reader.wait() == 0
candidate = mapping[tip]
assert len(mapping) == int(git('rev-list', '--count', candidate))
for line in git('diff-tree', '--no-renames', '--name-status', '-r', tip, candidate).splitlines():
    assert line.startswith(tuple(b'D\t'+root for root in roots)) and line.lower().endswith((b'.zip', b'.apk', b'.sig')), line
print('commits', len(mapping), 'rewritten', sum(a != b for a,b in mapping.items()), 'purged blobs', len(removed), file=sys.stderr)
print(candidate.decode())
