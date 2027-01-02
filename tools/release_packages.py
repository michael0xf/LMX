"""Publish new installers before the site update. Retire obsolete assets after deployment."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess

REPO = 'michael0xf/LMX'
TAG = 'lmx-downloads'
ROOT = Path(__file__).resolve().parents[1]
BASE = f'https://github.com/{REPO}/releases/download/{TAG}/'
PACKAGE = r'LMX-[\w.-]+\.(?:zip|apk)'
FREEDOS_SUFFIX = '-freedos-x86.zip'
NT4_FULL_SUFFIX = '-windows-nt4-x86-full198.zip'
NT4_COMPACT_SUFFIX = '-windows-nt4-x86.zip'
NT4_SUFFIXES = (NT4_FULL_SUFFIX, NT4_COMPACT_SUFFIX)


def freedos_editions(tag):
    return {f'LMX-{prefix}{tag}{FREEDOS_SUFFIX}': role for prefix, role in (
        ('', 'lmx'), ('Terminal-', 'lmx-terminal'),
        ('Compact-', 'loader'), ('Compact-Terminal-', 'loader-terminal'))}


def nt4_editions(tag):
    return {f'LMX-{prefix}{tag}{suffix}': role for prefix, suffix, role in (
        ('', NT4_FULL_SUFFIX, 'lmx'), ('Terminal-', NT4_FULL_SUFFIX, 'lmx-terminal'),
        ('Compact-', NT4_COMPACT_SUFFIX, 'compact'),
        ('Compact-Terminal-', NT4_COMPACT_SUFFIX, 'compact-terminal'))}


def edition_version(names, suffix, editions, platform):
    """Full, Compact and their terminal counterparts move as one release."""
    files = {name for name in names if name.endswith(suffix)}
    match = re.search(r'-(\d+-r\d+)-', next(iter(files), ''))
    if not match or files != editions(match[1]).keys():
        raise SystemExit(f'Expected all four {platform} ZIPs of the same version')
    return match[1]


def freedos_version(names):
    return edition_version(names, FREEDOS_SUFFIX, freedos_editions, 'FreeDOS')


def nt4_version(names):
    return edition_version(names, NT4_SUFFIXES, nt4_editions, 'NT4')


def check_freedos_replacements(old, expected):
    """Validate a complete replacement, returning True for a FreeDOS-only retirement."""
    removed = set(old) - set(expected)
    if any(name.endswith(FREEDOS_SUFFIX) for name in removed):
        previous = freedos_version(removed)
        current = freedos_version(expected)
        if tuple(map(int, current.split('-r'))) <= tuple(map(int, previous.split('-r'))):
            raise SystemExit('Refusing to retire FreeDOS without a newer complete release')
        return removed == freedos_editions(previous).keys()
    return False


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
            digest, filename = re.fullmatch(r'([a-f0-9]{64})  (' + PACKAGE + ')', line).groups()
            if filename in expected:
                raise SystemExit(f'Duplicate package: {filename}')
            expected[filename] = digest
    links = set()
    for doc in ['index.html','html/index.html','html/index.en.md','html/index.ru.md',
                'html/language.en.md','html/language.ru.md']:
        text = (ROOT/doc).read_text()
        url = re.escape(BASE) + r'(?P<file>' + PACKAGE + ')'
        pattern = (r'\[(?P<label>[^\]\n]+)\]\(' + url + r'\)' if doc.endswith('.md')
                   else r'<a\b[^>]*href="' + url + r'"[^>]*>(?P<label>[^<]+)</a>')
        matches = list(re.finditer(pattern, text))
        if not matches or len(matches) != len(re.findall(url, text)):
            raise SystemExit(f'{doc}: missing or unrecognized package link')
        for match in matches:
            filename = match['file']
            version = re.search(r'-(\d+(?:-abi\d+)?-r\d+)(?:-|\.)', filename)
            labels = re.findall(r'\b\d+(?:-abi\d+)?-r\d+\b', match['label'])
            if not version or labels != [version[1]]:
                raise SystemExit(f"{doc}: check label '{match['label']}' for {filename}")
            links.add(filename)
    if not links or links != set(expected):
        raise SystemExit(f'Fix links or checksums first: {links ^ set(expected)}')
    return expected


def product(filename):
    """Keep the edition, ABI, target and file type identical across releases."""
    match = re.fullmatch(
        r'(LMX-(?:Compact-Terminal-|Compact-|Terminal-|Embedded-|Preview-)?)'
        r'([1-9][0-9]*)(-abi[1-9][0-9]*)?-r([0-9]+)'
        r'(-[a-z0-9_]+(?:-[a-z0-9_]+)*\.(?:zip|apk))', filename)
    if match:
        return (match[1], match[3], match[5]), (int(match[2]), int(match[4]))


def check_nt4_replacements(old, expected):
    """An NT-only update may retire exactly its four replaced ZIPs."""
    removed = set(old) - set(expected)
    if not any(name.endswith(NT4_SUFFIXES) for name in removed):
        return False
    previous = nt4_version(removed)
    current = nt4_version(expected)
    revision = tuple(map(int, current.split('-r')))
    if revision <= tuple(map(int, previous.split('-r'))):
        raise SystemExit('Refusing to retire NT4 without a newer complete release')
    others = removed - nt4_editions(previous).keys()
    if others:
        # Only a common release may also retire other targets. Require an
        # actual Linux Full update and same-product successors for all removals.
        active = {product(name)[0] for name in expected if product(name) and product(name)[1] == revision}
        if (not any(re.fullmatch(r'LMX-\d+-r\d+-linux-x86_64\.zip', name) for name in others)
                or any(not product(name) or product(name)[0] not in active or product(name)[1] >= revision
                       for name in others)):
            raise SystemExit('Unexpected removals alongside four NT4 ZIPs')
    return True


def artifact_candidates(expected, artifacts, repository_id):
    active = {}
    for name in expected:
        entry = product(name)
        if entry:
            key, version = entry
            # Preserve all versions still linked by the active site.
            active[key] = min(active.get(key, version), version)

    def replaced(filename):
        entry = product(filename)
        return entry and entry[0] in active and entry[1] < active[entry[0]]

    candidates = {}
    for item in artifacts:
        run = item.get('workflow_run') or {}
        if (item.get('expired') is not False or run.get('head_branch') != 'main'
                or run.get('repository_id') != repository_id
                or run.get('head_repository_id') != repository_id):
            continue
        name = item['name']
        # Standard ZIP jobs upload under the product stem. The Android
        # signing job keeps Full and Compact in one artifact.
        pair = re.fullmatch(r'LMX-([1-9][0-9]*-r[0-9]+)-android-signed', name)
        if pair:
            products = [f'LMX-{edition}{pair[1]}-android.apk' for edition in ('', 'Compact-')]
        else:
            products = [name if name.endswith(('.zip', '.apk')) else name + '.zip']
        if all(replaced(filename) for filename in products):
            artifact_id = item['id']
            if type(artifact_id) is not int or artifact_id <= 0:
                raise SystemExit('Invalid artifact ID')
            candidates[artifact_id] = name
    return candidates


def retire_artifacts(expected, assets):
    if os.environ.get('GITHUB_REPOSITORY') != REPO or os.environ.get('GITHUB_REF') != 'refs/heads/main':
        raise SystemExit('Artifact cleanup requires this repository on main')
    repository_id = int(os.environ['GITHUB_REPOSITORY_ID'])
    if repository_id <= 0 or not expected:
        raise SystemExit('Missing repository or active downloads')
    for name, digest in expected.items():
        if assets.get(name) != 'sha256:' + digest:
            raise SystemExit(f'Missing or changed active download: {name}')
    # Finish all pages before deleting anything, so pagination cannot skip rows.
    endpoint = f'repos/{REPO}/actions/artifacts'
    pages = json.loads(subprocess.check_output(
        ['gh', 'api', '--paginate', '--slurp', endpoint+'?per_page=100'], text=True))
    items = (item for page in pages for item in page['artifacts'])
    obsolete = artifact_candidates(expected, items, repository_id)
    print(f'{len(expected)} verified downloads, {len(obsolete)} superseded CI artifacts')
    for artifact_id, name in sorted(obsolete.items()):
        print('Retiring CI artifact', artifact_id, name, flush=True)
        subprocess.run(['gh', 'api', '--method', 'DELETE', f'{endpoint}/{artifact_id}'], check=True)


def sync():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', type=Path, nargs='?', default=Path('.'), help='folder with new packages')
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--retire', action='store_true', help='delete replaced assets after Pages deploys')
    mode.add_argument('--retire-artifacts', action='store_true', help='delete replaced CI packages after signing')
    mode.add_argument('--publish', action='store_true', help='upload missing packages')
    args = parser.parse_args()
    expected = inventory()
    assets = {item['name']:item['digest'] for item in json.loads(
        subprocess.check_output(['gh', 'api', f'repos/{REPO}/releases/tags/{TAG}'], text=True))['assets']}
    if args.retire_artifacts:
        return retire_artifacts(expected, assets)
    missing = []
    for name, digest in expected.items():
        if name in assets:
            if assets[name] != 'sha256:' + digest:
                raise SystemExit(f'Use a new version for changed bytes: {name}')
            continue
        path = args.directory/name
        data_hash = hashlib.sha256()
        with path.open('rb') as stream:
            for chunk in iter(lambda: stream.read(1024 * 1024), b''):
                data_hash.update(chunk)
        if data_hash.hexdigest() != digest:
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
            r'^-([a-f0-9]{64})  (' + PACKAGE + ')$', diff, re.M)}
        freedos_only = check_freedos_replacements(old, expected)
        nt4_changed = check_nt4_replacements(old, expected)
        # An approved pair of Android APKs or a set of previews can be
        # superseded while staging, before the site ever links to them.
        # Require both approvals from first-parent history and an exact
        # installed replacement in the active, verified site inventory.
        for source in (() if freedos_only or nt4_changed else ('android', 'commander')):
            approval = f'.github/{source}-publication.json'
            commit = git('log', '-1', '--first-parent', '--format=%H', release, '--', approval).strip()
            if not commit or not git('show', '-s', '--format=%P', commit).strip():
                continue
            current = json.loads(git('show', f'{commit}:{approval}'))
            previous = json.loads(git('show', f'{commit}^:{approval}'))
            version, prior = current['version'], previous['version']
            if not all(re.fullmatch(r'\d+-r\d+', v) for v in (version, prior)):
                continue
            if version.split('-')[0] != prior.split('-')[0] or int(version.split('r')[1]) <= int(prior.split('r')[1]):
                continue
            def approved(entry):
                v = entry['version']
                if source == 'android':
                    return {n: h for n, h in entry['sha256'].items()
                            if n in (f'LMX-{v}-android.apk', f'LMX-Compact-{v}-android.apk')}
                return {f'LMX-Preview-{v}-{k}.zip': data['sha256']
                        for k, data in entry['ports'].items() if 'sha256' in data and k in (
                            'linux-riscv64-musl-graphics', 'mir-linux-x86_64-terminal',
                            'mir-linux-x86_64-graphics', 'wasm-wasi-node')}
            active = approved(current)
            for name, digest in approved(previous).items():
                successor = name.replace('-' + prior + '-', '-' + version + '-')
                if successor in expected and active.get(successor) == expected[successor]:
                    old.setdefault(name, digest)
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
