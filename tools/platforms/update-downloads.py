"""Measure approved release files, render the site locally and emit line edits.

Run from a clean checkout. This script changes its working tree and local index.
It never commits or writes to a remote. SITE lines carry a numbered JSON stream.
For each [path, old_blob, new_blob, edits] apply [start, stop, replacement] edits
in order to text.split('\\n'), then join with '\\n'. Null blob IDs denote missing
files. Verify both blob IDs before publishing any of the changes.
"""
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
from release_packages import BASE, PACKAGE

REGISTRY = 'tools/platforms/catalog.json'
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


def pins(names, version):
    expected = {}

    def add(name, digest):
        require(re.fullmatch(PACKAGE, name) and re.fullmatch('[0-9a-f]{64}', digest),
                f'Invalid publication entry for {name}')
        require(expected.setdefault(name, digest) == digest, f'Conflicting approval for {name}')

    for group in ('kit', 'platform'):
        for name, item in load(f'.github/{group}-publication.json').items():
            if name in names:
                add(name, item['sha256'])
    android = load('.github/android-publication.json')
    require(android['version'] == version, 'APK version mismatch')
    for name in (f'LMX-{version}-android.apk', f'LMX-Compact-{version}-android.apk'):
        add(name, android['sha256'][name])
    require(set(expected) == names, f'Check approvals for {sorted(names ^ expected.keys())}')
    return expected


def wasi_counts(path):
    with ZipFile(path) as archive:
        inventory = json.loads(archive.read('abi/full/contents.json'))
        reactor = json.loads(archive.read('abi/full/reactor.json'))
        built, missing = set(inventory['present']), set(inventory['missing'])
        linked, unlinked, partial = (set(reactor[k]) for k in ('linked', 'unlinked', 'partial'))
        require({n.removeprefix('abi/full/') for n in archive.namelist()
                 if n.startswith('abi/full/') and n.endswith('.a')} == built and not built & missing,
                'Check WASI library inventory')
        require(linked | unlinked == built and not linked & unlinked and partial <= linked,
                'Check WASI linked libraries')
        providers = json.loads(archive.read('abi/full/providers.json'))
        direct, node = set(providers['wasm']), set(providers['node'])
        seen = set()
        for module, record in providers['modules'].items():
            names = record['archives']
            require(module.endswith('.wasm') and sha256(archive.read('abi/full/' + module)).hexdigest() == record['sha256']
                    and len(set(names)) == len(names) and not seen.intersection(names), 'Check ' + module)
            seen.update(names)
        require(linked - partial <= direct == seen and not direct & node and
                node == set(providers['builtins']) == {'libcrypto.a', 'libssl.a'} and
                set(providers['archives']) == direct | node == built | missing,
                'Check WebAssembly and Node coverage')
        return len(built), len(built | missing), len(linked), len(partial), len(direct), len(node)


def measure_all(folder, digests):
    sizes = {}
    wasi = None
    # Discard each verified file before fetching the next.
    for i, (name, digest) in enumerate(sorted(digests.items()), 1):
        print(f'Verifying {i}/{len(digests)} {name}')
        path = folder / name
        subprocess.run(['curl', '-q', '--fail', '--silent', '--show-error', '--location',
                        '--proto', '=https', '--proto-redir', '=https', '--retry', '3',
                        '--connect-timeout', '25', '--max-time', '1200',
                        '--output', path, BASE + name], check=True)
        require(subprocess.check_output(['sha256sum', path], text=True).split()[0] == digest,
                f'Published SHA-256 differs from approval for {name}')
        sizes[name] = measure(path)
        if name.endswith('-wasm-wasi-node-portable-full.zip'):
            wasi = wasi_counts(path)
        path.unlink()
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
        if previous == edits['from']:
            for old, new in edits['changes'][name]:
                before, after = expand(old), expand(new)
                require(text.count(before) == 1, f'Review changed release paragraph in {name}')
                text = text.replace(before, after)
        if name.startswith('html/commander-download.'):
            marker = (r'Для WASI собрано \d+ из \d+ статических библиотек\. '
                      r'В `abi/full/libraries\.wasm` подключено \d+, из них частично — \d+\.'
                      if name.endswith('.ru.md') else
                      r'WASI includes \d+ of \d+ static libraries\. '
                      r'The `abi/full/libraries\.wasm` module links \d+, including \d+ with partial support\.')
            coverage = (r'Прямо в WebAssembly прошли проверки для \d+ из \d+ библиотек\. Остальные \d+'
                        if name.endswith('.ru.md') else
                        r'WebAssembly tests cover \d+ of \d+ libraries directly\. The remaining \d+')

            def totals(match):
                values = iter((wasi[4], wasi[1], wasi[5]))
                return re.sub(r'\d+', lambda _: str(next(values)), match[0])

            text, n = re.subn(coverage, totals, text)
            require(n == 1, f'Review WASI coverage in {name}')

            def counts(match):
                values = iter(wasi)
                return re.sub(r'\d+', lambda _: str(next(values)), match[0])
            text, n = re.subn(marker, counts, text)
            require(n == 1, f'Review WASI inventory in {name}')
        page.write_text(text, encoding='utf8')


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
    head = git('rev-parse', 'HEAD')
    require(os.environ.get('GITHUB_SHA', head) == head and not git('status', '--porcelain'),
            'Use a clean checkout of the requested commit')
    request = load('.github/site-release.json')
    version, sdk = request['version'], request['sdk']
    require(re.fullmatch(r'\d+-r\d+', version) and sdk == version.replace('-r', '-abi1-r'),
            'Check version and sdk in site-release.json')
    linux = next(t for t in catalog.targets if 'linux-x86_64-gnu' in t['loader'])
    previous, old_sdk = catalog.version(linux['window']), catalog.version(linux['sdk'])
    require(version != previous, 'Site already points to this release')
    old_files = catalog.validate()
    generate('--check')
    manifests = {f'html/downloads/{v}/SHA256SUMS' for v in (previous, old_sdk)}
    require(set(git('ls-files', '--', 'html/downloads/*/SHA256SUMS').splitlines()) == manifests,
            'Unexpected existing checksum manifest')
    names = {f.replace(old_sdk, sdk).replace(previous, version) for f in old_files}
    digests = pins(names, version)
    allowed = PAGES | {REGISTRY} | manifests | {f'html/downloads/{v}/SHA256SUMS' for v in (version, sdk)}
    require(not any(Path(f).is_symlink() or Path(f).resolve() != Path.cwd() / f for f in allowed),
            'Unexpected symlink in site output')
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        sizes, wasi = measure_all(folder, digests)
        data = folder / 'sizes.json'
        data.write_text(json.dumps(sizes), encoding='utf8')
        registry = Path(REGISTRY)
        text = registry.read_text(encoding='utf8').replace(old_sdk, sdk).replace(previous, version)
        text, n = re.subn(r'"wasmCoverage": \[\d+, \d+\]', f'"wasmCoverage": [{wasi[4]}, {wasi[1]}]', text)
        require(n == 1, 'Check WASM counts in the download list')
        registry.write_text(text, encoding='utf8')
        render_guides(previous, old_sdk, version, sdk, wasi)
        for name in manifests:
            Path(name).unlink()
        for tag in (version, sdk):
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
    print(f'Checked {len(digests)} downloads and {len(changed)} changed site files')
    emit(head, changed)


if __name__ == '__main__':
    main()
