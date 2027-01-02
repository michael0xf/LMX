"""Verify static and dynamic Full inventories in a finished NT or WASI ZIP."""
from hashlib import sha256
import json
from pathlib import Path
import sys
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"full"))
from identifiers import canonical, validate

EXPECTED = set(canonical())


def require(condition, message):
    if not condition:
        raise ValueError(message)


def verify(path):
    with ZipFile(path) as archive:
        members = archive.namelist()
        require(len(members) == len(set(members)), 'Duplicate entries in '+path.name)
        windows = 'LMX/abi/full/contents.json' in members
        root = 'LMX/abi/full/' if windows else 'abi/full/'
        read = lambda name: archive.read(root+name)
        data = lambda name: json.loads(read(name))
        digest = lambda name: sha256(read(name)).hexdigest()
        catalog = data('contents.json')
        files = {p[len(root):] for p in members if p.startswith(root) and not p.endswith('/')}
        validate('windows-nt4-x86' if windows else 'wasm-wasi-node', catalog, sorted(files - {'contents.json'}))
        require(catalog['target'] == ('windows-nt4-x86' if windows else 'wasm-wasi-node'), 'Check ABI target')
        require(len(EXPECTED) == 198 and set(catalog['present']) == EXPECTED and not catalog['missing']
                and set(f for f in files if f.endswith('.a') and f != 'liblmx_full.dll.a') == EXPECTED,
                'Check Full archive names')
        for name in EXPECTED:
            with archive.open(root+name) as stream:
                require(stream.read(8) == b'!<arch>\n', name)
        report = data('report.json')
        if windows:
            require(report['ok'] and report['l2Linked'] and report['archives'] == len(EXPECTED)
                    and set(report['libraries']) == EXPECTED and min(report['libraries'].values()) > 0
                    and not report['missing'] and not report['missingExports']
                    and report['sha256'] == digest('lmx_full.dll')
                    and len(set(read('check/exports.txt').splitlines())) == report['exports']
                    and read('liblmx_full.dll.a').startswith(b'!<arch>\n'), 'Check PE32 Full')
            for test in ('nt-static','nt-dynamic','test-pair','nt-pair-dll','l2/nt-l2','l2/nt-l2-static'):
                require('check/'+test+'.exe' in files, test)
            return dict(static=len(EXPECTED),dynamic=len(report['libraries']),image=report['sha256'])
        providers, links = data('providers.json'), data('link.json')
        require(report['verifiedArchives'] == 198 and not providers['node'] and not providers['builtins']
                and set(providers['wasm']) == set(providers['archives']) == set(links) == EXPECTED
                and {'check/l2/static.wasm','check/l2/dynamic.wasm','full.mjs'} <= files,
                'Check WASI coverage')
        seen = set()
        for module, record in providers['modules'].items():
            require(module.endswith('.wasm') and digest(module) == record['sha256'], module)
            for lib in record['archives']:
                pair = links[lib]
                require(lib not in seen and pair['module'] == module and pair['exports']
                        and pair['sha256'] == digest(lib), lib)
                seen.add(lib)
        require(seen == EXPECTED, 'Check WASM exports')
        return dict(static=len(EXPECTED),dynamic=len(seen),modules=len(providers['modules']))


if __name__ == '__main__':
    for name in sys.argv[1:]:
        print(Path(name).name, verify(Path(name)))
