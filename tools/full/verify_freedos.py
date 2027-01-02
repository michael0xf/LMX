"""Compare FreeDOS Full ZIP contents with archives.txt, independently of the build report.

python3 -B tools/full/verify_freedos.py --published --allow-partial /tmp/dos-full35/*.zip
Omit --allow-partial for release checks. This inventory does not run the clients.
"""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import re
from struct import unpack_from
import subprocess
import sys
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
FULL = 'LMX/ABI/FULL/'
MAP = FULL + 'FILES.TXT'
SERVICES = {'libsupport.a', 'libpthread.a', 'libwatt.a'}
EXPECTED = (HERE / 'archives.txt').read_text(encoding='ascii').splitlines()


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def unique(names, label):
    require(isinstance(names, list) and all(isinstance(n, str) for n in names), label)
    require(len(names) == len({n.upper() for n in names}), f'Duplicate in {label}')
    return set(names)


def short_paths(archive):
    """The outer ZIP must survive extraction on an 8.3 volume. SOURCE.ZIP stays intact."""
    paths = unique(archive.namelist(), 'ZIP paths')
    files = set()
    for path in sorted(paths):
        parts = path.rstrip('/').split('/')
        for part in parts:
            require(re.fullmatch(r"[\w!#$%&'()@^~{}\x60-]{1,8}(?:\.[\w!#$%&'()@^~{}\x60-]{1,3})?",
                                 part, re.ASCII)
                    and not re.fullmatch(r'CON|PRN|AUX|NUL|COM[1-9]|LPT[1-9]', part.split('.')[0].upper()),
                    f'Invalid DOS 8.3 path: {path}')
        if not path.endswith('/'):
            files.add(path)
    folded = {p.upper() for p in files}
    for path in files:
        require(not any(str(p).upper() in folded for p in Path(path).parents), f'File as directory: {path}')
    return files


def read_map(archive, files):
    require(MAP in files, f'Missing {MAP}')
    mapped = {}
    for line in archive.read(MAP).decode('ascii').splitlines():
        match = re.fullmatch(r'([^ /\\]+)  ([a-zA-Z0-9_+.-]+)', line)
        require(match is not None, f'Invalid FILES.TXT line: {line!r}')
        short, original = match.groups()
        require(short not in mapped and original not in ('.', '..'), f'Duplicate or invalid mapping: {line}')
        suffix = '.JSN' if original.endswith('.json') else Path(original).suffix.upper()
        require(Path(short).suffix.upper() == suffix, f'Wrong 8.3 extension: {line}')
        mapped[short] = original
    names = unique(list(mapped.values()), 'original filenames')
    actual = {f[len(FULL):] for f in files if f.startswith(FULL) and f != MAP}
    require(set(mapped) == actual, f'FILES.TXT differs from ZIP: {sorted(actual ^ mapped.keys())}')
    require('contents.json' in names, 'Missing contents.json')
    return {name: FULL + short for short, name in mapped.items()}


def object_count(name, data):
    """Inspect each ar member, not just the first few bytes of the library."""
    require(data.startswith(b'!<arch>\n'), f'{name}: expected an ar archive')
    offset, objects, symbols = 8, set(), []
    while offset < len(data):
        header = data[offset:offset + 60]
        require(len(header) == 60 and header[58:] == b'`\n' and header[48:58].strip().isdigit(),
                f'{name}: invalid ar header at {offset}')
        member = header[:16].rstrip()
        size = int(header[48:58])
        start = offset + 60
        end = start + size
        require(end + size % 2 <= len(data), f'{name}: truncated ar member')
        if member == b'/':
            require(size >= 4 and not symbols, f'{name}: invalid ar symbol index')
            count, = unpack_from('>I', data, start)
            require(count and 4 + 5 * count <= size, f'{name}: empty or invalid symbol index')
            symbols = unpack_from(f'>{count}I', data, start + 4)
        elif member != b'//':
            require(size >= 20, f'{name}: truncated object')
            machine, sections, _, table, count, optional, flags = unpack_from('<HHIIIHH', data, start)
            require(machine == 0x14c and sections > 0 and not optional and not flags & 2
                    and 20 + 40 * sections <= size and table + 18 * count <= size,
                    f'{name}: expected an i386 COFF object at {offset}')
            objects.add(offset)
        offset = end + size % 2
    require(objects and symbols and set(symbols) <= objects, f'{name}: missing objects or broken symbol index')
    return len(objects)


def package(archive, compact):
    files = short_paths(archive)
    require(archive.testzip() is None, f'Corrupt ZIP: {archive.filename}')
    require({'LMX/PACKAGE.LMX', 'LMX/LMX.EXE'} <= files, 'Missing FreeDOS package descriptor or entry')
    descriptor = archive.read('LMX/PACKAGE.LMX').decode('ascii').splitlines()
    fields = re.findall(r'^    (\w+): "([^"]+)"$', '\n'.join(descriptor), re.M)
    require(len(dict(fields)) == len(fields), 'Duplicate fields in FreeDOS descriptor')
    fields = dict(fields)
    name = 'loader' if compact else 'lmx'
    require(fields.get('platform') == 'freedos-i386' and fields.get('entry') == 'LMX/LMX.EXE'
            and fields.get('name') in (name, name + '-terminal')
            and re.fullmatch(r'\d+-r\d+', fields.get('version', '')), 'Invalid FreeDOS descriptor')
    return files, fields


def verify_compact(path):
    with ZipFile(path) as z:
        files, fields = package(z, compact=True)
        require({'LMX/ABI/LIBLMX.A', 'LMX/LOADER.LMX', 'LMX/SOURCE.ZIP', 'LMX/REBUILD.BAT'} <= files
                and not any(f.upper().startswith(FULL) for f in files), 'Invalid FreeDOS Compact contents')
        object_count('LIBLMX.A', z.read('LMX/ABI/LIBLMX.A'))
        return dict(version=fields['version'], variant=fields['name'])


def verify(path, *, allow_partial=False):
    path = Path(path)
    expected = unique(EXPECTED, 'archives.txt')
    require(len(expected) == 198, 'Expected 198 identifiers in archives.txt')
    with ZipFile(path) as z:
        files, fields = package(z, compact=False)
        paths = read_map(z, files)
        index = json.loads(z.read(paths['contents.json']))
        require(isinstance(index, dict) and index.get('target') == 'freedos-x86', 'Wrong contents.json target')
        require(unique(index.get('files'), 'contents.json files') == paths.keys() - {'contents.json'},
                'contents.json files disagree with FILES.TXT')
        # The loader and language clients live outside ABI/FULL. They cannot
        # contribute to coverage or stand in for a missing target archive.
        archives = {n for n in paths if n.lower().endswith('.a')}
        services = archives & SERVICES
        require(unique(index.get('services', []), 'contents.json services') == services,
                'contents.json services disagree with the actual service archives')
        libraries = archives - services
        require(libraries <= expected, f'Unexpected archives: {sorted(libraries - expected)}')
        missing = expected - libraries
        require(unique(index.get('present'), 'contents.json present') == libraries and
                unique(index.get('missing'), 'contents.json missing') == missing,
                'contents.json present/missing disagree with the actual archives')
        objects, hashes = {}, {}
        for name in sorted(archives):
            data = z.read(paths[name])
            objects[name] = object_count(name, data)
            hashes[name] = sha256(data).hexdigest()
        require(len(set(hashes.values())) == len(hashes), 'One archive supplied under multiple names')
        require(not missing or allow_partial, f'Missing {len(missing)} libraries: {sorted(missing)}')
        require(allow_partial or services == SERVICES, f'Missing services: {sorted(SERVICES - services)}')
        return dict(file=path.name, sha256=sha256(path.read_bytes()).hexdigest(),
                    size=path.stat().st_size, unpacked=sum(i.file_size for i in z.infolist()),
                    version=fields['version'], variant=fields['name'], present=len(libraries),
                    missing=sorted(missing), objects=sum(objects[n] for n in libraries),
                    archives={n: hashes[n] for n in sorted(libraries)}, services=sorted(services),
                    service_hashes={n: hashes[n] for n in sorted(services)},
                    mapping={n: paths[n][len(FULL):] for n in sorted(paths)})


def check_pair(first, second):
    require({first['variant'], second['variant']} == {'lmx', 'lmx-terminal'}
            and first['version'] == second['version'], 'Expected graphical and terminal Full of one version')
    for key in ('mapping', 'archives', 'missing', 'service_hashes'):
        require(first[key] == second[key], f'FreeDOS Full variants disagree on {key}')


def check_published(results):
    install = ROOT / 'lmx-dev/libraries/install'
    env = dict(os.environ, PUBLISHER=(install / 'modules.v2.pub').read_text().strip())
    output = subprocess.check_output([sys.executable, '-B', 'tools/platforms/catalogue-state.py'],
                                     cwd=ROOT, env=env, text=True)
    require(output.strip() == 'changed=no', 'Signed catalogue differs from the current download manifests')
    catalog = json.loads((ROOT / 'tools/platforms/catalog.json').read_text())
    target, = (t for t in catalog['targets'] if 'freedos-i386' in t['loader'])
    for result in results:
        name, tag = result['file'], result['version']
        require(name == target['window' if result['variant'] == 'lmx' else 'terminal'],
                f'Unexpected published name: {name}')
        rows = (ROOT / 'html/downloads' / tag / 'SHA256SUMS').read_text().splitlines()
        require(f"{result['sha256']}  {name}" in rows, f'Published checksum mismatch: {name}')
        require(catalog['sizes'][name] == {k: result[k] for k in ('size', 'unpacked')},
                f'Published size mismatch: {name}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('zip', nargs='+', type=Path, help='one Full ZIP or the two variants of a release')
    parser.add_argument('--allow-partial', action='store_true', help='diagnose incomplete historical builds')
    parser.add_argument('--published', action='store_true', help='check the current signed catalogue and site')
    args = parser.parse_args()
    if len(args.zip) > 2:
        parser.error('Supply one or two ZIPs')
    results = [verify(p, allow_partial=args.allow_partial) for p in args.zip]
    if len(results) == 2:
        check_pair(*results)
    if args.published:
        check_published(results)
    print(json.dumps(results, indent=2))


if __name__ == '__main__':
    main()
