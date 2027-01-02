"""Exercise the published Compact installer with complete, publisher-signed Full kits.

Use the local mirror protocol for both the catalogue and the release downloads.
A foreign install tests delivery to NAME@PLATFORM, never execution on that target.
"""
import argparse
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path
import platform
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE.parent))
import identifiers
import verify_freedos
from verify import check_image, require

INSTALL = ROOT / 'lmx-dev/libraries/install'
RELEASE = 'https://github.com/michael0xf/LMX/releases/download/lmx-downloads/'
EXPECTED = set(identifiers.canonical())
PLATFORMS = {
    'linux-x86_64-gnu': 'linux-x86_64', 'linux-x86_64-musl': 'linux-x86_64',
    'linux-arm64-gnu': 'linux-arm64', 'windows-x86_64': 'windows-x64',
    'windows-i686': 'windows-nt4-x86', 'freedos-i386': 'freedos-x86',
}
ANDROID = {'android-arm64': 'arm64-v8a', 'android-x86_64': 'x86_64'}


def digest(path):
    with path.open('rb') as f:
        return sha256_stream(f)


def sha256_stream(stream):
    result = sha256()
    for chunk in iter(lambda: stream.read(1024 * 1024), b''):
        result.update(chunk)
    return result.hexdigest()


def catalogue(path, work):
    raw = path.read_bytes()
    header, body = raw.split(b'\n', 1)
    key = (INSTALL / 'modules.v2.pub').read_text('ascii').strip()
    require(re.fullmatch('[0-9a-f]{64}', key) and re.fullmatch(b'# ed25519 [0-9a-f]{128}', header),
            'Invalid catalogue key or signature')
    (work / 'key').write_bytes(bytes.fromhex('302a300506032b6570032100' + key))
    (work / 'signature').write_bytes(bytes.fromhex(header[10:].decode('ascii')))
    (work / 'body').write_bytes(body)
    signature = subprocess.run(['openssl', 'pkeyutl', '-verify', '-pubin', '-keyform', 'DER',
                                '-inkey', 'key', '-rawin', '-in', 'body', '-sigfile', 'signature'],
                               cwd=work, capture_output=True)
    require(signature.returncode == 0, 'Publisher signature verification failed for ' + str(path))
    top, *sections = body.decode().split('    module:\n')
    serial = int(re.search(r'^    serial: (\d+)$', top, re.M)[1])
    modules = []
    for section in sections:
        fields = [line.strip().split(': ', 1) for line in section.strip().splitlines()]
        row = {key: json.loads(value) for key, value in fields}
        require(len(row) == len(fields), 'Duplicate signed field')
        if row['path'].startswith('apps/LMX-'):
            name = Path(row['path']).name
            require(re.fullmatch(r'LMX-[\w.-]+\.(zip|apk)', name) and row['path'] == 'apps/' + name
                    and row['primary'] == RELEASE + name and row['bytes'] > 0
                    and re.fullmatch('[0-9a-f]{64}', row['sha256']), 'Invalid signed release ' + name)
            modules.append(row)
    return raw, serial, modules


def matrix():
    targets = json.loads((ROOT / 'tools/platforms/catalog.json').read_text())['targets']
    sources = json.loads((ROOT / '.github/library-inputs.json').read_text())['sources']
    seen = set()
    for target in targets:
        for abi in target['loader'] or [None]:
            for variant in ('window', 'terminal'):
                full = target.get(variant)
                if full in ('missing', None):
                    full = target.get('previews', {}).get(variant)
                client = target.get('clients', {}).get(variant)
                if abi:
                    platform = PLATFORMS.get(abi, abi)
                elif full and '-mir-linux-x86_64-' in full:
                    platform = 'mir-linux-x86_64'
                elif full and '-wasm-wasi-node' in full:
                    platform = 'wasm-wasi-node'
                else:
                    raise ValueError('No ABI for ' + target['name'])
                if full and full.startswith('LMX-Preview-'):
                    selector = re.search(r'-r\d+-(.*?)(?:-full198)?\.zip$', full)[1]
                    module = 'lmx-preview'
                elif full and full.endswith('.apk'):
                    selector, module = 'android', 'lmx-apk'
                else:
                    selector, module = abi, 'lmx' if variant == 'window' else 'lmx-terminal'
                seen.add(platform)
                yield dict(platform=platform, abi=ANDROID.get(platform, abi or platform), variant=variant,
                           sdk=target.get('sdk') if module == 'lmx-apk' or platform not in ANDROID else None,
                           full=full, compact=client, module=module, selector=selector)
    # A successful archive build does not imply a public Compact or even a Full.
    for platform in sorted({t for source in sources for t in source['targets']} - seen):
        abi = 'linux-arm64-gnu' if platform == 'linux-arm64' else platform
        for variant, module in [('window', 'lmx'), ('terminal', 'lmx-terminal')]:
            yield dict(platform=platform, abi=abi, variant=variant, full=None,
                       compact=None, module=module, selector=abi)


def unique_module(modules, name, selector, file=None):
    matches = [m for m in modules if m['name'] == name and m['platform'] == selector
               and (file is None or m['path'] == 'apps/' + file)]
    require(len(matches) == 1, f'Expected one signed {name}@{selector}, found {len(matches)}')
    return matches[0]


def checksums():
    hashes = {}
    for path in (ROOT / 'html/downloads').glob('*/SHA256SUMS'):
        for line in path.read_text('ascii').splitlines():
            h, name = line.split()
            require(name not in hashes, 'Duplicate public hash ' + name)
            hashes[name] = h
    pins = json.loads((ROOT / '.github/kit-publication.json').read_text())
    pins.update(json.loads((ROOT / '.github/platform-publication.json').read_text()))
    apk = json.loads((ROOT / '.github/android-publication.json').read_text())
    pins.update({name: {'sha256': h} for name, h in apk['sha256'].items()})
    for name, h in hashes.items():
        require(pins[name]['sha256'] == h, 'Public and CI hashes differ for ' + name)
    return hashes


def client_for(row, modules, candidate):
    """Compact aliases differ from the selectors for a few Full packages."""
    if not row['compact'] and row['module'] == 'lmx-preview':
        return None
    name = 'lmx-compact'
    if row['module'] == 'lmx-apk':
        name += '-apk'
    elif row['variant'] == 'terminal':
        name += '-terminal'
    selector = row['selector']
    if selector == 'linux-riscv64-musl-graphics':
        selector = 'linux-riscv64-musl'
    if selector == 'linux-x86_64-musl' and not any(
            m['name'] == name and m['platform'] == selector for m in modules):
        selector = 'linux-x86_64-gnu'
    return unique_module(modules, name, selector, None if candidate else row['compact'])


def obtain(module, cache, dest, hashes):
    name = Path(module['path']).name
    if hashes is not None:
        require(hashes[name] == module['sha256'], 'Signed and public hashes differ for ' + name)
    if cache and (cache / name).is_file():
        shutil.copyfile(cache / name, dest)
    else:
        subprocess.run(['curl', '--proto', '=https', '--fail', '--silent', '--show-error', '--location',
                        '--retry', '3', '--max-time', '300', '--max-filesize', str(module['bytes']),
                        '--output', dest, module['primary']], check=True)
    require(dest.stat().st_size == module['bytes'] and digest(dest) == module['sha256'],
            'Size or SHA-256 mismatch for ' + name)


def compact(path, row):
    with ZipFile(path) as z:
        files = identifiers.unique(z.namelist(), path.name)
        payload = set(files)
        if 'LMX/SOURCE.ZIP' in files:
            with ZipFile(BytesIO(z.read('LMX/SOURCE.ZIP'))) as source:
                payload.update(source.namelist())
        leaves = {Path(f).name.lower() for f in payload}
        prohibited = {n.lower() for n in EXPECTED} | {
            'liblmx_full.so', 'liblmx_full.dylib', 'lmx_full.dll', 'libraries.wasm'}
        require(not leaves & prohibited and not any('/abi/full/' in ('/' + n).lower()
                or n.startswith('assets/full/') for n in payload), 'Full payload found in Compact')
        if path.suffix == '.apk':
            required = {'lib/' + row['abi'] + '/liblmx.so'}
        elif row['platform'] == 'freedos-x86':
            verify_freedos.verify_compact(path)
            return
        elif row['platform'] == 'windows-nt4-x86':
            required = {'LMX/lmx.exe', 'LMX/lmx.dll'}
        elif row['platform'] == 'windows-x64':
            required = {'LMX/lmx-cli.exe', 'LMX/lmx.dll'}
        elif row['platform'] in ANDROID:
            required = {'LMX/lmx', 'LMX/liblmx.so'}
        elif row['platform'] == 'linux-riscv64-musl':
            required = {'LMX/compact/lmx', 'LMX/liblmx.so'}
        else:
            required = {'LMX/lmx-cli', 'LMX/liblmx.dylib' if row['platform'].startswith('macos-')
                        else 'LMX/liblmx.so'}
        require(required <= files and z.testzip() is None, 'Invalid Compact ' + path.name)


def desktop_sdk(sdk, client, platform):
    """Check the exact shared library obtained by a Compact user against Embedded."""
    lib = ('lmx.dll' if platform == 'windows-x64' else
           'liblmx.dylib' if platform.startswith('macos-') else 'liblmx.so')
    def extract(path, root):
        with ZipFile(path) as z:
            files = identifiers.unique(z.namelist(), path.name)
            require(root + lib in files and z.getinfo(root + lib).file_size > 0 and
                    z.testzip() is None, 'Invalid ABI library in ' + path.name)
            with z.open(root + lib) as f:
                return sha256_stream(f)
    fingerprint = extract(sdk, 'LMX-Embedded/')
    require(extract(client, 'LMX/') == fingerprint, 'SDK and Compact differ for ' + platform)
    return {lib: fingerprint}


def android_sdk(row, sdk, client, full):
    """Check the distributable library, not just the CI build tree before signing."""
    abi = row['abi']
    machine = 183 if abi == 'arm64-v8a' else 62

    def libraries(z, prefix):
        names = [n for n in z.namelist() if n.startswith(prefix) and n.endswith('.so')]
        identifiers.unique(names, prefix)
        result = {}
        for path in names:
            lib = path[len(prefix):]
            with z.open(path) as f:
                header = f.read(20)
            require(header[:6] == b'\x7fELF\x02\x01' and int.from_bytes(header[18:20], 'little') == machine,
                    'Wrong ELF architecture in ' + path)
            with z.open(path) as f:
                result[lib] = sha256_stream(f)
        require('liblmx.so' in result, 'Missing liblmx.so under ' + prefix)
        return result

    with ZipFile(sdk) as z:
        expected = libraries(z, f'LMX-Embedded/jniLibs/{abi}/')
        nested = [n for n in z.namelist() if n.startswith('LMX-Embedded/compact/') and n.endswith('.apk')]
        if nested:
            apk, = nested
            with z.open(apk) as f:
                require(sha256_stream(f) == row['compact_sha256'], 'SDK embeds a different Compact APK')
    comparisons = {}
    for label, apk in [('compact', client), ('full', full)]:
        with ZipFile(apk) as z:
            actual = libraries(z, f'lib/{abi}/')
        shared = sorted(actual.keys() & expected.keys())
        for name in shared:
            require(actual[name] == expected[name], f'SDK and {label} APK differ for {abi}/{name}')
        comparisons[label] = {n: actual[n] for n in shared}
    row.update(sdk_libraries=comparisons, sdk_embeds_compact=bool(nested))


def inventory(path, platform, notes=None):
    if platform == 'freedos-x86':
        verify_freedos.verify(path)
        return EXPECTED
    with ZipFile(path) as z:
        names = z.namelist()
        require(len(names) == len(set(names)), 'Duplicate Full ZIP entry')
        if path.suffix == '.apk':
            abi = ANDROID[platform]
            index = f'assets/full/{abi}/inventory.json'
            data = json.loads(z.read(index))
            identifiers.exact([r['library'] for r in data['libraries']], index)
            built = {r['library'] for r in data['libraries'] if r.get('members')}
            if built == EXPECTED:
                check_image(z, index, f'lib/{abi}/', platform)
            else:
                # Legacy signed APKs report unavailable inputs alongside the built ones.
                # Keep the generic release verifier strict and record only the latter.
                shared = data['shared']
                image = z.read(f'lib/{abi}/liblmx_full.so')
                machine = 183 if abi == 'arm64-v8a' else 62
                require(data['target'] == platform and data['built'] == len(built)
                        and data['expected'] == len(EXPECTED) and data['full'] is False
                        and all(r.get('reason') if not r.get('members') else not r['missing']
                                for r in data['libraries'])
                        and shared['linked'] and not shared.get('missing') and not data['relocatableMissing']
                        and shared['image'] == data['binary'] == 'liblmx_full.so'
                        and shared['sha256'] == data['sha256'] == sha256(image).hexdigest()
                        and image[:6] == b'\x7fELF\x02\x01'
                        and int.from_bytes(image[18:20], 'little') == machine,
                        'Inconsistent partial Android inventory')
            return built
        index, = [n for n in names if n.endswith('abi/full/contents.json')]
        root = index.removesuffix('contents.json')
        data = json.loads(z.read(index))
        target = 'linux-x86_64' if platform == 'mir-linux-x86_64' else platform
        files = [n[len(root):] for n in names if n.startswith(root) and n != index and not n.endswith('/')]
        present = identifiers.unique(data['present'], index)
        missing = identifiers.unique(data['missing'], index)
        require(data['target'] == target and present <= EXPECTED and EXPECTED - present == missing,
                'Wrong target or inventory ' + path.name)
        # A published partial release must report its *actual* identifiers for the matrix.
        if missing:
            declared = identifiers.unique(data['files'], index)
            if platform in ANDROID and set(files) - declared == {'libc++_shared.so'}:
                # r34 shipped the C++ runtime outside the inventory. It cannot
                # count as a library or turn a partial result into a pass.
                if notes is not None:
                    notes.append('libc++_shared.so not listed in contents.json')
                declared.add('libc++_shared.so')
            require(declared == set(files)
                    and {n for n in files if n.endswith('.a') and n != 'liblmx_full.dll.a'} == present,
                    'Partial inventory disagrees with ZIP')
        else:
            identifiers.validate(target, data, files)
        hashes = {}
        for name in present:
            with z.open(root + name) as f:
                require(z.getinfo(root + name).file_size > 68 and f.read(8) == b'!<arch>\n', name)
            with z.open(root + name) as f:
                hashes[name] = sha256_stream(f)
        require(len(set(hashes.values())) == len(hashes), 'Archive duplicated under two names')
        require(data.get('archiveSHA256', hashes) == hashes, 'Library hash mismatch')
        return present


def runtime(path, dest, qemu=None, interpreter=None):
    binary = 'compact/lmx' if qemu else 'lmx-cli'
    with ZipFile(path) as z:
        for member in (binary, 'liblmx.so'):
            z.extract('LMX/' + member, dest)
    exe = dest / 'LMX' / binary
    exe.chmod(0o755)
    if qemu:
        return [qemu, interpreter, '--library-path', exe.parents[1], exe]
    return [exe]


def install(command, work, raw, module, source, row):
    home = work / 'profile'
    home.mkdir(mode=0o700)
    mirror = work / 'mirror'
    (mirror / 'modules.lmx').write_bytes(raw)
    env = dict(PATH=os.defpath, HOME=str(home), LMX_APP_DIR=str(home), LC_ALL='C')

    def run(*args):
        p = subprocess.run([*command, 'install', *args, '--yes'], cwd=home, env=env,
                           text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=600)
        require(not p.returncode, p.stdout[-1200:])
        return p.stdout

    listing = run('list', '--from', mirror)
    modules = home / 'data/modules'
    require((modules / 'modules.v2.lmx').read_bytes() == raw, 'Installer rejected catalogue')
    host = re.search(r', target (\S+)', listing)[1]
    row['host'] = host
    name = module['name']
    version = module['version']
    target = module['platform']
    selected = name + '@' + target
    row['request'] = f'install add {selected} {version} --from DIR --yes'
    transcript = run('add', selected, version, '--from', mirror)
    require('Verified ' + str(source) in transcript, 'No verification by Compact')
    root = modules if target == host else modules / ('.target-' + target)
    dest = root / (name + '@' + version)
    require((dest / '.lmx-installed').read_text('ascii') == module['sha256'], 'Wrong installation receipt')
    entry = dest / module['entry']
    require(entry.is_file(), 'Missing installed entry')
    if module['archive'] == 'zip':
        with ZipFile(source) as z:
            actual = {p.relative_to(dest).as_posix() for p in dest.rglob('*') if p.is_file()}
            require(actual == {m.filename for m in z.infolist() if not m.is_dir()} | {'.lmx-installed'},
                    'Unpacked file list differs from Full')
            for info in z.infolist():
                if not info.is_dir():
                    with z.open(info) as f:
                        require(digest(dest / info.filename) == sha256_stream(f), info.filename)
        path = source
    else:
        require(digest(entry) == module['sha256'], 'Delivered file differs from Full')
        path = entry
    row['installed'] = True
    present = inventory(path, row['platform'], row['notes'])
    row.update(identifiers=sorted(present), missing=sorted(EXPECTED - present))
    run('remove', selected, version)
    require(not dest.exists(), 'Installed directory left after removal')


def check(row, args, work, published, signed, raw, hashes, host, command):
    row.update(status='failed', installed=False, compact_checked=False, identifiers=[],
               missing=sorted(EXPECTED), notes=[])
    if not row['full']:
        available = any(m['name'] == row['module'] and m['platform'] == row['selector'] for m in signed)
        if not available:
            row.update(status='unavailable', diagnostic='No matching Full in site and signed catalogue')
            return
        require(args.catalogue, 'Signed Full exists outside the site matrix')
    module = unique_module(signed, row['module'], row['selector'], None if args.catalogue else row['full'])
    require((module['kind'], module['archive']) == (('lmx', 'file') if row['module'] in
            ('lmx-apk', 'lmx-preview') else ('app', 'zip')), 'Unexpected delivery type')
    row.update(full=Path(module['path']).name, sha256=module['sha256'], version=module['version'],
               primary=module['primary'], delivery='whole-' + ('file' if module['archive'] == 'file' else 'zip'))
    installer = host
    client = client_for(row, signed, args.catalogue)
    if client:
        require(client['archive'] == 'file', 'Invalid Compact record')
        row['compact'] = Path(client['path']).name
        p = work / row['compact']
        obtain(client, args.cache, p, None if args.catalogue else hashes)
        compact(p, row)
        row.update(compact_sha256=client['sha256'], compact_checked=True)
        if row.get('sdk') and row['platform'] not in ANDROID:
            selector = 'linux-x86_64-gnu' if row['platform'] == 'linux-x86_64' else client['platform']
            sdk = unique_module(signed, 'lmx-embedded', selector, None if args.catalogue else row['sdk'])
            row.update(sdk=Path(sdk['path']).name, sdk_sha256=sdk['sha256'])
            package = work / row['sdk']
            obtain(sdk, args.cache, package, None if args.catalogue else hashes)
            row['sdk_libraries'] = desktop_sdk(package, p, row['platform'])
            package.unlink()
        # Execute only a Compact trusted by the current publication. Candidates
        # may be delivered and inspected without becoming the test runner.
        if row['abi'] == host['platform'] and client in published:
            command = runtime(p, work)
            installer = client
        if row['platform'] == 'linux-riscv64-musl' and args.qemu_riscv64 and client in published:
            preview = unique_module(published, 'lmx-preview', 'linux-riscv64-musl-graphics')
            image = work / 'preview.zip'
            obtain(preview, args.cache, image, hashes)
            with ZipFile(image) as z:
                interp = Path(z.extract('LMX/ld-musl-riscv64.so.1', work))
                interp.chmod(0o755)
            image.unlink()
            command = runtime(p, work, args.qemu_riscv64, interp)
            installer = client
        if row['module'] != 'lmx-apk':
            p.unlink()
    row.update(installer=Path(installer['path']).name, installer_sha256=installer['sha256'])
    source = work / 'mirror' / module['path']
    source.parent.mkdir(parents=True)
    obtain(module, args.cache, source, None if args.catalogue else hashes)
    install(command, work, raw, module, source, row)
    if row['module'] == 'lmx-apk':
        require(row['sdk'], 'No Android SDK in site matrix')
        sdk = unique_module(signed, 'lmx-embedded', 'android', None if args.catalogue else row['sdk'])
        row.update(sdk=Path(sdk['path']).name, sdk_sha256=sdk['sha256'])
        path = work / row['sdk']
        obtain(sdk, args.cache, path, None if args.catalogue else hashes)
        android_sdk(row, path, work / row['compact'], source)
    problems = row['notes']
    if not row['compact']:
        problems.append('No target Compact, delivered by the Linux host Compact')
    if row['missing']:
        problems.append('Missing ' + ', '.join(row['missing']))
    if module['archive'] == 'file':
        problems.append('Whole file delivered, no automatic unpacking or platform installation')
    row['host_only'] = not row['compact']
    row['foreign'] = row['selector'] != row['host']
    row['status'] = 'incomplete' if row['missing'] else 'passed'
    row['diagnostic'] = '. '.join(problems) or 'Complete Full ZIP unpacked and compared'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--work', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--target', action='append', help='Filter by library target, repeatable')
    parser.add_argument('--variant', choices=('window', 'terminal'), help='Inspect one edition only')
    parser.add_argument('--cache', type=Path, help='Read-only flat directory of release files')
    parser.add_argument('--catalogue', type=Path, help='Candidate list signed by the deployed publisher')
    parser.add_argument('--qemu-riscv64', type=Path, help='Run RISC-V Compact under this qemu-user executable')
    parser.add_argument('--report-only', action='store_true', help='Allow known gaps, never verification failures')
    args = parser.parse_args()
    rows = list(matrix())
    if args.target:
        unknown = set(args.target) - {r['platform'] for r in rows}
        if unknown:
            parser.error('Unknown targets ' + str(sorted(unknown)))
        rows = [r for r in rows if r['platform'] in args.target]
    if args.variant:
        rows = [r for r in rows if r['variant'] == args.variant]
    args.work.mkdir(parents=True, exist_ok=True)
    if args.qemu_riscv64:
        args.qemu_riscv64 = args.qemu_riscv64.resolve(strict=True)
    with TemporaryDirectory(dir=args.work.resolve()) as tmp:
        root = Path(tmp)
        hashes = checksums()
        raw, serial, published = catalogue(INSTALL / 'modules.v2.lmx', root)
        signed = published
        if args.catalogue:
            current = serial
            raw, serial, signed = catalogue(args.catalogue, root)
            require(serial > current, 'Candidate catalogue must advance the published serial')
        print(f'Verified publisher signature on catalogue {serial}', flush=True)
        host_abi = {'aarch64': 'linux-arm64-gnu', 'x86_64': 'linux-x86_64-gnu'}[platform.machine()]
        host = unique_module(published, 'lmx-compact-terminal', host_abi)
        path = root / Path(host['path']).name
        obtain(host, args.cache, path, hashes)
        command = runtime(path, root)
        path.unlink()
        report = dict(mode='candidate' if args.catalogue else 'published', serial=serial,
                      catalogue_sha256=sha256(raw).hexdigest(), host_compact=path.name,
                      host_sha256=host['sha256'], rows=[])
        args.output.parent.mkdir(parents=True, exist_ok=True)
        for row in rows:
            with TemporaryDirectory(dir=root) as folder:
                try:
                    check(row, args, Path(folder), published, signed, raw, hashes, host, command)
                except Exception as exc:
                    row.update(status='failed', diagnostic=f'{type(exc).__name__}: {exc}')
            print(row['platform'], row['abi'], row['variant'], row['status'],
                  len(row['identifiers']), row['diagnostic'], flush=True)
            report['rows'].append(row)
            args.output.write_text(json.dumps(report, indent=2) + '\n')
        return int(any(r['status'] == 'failed' or not args.report_only and r['status'] != 'passed'
                       for r in rows))


if __name__ == '__main__':
    sys.exit(main())
