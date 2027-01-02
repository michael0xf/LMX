"""Read release evidence directly from the payload for one ABI."""
from hashlib import sha256
import json
from pathlib import Path
import sys
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path[:0] = [str(HERE.parent), str(ROOT / 'tools/platforms')]
from identifiers import canonical, exact, unique, validate
from verify import check_image, check_inventory, require
import verify_freedos
import verify_full

ABI = {'android-arm64': 'arm64-v8a', 'android-x86_64': 'x86_64'}
MIR = 'mir-linux-x86_64'
WASI = 'wasm-wasi-node'
DOS = 'freedos-x86'
NT = 'windows-nt4-x86'


def checked_json(data):
    def pairs(items):
        obj = dict(items)
        require(len(obj) == len(items), 'Repeated JSON field')
        return obj
    return json.loads(data, object_pairs_hook=pairs)


def source(target):
    return 'linux-x86_64' if target == MIR else target


def build_ids():
    data = checked_json((ROOT/'.github/library-inputs.json').read_bytes())
    return unique([t for row in data['sources'] for t in row['targets']], 'library-inputs.json')


def catalog_rows():
    groups = {}
    aliases = {'windows-x86_64': 'windows-x64', 'windows-i686': NT, 'freedos-i386': DOS,
               'linux-x86_64-gnu': 'linux-x86_64', 'linux-arm64-gnu': 'linux-arm64'}
    for row in checked_json((ROOT/'tools/platforms/catalog.json').read_bytes())['targets']:
        if row['loader']:
            label = row['loader'][0]
            key = aliases.get(label, label)
            if len(row['loader']) > 1:
                require(row['loader'] == ['linux-x86_64-gnu','linux-x86_64-musl'], row['loader'])
        else:
            key = {'commander-mir': MIR, 'commander-wasi': WASI}[row['previewNote']]
        require(key not in groups, 'Duplicate target '+key)
        files = [row.get('previews', {}).get(view, row.get(view)) for view in ('window','terminal')]
        require(all(name and name.endswith(('.zip','.apk')) for name in files), key)
        groups[key] = list(dict.fromkeys(files))
    return groups


def digest(blob):
    return sha256(blob).hexdigest()


def inspect(path, target):
    summary = dict(target=target, file=path.name, sha256=digest(path.read_bytes()))
    if target == DOS:
        report = verify_freedos.verify(path)
        summary.update(archives=report['archives'], image=report['sha256'])
        return summary
    if target in (NT, WASI):
        verify_full.verify(path)
    platform = source(target)
    with ZipFile(path) as z:
        names = z.namelist()
        require(len(names) == len(set(names)), 'Duplicate ZIP entries')
        if path.suffix == '.apk':
            require({n.split('/')[1] for n in names if n.endswith('/liblmx_full.so')} == set(ABI.values()),
                    'Unexpected or absent Full APK architecture')
            abi = ABI[target]
            index = 'assets/full/'+abi+'/inventory.json'
            check_image(z, index, 'lib/'+abi+'/', target)
            report = checked_json(z.read(index))
            ids = [row['library'] for row in report['libraries'] if row['members'] > 0]
            exact(ids, abi)
            summary.update(archives=dict.fromkeys(ids, report['sha256']), image=report['sha256'])
            return summary
        root, = [n[:-len('contents.json')] for n in names if n.endswith('abi/full/contents.json')]
        read = lambda name: z.read(root+name)
        data = lambda name: checked_json(read(name))
        manifest = data('contents.json')
        files = [n[len(root):] for n in names if n.startswith(root) and not n.endswith('/')
                 and n != root+'contents.json']
        validate(platform, manifest, files)
        hashes = {}
        for name in canonical():
            content = read(name)
            require(len(content) > 68 and content.startswith(b'!<arch>\n'), name)
            hashes[name] = digest(content)
        require(len(set(hashes.values())) == len(hashes), 'Repeated archive contents')
        if 'archiveSHA256' in manifest:
            require(hashes == manifest['archiveSHA256'], 'Archive changed after build')
        if target == WASI:
            image = summary['sha256']
        elif target in (NT, 'windows-x64', 'linux-riscv64-musl', *ABI):
            check_image(z, root+'inventory.json', root, platform)
            image = data('inventory.json')['sha256']
        else:
            report = data('report.json')
            check_inventory(report)
            loader = data('loader.json')
            exact(list(loader['resolvedByArchive']), target)
            require(not loader['missing'] and min(loader['resolvedByArchive'].values()) > 0, target)
            image = digest(read(Path(report['binary']).name))
        summary.update(archives=hashes, image=image)
    return summary
