"""The library identity contract shared by build, distribution and tests."""
from hashlib import sha256
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent


def unique(values, label):
    if not isinstance(values, list) or not all(isinstance(v, str) for v in values):
        raise ValueError('Expected list of names in ' + label)
    if len({v.casefold() for v in values}) != len(values):
        raise ValueError('Repeated name in ' + label)
    return set(values)


def canonical(path=HERE/'archives.txt'):
    names = path.read_text(encoding='ascii').splitlines()
    if (len(unique(names, 'archives.txt')) != 198 or names != sorted(names)
            or not all(re.fullmatch(r'lib[\w+.-]+\.a', n, re.ASCII) for n in names)):
        raise ValueError('Expected 198 sorted, distinct archive names in archives.txt')
    return names


def exact(values, label):
    actual = unique(values, label)
    expected = set(canonical())
    if actual != expected:
        raise ValueError(f'{label}: missing {sorted(expected-actual)}, unexpected {sorted(actual-expected)}')


def validate(target, manifest, files, *, staged=False):
    """Allow partial NT and WASI inputs only upstream of the second build stage."""
    expected = set(canonical())
    present = unique(manifest['present'], 'present')
    missing = unique(manifest['missing'], 'missing')
    if target != manifest['target'] or present - expected or missing != expected - present:
        raise ValueError('Wrong target or inconsistent build inventory for ' + target)
    if not staged or target not in ('windows-nt4-x86', 'wasm-wasi-node'):
        exact(manifest['present'], target)
    physical = unique(files, 'physical files')
    if unique(manifest['files'], 'files') != physical:
        raise ValueError('File inventory differs from package for ' + target)
    support = set()
    if target.startswith('windows-'):
        support = {'liblmx_full.dll.a'}
    elif target == 'freedos-x86':
        from verify_freedos import SERVICES
        support = SERVICES
        if not support <= physical or unique(manifest['services'], 'services') != support:
            raise ValueError('Incomplete FreeDOS runtime')
    if {n for n in physical if n.lower().endswith('.a')} - support != present:
        raise ValueError('Physical archives differ from declared identifiers for ' + target)


def validate_files(folder, target, manifest, *, staged=False):
    paths = [p.relative_to(folder).as_posix() for p in folder.rglob('*')
             if p.is_file() and p != folder/'contents.json']
    validate(target, manifest, paths, staged=staged)
    hashes = {}
    for name in manifest['present']:
        data = (folder / name).read_bytes()
        if len(data) <= 68 or not data.startswith(b'!<arch>\n'):
            raise ValueError('Empty or invalid archive ' + name)
        hashes[name] = sha256(data).hexdigest()
    if len(set(hashes.values())) != len(hashes):
        raise ValueError('One archive supplied under multiple names for ' + target)
    if 'archiveSHA256' in manifest and manifest['archiveSHA256'] != hashes:
        raise ValueError('Archive bytes changed after compilation for ' + target)
    return hashes
