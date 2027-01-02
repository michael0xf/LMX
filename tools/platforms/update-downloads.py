"""Measure approved release files, render the site locally and emit line edits.

Run from a clean checkout. This script changes its working tree and local index.
It never commits or writes to a remote. SITE lines carry a numbered JSON stream.
For each [path, old_blob, new_blob, edits] apply [start, stop, replacement] edits
in order to text.split('\\n'), then join with '\\n'. Null blob IDs denote missing
files. Verify both blob IDs before publishing any of the changes.

In site-release.json, "wasm", "freedos" and "nt4" can advance independently of
"version" and "sdk". Omit a platform to keep its current files during a
selective update or include it in the next common release. To add Linux
ARM64 on a common release, specify "add": ["linux-arm64-gnu"] once.
"""
import argparse
import difflib
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from zipfile import ZipFile

import catalog
from measure import measure
from verify_full import verify
from full import verify_freedos
from release_packages import (BASE, FREEDOS_SUFFIX, NT4_FULL_SUFFIX, NT4_SUFFIXES, PACKAGE,
                              freedos_editions, freedos_version, inventory, nt4_editions, nt4_version)

REGISTRY = 'tools/platforms/catalog.json'
WASI_SUFFIX = '-wasm-wasi-node-full198.zip'
GUIDES = {f'html/{page}.{lang}.md'
          for page in ('language', 'commander-download', 'verify-downloads', 'c-api')
          for lang in ('en', 'ru')}
PAGES = GUIDES | {'index.html', 'html/index.html', 'html/index.en.md', 'html/index.ru.md'}


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def load(path):
    return json.loads(Path(path).read_text(encoding='utf8'))


def git(*args):
    return subprocess.check_output(['git', *args], text=True).strip()


def generate(*args):
    subprocess.run([sys.executable, '-B', 'tools/platforms/catalog.py', *args], check=True)


def release_names(request, old_files, previous, old_sdk):
    version, sdk = request.get('version'), request.get('sdk')
    independent = {'wasm': WASI_SUFFIX, 'freedos': FREEDOS_SUFFIX, 'nt4': NT4_SUFFIXES}
    require(set(request) <= {'version', 'sdk', 'add', *independent} and
            all(isinstance(v, str) and re.fullmatch(r'[1-9]\d*-r(?:0|[1-9]\d*)', v)
                for v in (version, *(request.get(key, version) for key in independent)))
            and sdk == version.replace('-r', '-abi1-r'), 'Check version, sdk, wasm, freedos and nt4 in site-release.json')
    require(tuple(map(int, version.split('-r'))) >= tuple(map(int, previous.split('-r'))),
            'Refusing to roll back the common release')
    if 'add' in request:
        require(request['add'] == [catalog.ARM64] and version != previous and
                not any(name.endswith(catalog.ARM64_SUFFIX) for name in old_files),
                'Add Linux ARM64 only once, with a new common release')
    require(sum(name.endswith(WASI_SUFFIX) for name in old_files) == 1, 'Expected one WASI ZIP')
    if 'freedos' in request or any(name.endswith(FREEDOS_SUFFIX) for name in old_files):
        freedos_version(old_files)
    if 'nt4' in request or any(name.endswith(NT4_SUFFIXES) for name in old_files):
        nt4_version(old_files)
    rename = {}
    for name in old_files:
        old = catalog.version(name)
        platform = next((key for key, suffix in independent.items() if name.endswith(suffix)), None)
        if platform:
            tag = request.get(platform, old if previous == version else version)
            require(tuple(map(int, tag.split('-r'))) >= tuple(map(int, old.split('-r'))),
                    f'Refusing to roll back {platform} from {old} to {tag}')
        else:
            require(old in (previous, old_sdk), f'Unexpected current version for {name}')
            tag = sdk if old == old_sdk else version
        rename[name] = name.replace(old, tag, 1)
    require(len(set(rename.values())) == len(old_files), 'Duplicate release filename')
    require(any(old != new for old, new in rename.items()), 'Site already points to this release')
    return rename


def pins(names, version):
    expected = {}

    def add(name, digest):
        require(re.fullmatch(PACKAGE, name) and re.fullmatch('[0-9a-f]{64}', digest),
                f'Invalid publication entry for {name}')
        require(expected.setdefault(name, digest) == digest, f'Conflicting approval for {name}')

    for group in ('kit', 'platform'):
        for name, item in load(f'.github/{group}-publication.json').items():
            if name in names:
                require(group == 'platform' or not name.endswith((FREEDOS_SUFFIX, *NT4_SUFFIXES)),
                        'FreeDOS and NT4 require platform-publication.json')
                add(name, item['sha256'])
    if any(name.endswith('.apk') for name in names):
        android = load('.github/android-publication.json')
        require(android['version'] == version, 'APK version mismatch')
        for name in (f'LMX-{version}-android.apk', f'LMX-Compact-{version}-android.apk'):
            add(name, android['sha256'][name])
    require(set(expected) == names, f'Check approvals for {sorted(names ^ expected.keys())}')
    return expected


def native_payloads(rename, addition):
    """Map each common Full file to every ABI it must provide, including both APK ABIs."""
    from full.coverage import inventory as coverage
    payloads = {}
    for target, files in coverage.catalog_rows().items():
        if target not in (coverage.NT, coverage.DOS, coverage.WASI):
            for old in files:
                payloads.setdefault(rename[old], []).append(target)
    if addition:
        for view in catalog.views:
            payloads[addition[view]] = ['linux-arm64']
    return payloads


def check_arm64(path):
    """Validate the ABI shared by both Compact and Full editions and the SDK."""
    sdk = path.name.startswith('LMX-Embedded-')
    full = not sdk and not path.name.startswith('LMX-Compact-')
    terminal = path.name.startswith(('LMX-Terminal-', 'LMX-Compact-Terminal-'))
    root = 'LMX-Embedded/' if sdk else 'LMX/'
    abi = root + ('abi/' if full else '')
    with ZipFile(path) as archive:
        names = archive.namelist()
        require(len(names) == len(set(names)) and
                all(n.startswith(root) and '..' not in n.split('/') and '\\' not in n for n in names),
                f'Invalid Linux ARM64 ZIP layout: {path.name}')
        required = {abi + 'lmx-cli', abi + 'liblmx.so'}
        gui = root + ('window/lmx' if full else 'lmx-gui')
        require((gui in names) == (not terminal), f'Wrong Linux ARM64 interface: {path.name}')
        images = [abi + 'liblmx.so', abi + 'lmx-cli']
        if full:
            required.update((root + 'lmx', root + 'terminal/lmx'))
            images.append(abi + 'full/liblmx_full.so')
        else:
            require(not any('/abi/full/' in n or n.endswith('/liblmx_full.so') for n in names),
                    f'Unexpected Full library in {path.name}')
            if sdk:
                required.update(root + f for f in ('lmx.h', 'bindings/files.txt', 'fortran/lmx.f90',
                                                    'pascal/lmx.pas', 'lmx/_api.py'))
        require(required <= set(names) and all(archive.getinfo(n).file_size for n in required),
                f'Incomplete Linux ARM64 ZIP: {path.name}')
        for name in images:
            with archive.open(name) as stream:
                header = stream.read(20)
            types = (3,) if name.endswith('.so') else (2, 3)  # ELF ET_DYN or ET_EXEC
            require(header[:6] == b'\x7fELF\x02\x01' and int.from_bytes(header[16:18], 'little') in types
                    and int.from_bytes(header[18:20], 'little') == 183,  # EM_AARCH64
                    f'Expected an ARM64 ELF image: {name} in {path.name}')


def nt4_loader(path, tag, role):
    """Check the actual Compact payload, including the one inside each Full ZIP."""
    gcc, = (row for row in catalog.catalog['x86_tools']
            if row['platform'] == 'windows-i686' and row['name'] == 'gcc')
    with ZipFile(path) as archive:
        names = archive.namelist()
        require(len(set(n.lower() for n in names)) == len(names) and archive.testzip() is None,
                f'Invalid NT4 ZIP: {path.name}')

        def check_client(root, edition):
            desc = archive.read(root + 'PACKAGE.LMX').decode('ascii').splitlines()
            require(desc == ['package:', f'    name: "{edition}"', f'    version: "{tag}"',
                             '    platform: "windows-i686"', '    entry: "LMX/lmx.exe"'],
                    f'NT4 descriptor differs from filename: {path.name}')
            require(archive.read(root + 'lmx.exe').startswith(b'MZ'), f'Missing NT4 client: {path.name}')
            version = gcc['version']
            get = archive.read(root + 'GET.CMD').decode('ascii').splitlines()
            env = archive.read(root + 'GCCENV.CMD').decode('ascii')
            require(f'set LMARG=gcc {version}' in get and rf'gcc@{version}\bin\gcc.exe' in env,
                    f'Wrong GCC version in NT4 scripts: {path.name}')

        check_client('LMX/', role)
        full = path.name.endswith(NT4_FULL_SUFFIX)
        if full:
            check_client('LMX/abi/', role.replace('lmx', 'compact'))
        else:
            require(not any(name.lower().startswith('lmx/abi/full/') for name in names),
                    f'Unexpected Full payload in NT4 Compact: {path.name}')
        dll = archive.read('LMX/abi/lmx.dll' if full else 'LMX/lmx.dll')
        require(dll.startswith(b'MZ') and gcc['path'].encode() in dll and gcc['sha256'].encode() in dll,
                f'NT4 loader does not contain the approved GCC: {path.name}')
        return sha256(dll).digest()


def measure_all(folder, digests, *, partial=False, freedos_dir=None, nt4_dir=None, native=None):
    dos = {name for name in digests if name.endswith(FREEDOS_SUFFIX)}
    wasm = {name for name in digests if name.endswith(WASI_SUFFIX)}
    nt = {name for name in digests if name.endswith(NT4_SUFFIXES)}
    if native is not None:
        from full.coverage.inventory import inspect
        full_names = {name for name in digests.keys() - nt - dos - wasm
                      if not name.startswith(('LMX-Compact-', 'LMX-Embedded-', 'LMX-Loader-'))}
        require(not partial and native.keys() == full_names and all(native.values()),
                'Check the native Full releases and their target ABIs')
    if partial:
        require(digests and (nt == digests.keys() or dos | wasm == digests.keys()) and len(wasm) <= 1,
                'A selective release can only replace NT4, FreeDOS or WASI')
    if freedos_dir is not None:
        require(partial and dos == digests.keys(), '--freedos-dir requires a FreeDOS-only release')
    if nt4_dir is not None:
        require(partial and nt == digests.keys(), '--nt4-dir requires an NT4-only release')
    local = freedos_dir or nt4_dir
    if nt:
        nt_tag = nt4_version(nt)
        nt_roles = nt4_editions(nt_tag)
    if dos:
        tag = freedos_version(dos)
        editions = freedos_editions(tag)
    full = []
    sizes = {}
    wasi = None
    images = []
    loaders = set()
    # Discard each verified file before fetching the next.
    for i, (name, digest) in enumerate(sorted(digests.items()), 1):
        print(f'Verifying {i}/{len(digests)} {name}')
        path = (local or folder) / name
        if local is None:
            subprocess.run(['curl', '-q', '--fail', '--silent', '--show-error', '--location',
                            '--proto', '=https', '--proto-redir', '=https', '--retry', '3',
                            '--connect-timeout', '25', '--max-time', '1200',
                            '--output', path, BASE + name], check=True)
        require(subprocess.check_output(['sha256sum', path], text=True).split()[0] == digest,
                f'Published SHA-256 differs from approval for {name}')
        sizes[name] = measure(path)
        if name.endswith(catalog.ARM64_SUFFIX):
            check_arm64(path)
        if native is not None:
            for target in native.get(name, []):
                report = inspect(path, target)
                require(report['sha256'] == digest and len(report['archives']) == catalog.LIBRARIES,
                        f'Incorrect Full coverage: {name} ({target})')
        if name.endswith(WASI_SUFFIX):
            wasi = verify(path)
            with ZipFile(path) as archive:
                files = set(archive.namelist())
                require({'commander.mjs', 'commander/launch.mjs', 'terminal/lmx.wasm', 'window/lmx.wasm'} <= files
                        and 'lmx.wasm' not in files and not any(f.startswith('programs/panels/') for f in files),
                        'Expected the shared Commander for both WASI interfaces')
        if name in nt:
            loaders.add(nt4_loader(path, nt_tag, nt_roles[name]))
            if name.endswith(NT4_FULL_SUFFIX):
                images.append(verify(path)['image'])
        if name in dos:
            if name.startswith('LMX-Compact-'):
                report = verify_freedos.verify_compact(path)
            else:
                report = verify_freedos.verify(path)
                full.append(report)
            require(report['version'] == tag and report['variant'] == editions[name],
                    f'FreeDOS descriptor differs from filename: {name}')
        if local is None:
            path.unlink()
    if dos:
        verify_freedos.check_pair(*full)
    if nt or not partial:
        require(len(images) == 2 and images[0] == images[1], 'Different or missing NT images')
        require(len(loaders) == 1, 'Different NT4 loaders in Compact and Full')
    if not partial:
        require(dos, 'Missing FreeDOS kits')
        require(wasi is not None, 'Missing WASI Full kit')
    return sizes, wasi


def render_guides(previous, old_sdk, version, sdk, wasi):
    edits = load('tools/platforms/site-text.json')
    require(set(edits['changes']) == GUIDES, 'Unexpected guide in release text')

    def expand(value):
        return value.replace('{version}', version).replace('{sdk}', sdk)

    for name in sorted(GUIDES):
        page = Path(name)
        text = page.read_text(encoding='utf8').replace(old_sdk, sdk).replace(previous, version)
        # Apply the guide migration once, keeping any unrelated text in place.
        if previous != version and previous == edits['from']:
            for old, new in edits['changes'][name]:
                before, after = expand(old), expand(new)
                require(text.count(before) == 1, f'Review changed release paragraph in {name}')
                text = text.replace(before, after)
        if wasi is not None and name.startswith('html/commander-download.'):
            marker = (r'В комплекте (\d+) статических библиотек и (\d+) библиотек для динамической загрузки'
                      if name.endswith('.ru.md') else
                      r'The kit contains (\d+) static libraries and (\d+) dynamically loadable libraries')

            def counts(match):
                values = iter((wasi["static"], wasi["dynamic"]))
                return re.sub(r'\d+', lambda _: str(next(values)), match[0])
            text, n = re.subn(marker, counts, text)
            require(n == 1, f'Review WASI inventory in {name}')
        page.write_text(text, encoding='utf8')


def registry_text(text, rename, previous, version, addition, wasi, dos):
    """Keep the hand-formatted registry and unmodified platform records intact."""
    for old, new in rename.items():
        text = text.replace(f'"{old}"', f'"{new}"')
    if previous != version:
        text = text.replace(f'"compact": "{previous}"', f'"compact": "{version}"')
        text, n = re.subn(r'(?:  "fullCoverage": \d+,\n)?  "targets": \[',
                          f'  "fullCoverage": {catalog.LIBRARIES},\n  "targets": [', text)
        require(n == 1, 'Check the Full count in the download list')
    if addition:
        # Insert the new record after Linux x86-64 without changing other rows.
        anchor = re.search(r'^    \{\n      "name": "Linux x86-64",.*?^    \},', text, re.M | re.S)
        require(anchor, 'Review Linux placement in the download list')
        lines = [f'      "{k}": {json.dumps(v)}' for k, v in addition.items()]
        record = '\n    {\n' + ',\n'.join(lines) + '\n    },'
        text = text[:anchor.end()] + record + text[anchor.end():]
    if wasi is not None:
        require(wasi['static'] == wasi['dynamic'] == catalog.LIBRARIES, 'Incomplete WASM inventory')
        text, n = re.subn(r'"wasmCoverage": \[\d+, \d+\]', f'"wasmCoverage": [{wasi["static"]}, {wasi["dynamic"]}]', text)
        require(n == 1, 'Check WASM counts in the download list')
    if dos:
        text, n = re.subn(r'("loader": \["freedos-i386"\],)(?: "freedosCoverage": \d+,)?',
                          rf'\1 "freedosCoverage": {catalog.LIBRARIES},', text)
        require(n == 1, 'Check FreeDOS counts in the download list')
    return text


def emit(head, changed):
    result = []
    for path in sorted(changed):
        def read(ref):
            if subprocess.run(['git', 'cat-file', '-e', ref], stderr=subprocess.DEVNULL).returncode:
                return None, []
            return git('rev-parse', ref), subprocess.check_output(['git', 'show', ref]).decode('utf8').split('\n')
        old_hash, old = read('HEAD:' + path)
        new_hash, new = read(':' + path)
        ops = difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes()
        edits = [[i, j, new[a:b]] for op, i, j, a, b in reversed(ops) if op != 'equal']
        for i, j, replacement in edits:
            old[i:j] = replacement
        require(old == new, f'Invalid patch for {path}')
        result.append([path, old_hash, new_hash, edits])
    content = json.dumps({'head': head, 'files': result}, ensure_ascii=False, separators=(',', ':'))
    blocks = [content[i:i+1800] for i in range(0, len(content), 1800)]
    for i, block in enumerate(blocks):
        print('SITE', i, json.dumps(block, ensure_ascii=False))
    print('SITE-END', len(blocks), len(result), head)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    local = parser.add_mutually_exclusive_group()
    local.add_argument('--freedos-dir', type=Path, help='check the four approved FreeDOS ZIPs from this folder')
    local.add_argument('--nt4-dir', type=Path, help='check the four approved NT4 ZIPs from this folder')
    args = parser.parse_args()
    head = git('rev-parse', 'HEAD')
    require(os.environ.get('GITHUB_SHA', head) == head and not git('status', '--porcelain'),
            'Use a clean checkout of the requested commit')
    request = load('.github/site-release.json')
    linux = next(t for t in catalog.targets if 'linux-x86_64-gnu' in t['loader'])
    previous, old_sdk = catalog.version(linux['window']), catalog.version(linux['sdk'])
    old_files = catalog.validate()
    rename = release_names(request, old_files, previous, old_sdk)
    version, sdk = request['version'], request['sdk']
    generate('--check')
    manifests = {f'html/downloads/{catalog.version(f)}/SHA256SUMS' for f in old_files}
    require(set(git('ls-files', '--', 'html/downloads/*/SHA256SUMS').splitlines()) == manifests,
            'Unexpected existing checksum manifest')
    # An unchanged package stays pinned to its published digest even if its
    # approval is no longer present in the current publication request.
    names = set(rename.values())
    addition = catalog.linux_arm64(version) if request.get('add') else None
    if addition:
        names.update(catalog.desktop_files(addition))
    retained = {name: digest for name, digest in inventory().items() if name in names}
    pending = pins(names - retained.keys(), version)
    digests = retained | pending
    tags = {catalog.version(name) for name in names}
    allowed = PAGES | {REGISTRY} | manifests | {f'html/downloads/{v}/SHA256SUMS' for v in tags}
    require(not any(Path(f).is_symlink() or Path(f).resolve() != Path.cwd() / f for f in allowed),
            'Unexpected symlink in site output')
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        partial = previous == version
        downloads = pending if partial else digests
        sizes, wasi = measure_all(folder, downloads, partial=partial,
                                  native=None if partial else native_payloads(rename, addition),
                                  freedos_dir=args.freedos_dir, nt4_dir=args.nt4_dir)
        if partial:
            sizes.update({name: catalog.sizes[name] for name in retained})
        data = folder / 'sizes.json'
        data.write_text(json.dumps(sizes), encoding='utf8')
        registry = Path(REGISTRY)
        text = registry_text(registry.read_text(encoding='utf8'), rename, previous, version, addition, wasi,
                             any(name.endswith(FREEDOS_SUFFIX) for name in downloads))
        registry.write_text(text, encoding='utf8')
        render_guides(previous, old_sdk, version, sdk, wasi)
        for name in manifests:
            Path(name).unlink()
        for tag in sorted(tags):
            path = Path('html/downloads') / tag / 'SHA256SUMS'
            path.parent.mkdir(parents=True, exist_ok=True)
            rows = [f'{digest}  {name}\n' for name, digest in sorted(digests.items())
                    if catalog.version(name) == tag]
            require(rows, f'No files for {tag}')
            path.write_text(''.join(rows), encoding='ascii')
        generate('--write', '--sizes', str(data))
    git('add', '-A', '--', *sorted(allowed))
    generate('--check')
    git('diff', '--cached', '--check')
    changed = set(git('diff', '--cached', '--no-renames', '--name-only').splitlines())
    require(changed <= allowed and REGISTRY in changed, 'Unexpected site changes')
    require(not git('diff', '--name-only') and not git('ls-files', '--others', '--exclude-standard'),
            'Unexpected working tree changes')
    print(f'Checked {len(downloads)} downloads, {len(digests)} active files and {len(changed)} changed site files')
    emit(head, changed)


if __name__ == '__main__':
    main()
