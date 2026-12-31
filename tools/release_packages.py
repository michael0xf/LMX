"""Publish new installers before the site update. Retire obsolete assets after deployment."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess

REPO = 'michael0xf/LMX'
TAG = 'lmx-downloads'
ROOT = Path(__file__).resolve().parents[1]
BASE = f'https://github.com/{REPO}/releases/download/{TAG}/'


def gh(*args):
    return subprocess.check_output(['gh', *args, '--repo', REPO], text=True)


def inventory():
    manifests = sorted((ROOT / 'html/downloads').glob('*/SHA256SUMS'))
    expected = {}
    for path in manifests:
        # Use the index, not manifests left in a checkout by old builds.
        name = path.relative_to(ROOT).as_posix()
        if not subprocess.check_output(['git', '-C', ROOT, 'ls-files', '--', name]):
            continue
        for line in path.read_text().splitlines():
            digest, filename = re.fullmatch(r'([a-f0-9]{64})  (LMX-[\w.-]+\.(?:zip|apk))', line).groups()
            if filename in expected:
                raise SystemExit(f'Duplicate package: {filename}')
            expected[filename] = digest
    links = set()
    for doc in ['index.html','html/index.html','html/index.en.md','html/index.ru.md',
                'html/language.en.md','html/language.ru.md']:
        text = (ROOT/doc).read_text()
        url = re.escape(BASE) + r'(?P<file>LMX-[\w.-]+\.(?:zip|apk))'
        pattern = (r'\[(?P<label>[^\]\n]+)\]\(' + url + r'\)' if doc.endswith('.md')
                   else r'<a\b[^>]*href="' + url + r'"[^>]*>(?P<label>[^<]+)</a>')
        matches = list(re.finditer(pattern, text))
        if not matches or len(matches) != len(re.findall(url, text)):
            raise SystemExit(f'{doc}: missing or unrecognized package link')
        for match in matches:
            filename = match['file']
            version = re.search(r'-(\d+(?:-abi\d+)?-r\d+)-', filename)
            labels = re.findall(r'\b\d+(?:-abi\d+)?-r\d+\b', match['label'])
            if not version or labels != [version[1]]:
                raise SystemExit(f"{doc}: check label '{match['label']}' for {filename}")
            links.add(filename)
    if not links or links != set(expected):
        raise SystemExit(f'Fix links or checksums first: {links ^ set(expected)}')
    return expected


def sync():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', type=Path, nargs='?', default=Path('.'), help='folder with new ZIP and APK files')
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--retire', action='store_true', help='delete replaced assets after Pages deploys')
    mode.add_argument('--publish', action='store_true', help='upload missing packages')
    args = parser.parse_args()
    expected = inventory()
    assets = {item['name']:item['digest'] for item in json.loads(
        subprocess.check_output(['gh', 'api', f'repos/{REPO}/releases/tags/{TAG}'], text=True))['assets']}
    missing = []
    for name, digest in expected.items():
        if name in assets:
            if assets[name] != 'sha256:' + digest:
                raise SystemExit(f'Use a new version for changed bytes: {name}')
            continue
        path = args.directory/name
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise SystemExit(f'Invalid SHA-256: {name}')
        missing.append(path)
    if args.retire:
        if missing:
            raise SystemExit('New downloads are missing')
        # Never remove pending uploads, pinned CI fixtures or unrelated assets.
        # A newer push can overtake the Pages job that first deployed this release.
        # Compare only the last manifest change on main, never unrelated assets.
        def git(*args):
            return subprocess.check_output(['git', '-C', ROOT, *args], text=True)
        manifest = 'html/downloads/*/SHA256SUMS'
        release = git('log', '-1', '--first-parent', '--format=%H', 'HEAD', '--', manifest).strip()
        if not release or not git('show', '-s', '--format=%P', release).strip():
            print('No previous manifest in this checkout. Keeping older packages.')
            return
        if git('diff', '--name-only', release, 'HEAD', '--', manifest):
            raise SystemExit('Inconsistent manifest history')
        diff = git('diff', '--no-renames', '-U0', release+'^', release, '--', manifest)
        old = {name: sha for sha, name in re.findall(
            r'^-([a-f0-9]{64})  (LMX-[\w.-]+\.(?:zip|apk))$', diff, re.M)}
        candidates = sorted(old.keys() & (assets.keys() - expected.keys()))
        for name in candidates:
            if assets[name] != 'sha256:' + old[name]:
                raise SystemExit(f'Refusing to retire a different file: {name}')
        for name in candidates:
            print('Retiring', name)
            gh('release', 'delete-asset', TAG, name, '--yes')
        return
    print('Upload:', *missing)
    if args.publish and missing:
        gh('release', 'upload', TAG, *map(str, missing))


if __name__ == '__main__':
    sync()
