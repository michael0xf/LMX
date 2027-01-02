"""Fail closed when a package, ABI, client result or installation receipt is missing."""
import csv
import json
import os
from pathlib import Path
import sys
from inventory import (ROOT, HERE, MIR, WASI, build_ids, canonical, catalog_rows,
                       checked_json, digest, exact, require, source)
from suite import passed

sys.path.insert(0, str(HERE.parent/'delivery'))
from check import checksums, matrix
import releases


def load(path):
    return checked_json(path.read_bytes())


def installation(root):
    evidence = load(root / 'delivery.json')
    require(evidence['mode'] == 'published' and
            evidence['catalogue_sha256'] == digest((ROOT/'lmx-dev/libraries/install/modules.v2.lmx').read_bytes()),
            'Wrong signed catalogue')
    seen = {}
    for row in evidence['rows']:
        key = (row['platform'],row['abi'],row['variant'])
        require(key not in seen, f'Duplicate delivery {key}')
        seen[key] = row
    return seen


def collect(root, out, stage):
    out.mkdir(exist_ok=True, parents=True)
    expected = build_ids() | {MIR}
    groups = catalog_rows()
    errors = []
    rows, summary = [], []
    delivery = {}
    public = stage == 'public'
    if not public and 'SELECTED_ABIS' in os.environ:
        expected = set(checked_json(os.environ['SELECTED_ABIS']))
        require(expected and expected <= (build_ids() | {MIR}), 'Unknown probe target')
    if public:
        try:
            delivery = installation(root)
        except Exception as error:
            errors.append('Delivery: '+str(error))
    wanted = list(matrix()) if public else [dict(platform=t,abi=t,variant='probe') for t in sorted(expected)]
    planned = {(r['platform'], r['abi'], r['variant']) for r in wanted}
    if len(wanted) != len(planned) or {r['platform'] for r in wanted} != expected:
        errors.append('Duplicate or divergent platform plans')
    if public and (set(groups) != expected or planned != set(delivery)):
        errors.append('Catalogues, producers and installation records disagree')
    unexpected = {p.name for p in root.iterdir() if p.is_dir()} - expected
    if unexpected:
        errors.append('Unknown targets '+str(sorted(unexpected)))
    for plan in wanted:
        target, abi, variant = key = (plan['platform'],plan['abi'],plan['variant'])
        folder = root/target
        lists, results, installed = [], [], set()
        label = plan.get('full') or target
        mode = 'pending' if public else 'preflight'
        try:
            lists = load(folder/'inventory.json')
            files = [p['file'] for p in lists]
            require(files and len(files)==len(set(files)), 'Missing or repeated package')
            if public:
                require(set(files) == set(groups[target]), 'Missing variant or unrelated ZIP')
                lists = [p for p in lists if p['file']==label]
                require(len(lists) == 1, 'No inventory for '+label)
            for package in lists:
                require(package['target'] == target, 'ABI mismatch')
                exact(list(package['archives']),label)
                log = load(folder/(package['image']+'.json'))
                require(log['sha256'] == package['image'] and log['target'] == source(target), 'Image mismatch')
                exact(list(log['calls']), label)
                results.append(log['calls'])
            if public:
                receipt = delivery[key]
                require(receipt['full'] == label and receipt['sha256'] == lists[0]['sha256']
                        and receipt['installed'] and receipt['status'] == 'passed', 'Full not installed')
                if plan['compact']:
                    require(receipt.get('compact_checked') and receipt['compact'] == plan['compact'],
                            'Wrong or unverified Compact')
                else:
                    require(target in (WASI,MIR) and receipt['host_only'], 'Missing native Compact')
                if plan.get('sdk'):
                    images = receipt['sdk_libraries']
                    require(receipt['sdk'] == plan['sdk'] and images, 'Unverified SDK')
                    if label.endswith('.apk'):
                        require(receipt['sdk_embeds_compact'] and
                                images['compact']['liblmx.so'] == images['full']['liblmx.so'],
                                'SDK and signed APKs disagree')
                exact(receipt['identifiers'], 'Compact installation')
                installed = set(receipt['identifiers'])
                mode = ('host Compact / ' if receipt.get('host_only') else '')+receipt['delivery']
        except Exception as error:
            errors.append(f'{abi} {variant}: {error}')
        ok = 0
        for name in canonical():
            built = bool(lists) and all(name in p['archives'] for p in lists)
            checked = built and all(p['archives'][name] for p in lists)
            called = bool(results) and len(results) == len(lists) and all(passed(r[name]) for r in results)
            delivered = name in installed if public else None
            ok += int(checked and called and (delivered or not public))
            rows.append([target,abi,variant,label,name,built,checked,called,delivered,mode])
        summary.append([target,abi,variant,ok,len(canonical())-ok,mode])
        if ok != len(canonical()):
            errors.append(f'{abi} {variant}: {ok}/{len(canonical())}')
    with (out/'matrix.csv').open('w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['platform','ABI','variant','package','identifier','built','verified','called',
                         'delivered','installation'])
        writer.writerows(rows)
    if public and not errors:
        try:
            releases.write(out, delivery, checksums(), releases.approvals())
        except Exception as error:
            errors.append('Release records: ' + str(error))
    report = dict(stage=stage, commit=os.environ.get('GITHUB_SHA'), run=os.environ.get('GITHUB_RUN_ID'),
                  identifiers=canonical(), rows=summary, errors=errors)
    (out/'summary.json').write_text(json.dumps(report, indent=2)+'\n')
    lines = ['# LMX Full · '+stage, '', '| Target | ABI | UI | Passed | Gaps | Delivery |',
             '|---|---|---|---:|---:|---|', *['| '+' | '.join(map(str,row))+' |' for row in summary], '',
             *['- '+err for err in errors]]
    text = '\n'.join(lines)+'\n'
    (out/'summary.md').write_text(text)
    print(text)
    if os.environ.get('GITHUB_STEP_SUMMARY'):
        Path(os.environ['GITHUB_STEP_SUMMARY']).write_text(text)
    return int(bool(errors))


if __name__ == '__main__':
    raise SystemExit(collect(Path(sys.argv[1]), Path(sys.argv[2]), os.environ.get('STAGE','public')))
