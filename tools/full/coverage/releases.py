"""Record every verified public distribution, including shared downloads and SDKs."""
import csv
import re
import subprocess
from inventory import ROOT, checked_json, require

BASE = 'https://github.com/michael0xf/LMX'
FILES = BASE + '/releases/download/lmx-downloads/'


def producer(run):
    require(type(run) is int and run > 0, 'Invalid build run')
    repo = 'michael0xf/LMX'
    data = checked_json(subprocess.check_output(['gh', 'api', f'repos/{repo}/actions/runs/{run}']))
    require(data['id'] == run and data['head_branch'] == 'main'
            and data['head_repository']['full_name'] == data['repository']['full_name'] == repo
            and data['event'] in ('push', 'workflow_dispatch')
            and re.fullmatch('[0-9a-f]{40}', data['head_sha']), 'Invalid producer for ' + str(run))
    return data['head_sha']


def approvals():
    def read(key):
        return checked_json((ROOT/'.github'/(key+'-publication.json')).read_bytes())
    pins = read('kit')
    legacy = read('platform')
    android = read('android')
    require(not (pins.keys() & legacy.keys()), 'Overlapping ZIP approvals')
    pins.update(legacy)
    for file, digest in android['sha256'].items():
        require(file not in pins, 'Duplicate APK approval')
        pins[file] = dict(run=android['run'], sha256=digest)
    return pins


def write(out, receipts, hashes, pins, resolve=producer):
    require(set(hashes) == set(pins), 'Site files differ from approvals')
    seen = set()
    commits = {}
    rows = []
    for (platform, abi, variant), receipt in sorted(receipts.items()):
        require(receipt['status'] == 'passed', 'Unverified public file')
        for role in ('full', 'compact', 'sdk'):
            name = receipt.get(role)
            if not name:
                continue
            field = 'sha256' if role == 'full' else role + '_sha256'
            require(receipt[field] == hashes[name] == pins[name]['sha256'], 'Unrelated file ' + name)
            run = pins[name]['run']
            if run not in commits:
                commits[run] = resolve(run)
            version = re.search(r'-(\d+-(?:abi1-)?r\d+)-', name)[1]
            result = {'full': 'installed and called', 'compact': 'checked without Full',
                      'sdk': 'library matched Compact'}[role]
            rows.append([platform, abi, variant, role, version, name, hashes[name], commits[run],
                         f'{BASE}/actions/runs/{run}', FILES + name, result])
            seen.add(name)
    require(seen == set(hashes), 'Untested downloads ' + str(sorted(set(hashes)-seen)))
    with (out/'releases.csv').open('w', newline='', encoding='utf8') as f:
        writer = csv.writer(f)
        writer.writerow(['platform', 'ABI', 'variant', 'role', 'version', 'file', 'SHA-256',
                         'build_commit', 'build_CI', 'public_URL', 'result'])
        writer.writerows(rows)
