"""Check the Full inventory in a final ZIP or APK, including its exact image hash."""
from hashlib import sha256
import json
from pathlib import Path
import re
import struct
import sys
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent


def require(ok, message):
    if not ok:
        raise ValueError(message)


def check_inventory(report):
    names = (HERE / 'archives.txt').read_text().splitlines()
    rows = [row for row in report['libraries'] if row['path'].endswith('.a')]
    require(all(r['ok'] and r['objects'] == r['mapped'] and not any(
            r[k] for k in ('missingObjects', 'missingSymbols', 'discarded'))
            for r in report['libraries']), 'Missing objects or symbols in the Full image')
    require(report['ok'] and report['sectionsMatch'] and report['exportsMatch'] and
            not report['missing'] and not report['missingExports'] and
            report['mapped'] == report['objects'] == sum(row['mapped'] for row in report['libraries']) and
            report['strong'] > 0 and report['requiredExports'] >=
            len((HERE / 'required-exports.txt').read_text().splitlines()),
            'Full needs a successful pre-strip and post-strip audit')
    require(len(set(names)) == 198 and sorted(Path(r['path']).name for r in rows) == names,
            'Full needs the canonical 196 archives and both TLS archives')
    for row in rows:
        require(row['objects'] and row['strong'] and row['exported'],
                'No code or no public name in ' + row['path'])


def check_image(archive, index, directory, target):
    report = json.loads(archive.read(index))
    check_inventory(report)
    require(report['target'] == target, 'Wrong platform for ' + index)
    name = report['binary']
    require(name and Path(name).name == name, name)
    data = archive.read(directory + name)
    require(set(report['client'].get('shared', {})) == {
                'sqlite3_libversion_number', 'ZSTD_versionNumber', 'LZ4_versionNumber',
                'mz_zip_validate_file_archive'} and
            'glm_sign' in report['client'].get('inline', {}),
            'The required L2 calls are missing from the client report')
    require(report['client']['status'] == 'passed' and
            sha256(data).hexdigest() == report['sha256'] == report['client']['sha256'],
            'Missing L2 test or image changed after verification')
    if target.startswith(('linux-', 'android-')):
        machine = {'arm64': 183, 'x86_64': 62, 'riscv64': 243}[target.split('-')[1]]
        require(name == 'liblmx_full.so' and data[:6] == b'\x7fELF\x02\x01' and struct.unpack_from('<HH', data, 16) == (3, machine), target)
    elif target.startswith('macos-'):
        cpu = 0x100000c if target.endswith('-arm64') else 0x1000007
        require(name == 'liblmx_full.dylib' and data[:4] == b'\xcf\xfa\xed\xfe' and struct.unpack_from('<I', data, 4)[0] == cpu, target)
    elif target in ('windows-x64', 'windows-nt4-x86'):
        pe = struct.unpack_from('<I', data, 60)[0]
        cpu = 0x8664 if target == 'windows-x64' else 0x14c
        require(name.endswith('.dll') and data[:2] == b'MZ' and
                data[pe:pe+4] == b'PE\0\0' and struct.unpack_from('<H', data, pe+4)[0] == cpu and
                struct.unpack_from('<H', data, pe+22)[0] & 0x2000, target)
    else:
        raise ValueError('No validated Full ABI for ' + target)
    print(target, '196 + 2', report['objects'], 'objects,', report['strong'], 'strong symbols')


def verify(path):
    if path.name.startswith(('LMX-Compact-', 'LMX-Embedded-', 'LMX-Loader-', 'LMX-Preview-')):
        return
    with ZipFile(path) as archive:
        names = archive.namelist()
        require(len(names) == len(set(names)), 'Duplicate archive entries')
        if path.suffix == '.apk':
            for abi, target in [('arm64-v8a', 'android-arm64'), ('x86_64', 'android-x86_64')]:
                check_image(archive, 'assets/full/'+abi+'/inventory.json', 'lib/'+abi+'/', target)
        else:
            match = re.fullmatch(r'LMX-(?:Terminal-)?\d+-r\d+-(.+)\.zip', path.name)
            require(match, 'Unrecognized Full archive name: ' + path.name)
            indexes = [n for n in names if n == 'abi/full/inventory.json' or n.endswith('/abi/full/inventory.json')]
            require(len(indexes) == 1, path.name + ' lacks a verified Full payload')
            directory = indexes[0].removesuffix('inventory.json')
            check_image(archive, indexes[0], directory, match[1])
            require(directory + 'check/check.sh' in names and directory + 'bindings/archive.lm2' in names,
                    'Missing L2 adapters in ' + path.name)


if __name__ == '__main__':
    for filename in sys.argv[1:]:
        verify(Path(filename))
