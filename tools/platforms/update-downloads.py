"""Measure approved release files, render the site locally and emit line edits.

Run from a clean checkout. This script changes its working tree and local index.
It never commits or writes to a remote. SITE lines carry a numbered JSON stream.
For each [path, old_blob, new_blob, edits] apply [start, stop, replacement] edits
in order to text.split('\\n'), then join with '\\n'. Null blob IDs denote missing
files. Verify both blob IDs before publishing any of the changes.
"""
import difflib
import io
import json
import os
from contextlib import redirect_stdout
from pathlib import Path
import re
import subprocess
import sys
import tempfile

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


def pins(names, version, bundle):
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
    payload = load('.github/library-payload.json')
    require(payload['name'] == bundle, 'Shared library archive name mismatch')
    add(bundle, payload['sha256'])
    require(set(expected) == names, f'Check approvals for {sorted(names ^ expected.keys())}')
    return expected


def measure_all(folder, digests, bundle):
    sizes = {}
    # Discard each file before fetching the next. A Full ZIP contains a
    # second copy of the common archive, which is hashed without extraction.
    for i, (name, digest) in enumerate(sorted(digests.items()), 1):
        print(f'Verifying {i}/{len(digests)} {name}')
        path = folder / name
        subprocess.run(['curl', '-q', '--fail', '--silent', '--show-error', '--location',
                        '--proto', '=https', '--proto-redir', '=https', '--retry', '3',
                        '--connect-timeout', '25', '--max-time', '1200',
                        '--output', path, BASE + name], check=True)
        require(subprocess.check_output(['sha256sum', path], text=True).split()[0] == digest,
                f'Published SHA-256 differs from approval for {name}')
        report = io.StringIO()
        with redirect_stdout(report):
            sizes[name] = measure(path)
        included = [line.split()[-1] for line in report.getvalue().splitlines()
                    if line.startswith('INCLUDED ')]
        full = name != bundle and not name.startswith(('LMX-Compact-', 'LMX-Embedded-'))
        require(included == ([digests[bundle]] if full else []),
                f'Check shared archive inside {name}: {included}')
        path.unlink()
    return sizes


def render_guides(previous, old_sdk, version, sdk):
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
    bundle = f'LMX-Libraries-{version}.tar.gz'
    linux = next(t for t in catalog.targets if 'linux-x86_64-gnu' in t['loader'])
    previous, old_sdk = catalog.version(linux['window']), catalog.version(linux['sdk'])
    require(version != previous, 'Site already points to this release')
    old_files = catalog.validate()
    generate('--check')
    manifests = {f'html/downloads/{v}/SHA256SUMS' for v in (previous, old_sdk)}
    require(set(git('ls-files', '--', 'html/downloads/*/SHA256SUMS').splitlines()) == manifests,
            'Unexpected existing checksum manifest')
    names = {f.replace(old_sdk, sdk).replace(previous, version) for f in old_files} | {bundle}
    digests = pins(names, version, bundle)
    allowed = PAGES | {REGISTRY} | manifests | {f'html/downloads/{v}/SHA256SUMS' for v in (version, sdk)}
    require(not any(Path(f).is_symlink() or Path(f).resolve() != Path.cwd() / f for f in allowed),
            'Unexpected symlink in site output')
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        sizes = measure_all(folder, digests, bundle)
        data = folder / 'sizes.json'
        data.write_text(json.dumps(sizes), encoding='utf8')
        registry = Path(REGISTRY)
        text = registry.read_text(encoding='utf8').replace(old_sdk, sdk).replace(previous, version)
        if not catalog.libraries:
            text = text.replace('{', '{\n  "libraries": "' + bundle + '",', 1)
        require(json.loads(text)['libraries'] == bundle, 'Check libraries in catalog.json')
        registry.write_text(text, encoding='utf8')
        render_guides(previous, old_sdk, version, sdk)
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
