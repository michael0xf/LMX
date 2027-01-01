"""Export the repository's LMX source files at HEAD, including sparse paths."""
import argparse
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[2]
# Besides normal source files, the repository has source fragments, templates,
# code snapshots and test variants. A suffix such as .lm1.h is generated C.
SUFFIXES = (
    '.l1', '.lm1', '.lm2', '.lm2part', '.lm3', '.lmx',
    '.lm1.after_fix', '.lm1.after_wire', '.lm1.txt', '.lm2.txt', '.lmx.txt',
    '.lm2.in', '.lm2.held', '.lm2.snapshot', '.lm2.control', '.lm2.control.b-draft',
    '.lm2.dyn-parts', '.lm2.dyn-refusal', '.lm2.dyn-refusal.rule48retry',
    '.lm3.control', '.lm3.control2', '.lm3.draft', '.lm3.draft-const-r0',
    '.lm3.dyn-refusal', '.lm3.rule48', '.lm3.rule48-callc', '.lm3.rule48-probe',
    '.lm3.rule48.control', '.lm3.rule48.control2', '.lm3.rule48.control3',
    '.lm3.rule48b', '.lm3.rule48b.control', '.lm3.rule48c',
)


def tracked():
    """Yield repository-relative paths and blob IDs in Git order."""
    tree = subprocess.check_output(['git', 'ls-tree', '-rz', 'HEAD'], cwd=ROOT)
    for row in tree.decode().split('\0'):
        if not row:
            continue
        meta, name = row.split('\t', 1)
        if not name.lower().endswith(SUFFIXES):
            continue
        mode, kind, oid = meta.split()
        if mode not in ('100644', '100755') or kind != 'blob':
            raise ValueError(f'Expected a regular source file: {name}')
        yield name, oid


def prefetch(files):
    # A sparse Actions checkout may lack most source blobs. Fetch only those
    # objects in batches instead of making one network request per file.
    available = subprocess.check_output(
        ['git', 'cat-file', '--batch-all-objects', '--unordered', '--batch-check=%(objectname)'],
        cwd=ROOT).decode().splitlines()
    missing = sorted({oid for _, oid in files}.difference(available))
    for start in range(0, len(missing), 1000):
        subprocess.run(['git', '-c', 'fetch.negotiationAlgorithm=noop', 'fetch', '--quiet',
                        '--no-tags', '--no-write-fetch-head', '--no-recurse-submodules',
                        '--filter=blob:none', '--stdin', 'origin'], cwd=ROOT, check=True,
                       input=''.join(oid + '\n' for oid in missing[start:start + 1000]).encode())


def sources():
    """Yield (path, bytes) directly from Git, without line-ending conversion."""
    files = list(tracked())
    if not files:
        raise ValueError('No LMX sources at HEAD')
    prefetch(files)
    with subprocess.Popen(['git', 'cat-file', '--batch'], cwd=ROOT,
                          stdin=subprocess.PIPE, stdout=subprocess.PIPE) as git:
        for name, oid in files:
            git.stdin.write(oid.encode() + b'\n')
            git.stdin.flush()
            header = git.stdout.readline().split()
            if len(header) != 3 or header[:2] != [oid.encode(), b'blob']:
                raise ValueError(f'Missing source blob for {name}')
            data = git.stdout.read(int(header[2]))
            if git.stdout.read(1) != b'\n':
                raise ValueError(f'Incomplete source blob for {name}')
            yield name, data
        git.stdin.close()
        if git.wait():
            raise RuntimeError('git cat-file failed')


def export(dest):
    """Write to a new or empty directory, preserving the repository layout."""
    dest = Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    if any(dest.iterdir()):
        raise ValueError(f'Expected an empty source directory: {dest}')
    count = size = 0
    for name, data in sources():
        path = dest / name
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open('xb') as output:
            output.write(data)
        count += 1
        size += len(data)
    print(f'Exported {count} LMX sources, {size} bytes to {dest}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('dest', type=Path)
    export(parser.parse_args().dest)
