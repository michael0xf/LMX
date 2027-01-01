"""Ship the tested SDK library and the matching guides beside a verified Commander.

The graphics app bundle, terminal, launcher and their checked resources stay
byte-for-byte intact. Only the separate embedding library and guides can change.
"""
from copy import copy
from hashlib import sha256
from pathlib import Path
import json
import re
import sys
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED


def check(condition, label):
    if not condition:
        raise ValueError(label)


def sync(full, sdk, output):
    match = re.fullmatch(r'LMX-(Terminal-)?(\d+-r\d+)-(windows-x64|macos-arm64|macos-x86_64|linux-x86_64)\.zip', full.name)
    check(match, full.name)
    terminal, version, target = match.groups()
    check(not terminal or target == 'linux-x86_64', 'Generate the other terminals from their final desktop ZIP')
    check(re.fullmatch(r'LMX-Embedded-\d+-abi1-r\d+-' + target + r'\.zip', sdk.name), sdk.name)
    folder = output / full.stem
    folder.mkdir(parents=True, exist_ok=True)
    dest = folder / full.name
    prefix = '' if target.startswith('macos-') else 'LMX/'
    lib = 'liblmx.dylib' if not prefix else 'lmx.dll' if target == 'windows-x64' else 'liblmx.so'
    abi = prefix + 'abi/'
    expected = {}
    with ZipFile(full) as original, ZipFile(sdk) as kit:
        for leaf in ('lmx.h', 'lmx_loader.h', 'lmx_module.h', 'exports.txt', 'bindings/files.txt',
                     'pascal/lmx.pas', 'fortran/lmx.f90', 'lmx/_api.py'):
            check(original.read(abi + leaf) == kit.read('LMX-Embedded/' + leaf), leaf)
        changes = {abi + lib: kit.read('LMX-Embedded/' + lib)}
        if not terminal:
            for lang in ('ru', 'en'):
                path = f'html/commander-download.{lang}.md'
                text = Path(path).read_text(encoding='utf8')
                # The public site still describes the previous release during packaging.
                edits = json.loads(Path('tools/platforms/site-text.json').read_text(encoding='utf8'))
                if edits['from'] in text:
                    text = text.replace(edits['from'].replace('-r', '-abi1-r'), version.replace('-r', '-abi1-r'))
                    text = text.replace(edits['from'], version)
                    def expand(value):
                        return value.replace('{version}', version).replace('{sdk}', version.replace('-r', '-abi1-r'))
                    for before, after in edits['changes'][path]:
                        text = text.replace(expand(before), expand(after))
                text = re.sub(r'\]\((?=read\.html\?|verify-downloads\.)',
                              '](https://michael0xf.github.io/LMX/html/', text)
                changes[prefix + 'README.' + lang + '.md'] = text.encode()
        # The signed Mac bundle is opaque. Place current guides beside it.
        extra = {'README.ru.md', 'README.en.md'} if not prefix else set()
        check(changes.keys() - set(original.namelist()) == extra, 'Missing SDK library or guide')
        with ZipFile(dest, 'x') as archive:
            for item in original.infolist():
                name = item.filename
                check(name not in expected and not name.startswith('/') and '..' not in name.split('/'), name)
                data = original.read(item)
                if name in changes:
                    data = changes[name]
                expected[name] = (sha256(data).digest(), item.external_attr)
                archive.writestr(copy(item), data, compresslevel=9)
            for name in sorted(extra):
                item = ZipInfo(name, (2000, 1, 1, 0, 0, 0))
                item.external_attr = 0o100644 << 16
                data = changes[name]
                expected[name] = (sha256(data).digest(), item.external_attr)
                archive.writestr(item, data, ZIP_DEFLATED)
    with ZipFile(dest) as archive:
        for item in archive.infolist():
            check((sha256(archive.read(item)).digest(), item.external_attr) == expected.pop(item.filename), item.filename)
        check(not expected, 'Lost files')
    line = f'{sha256(dest.read_bytes()).hexdigest()}  {dest.name}\n'
    (folder / 'SHA256SUMS').write_text(line, encoding='ascii')
    print(line, end='')


if __name__ == '__main__':
    sync(*map(Path, sys.argv[1:]))
