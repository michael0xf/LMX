#!/usr/bin/env python3
"""Sync the selected P0 inputs and pending L2 observations from their reviewed sources."""
import argparse
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]


def load(path):
    return json.loads(path.read_bytes())


def dump(obj):
    return (json.dumps(obj, ensure_ascii=False, indent=2) + '\n').encode('utf-8')


def observations(path):
    for case in load(path)['cases']:
        if 'entries' in case:
            for n, entry in enumerate(case['entries'], 1):
                yield case['id'] + '__' + str(n), case, entry['call'], entry['expected']
        else:
            yield case['id'], case, case['entrypoint'], case['expected']


def targets():
    manifest_path = HERE / 'pending.json'
    manifest = load(manifest_path)
    expected_path = ROOT / manifest['runtime_expectations']
    expected = load(expected_path)
    outputs, sources, catalogues = {}, {}, {}
    # Refuse to transplant historical parser receipts to another byte sequence.
    confirmed = {row['path'] for row in load(HERE.parent / 'expectations.json')}
    for row in manifest['sources']:
        source = ROOT / row['source']
        if source.parent != HERE or row['source'] in confirmed or row['source'] in sources:
            raise ValueError('Duplicate, unowned or already registered P0 input ' + row['source'])
        data = (ROOT / row['canonical_source']).read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        if digest != row['sha256']:
            row.setdefault('incoming_sha256', row['sha256'])
            row.update(sha256=digest, bytes=len(data),
                       source_revision_id=f"{row['id']}.{manifest['revision'].replace('-', '')}.{digest[:12]}")
        outputs[source] = data
        sources[row['source']] = row
    for row in expected['cases']:
        canonical = ROOT / row['canonical_expectations']
        if canonical not in catalogues:
            catalogues[canonical] = {key: (case, call, result)
                                     for key, case, call, result in observations(canonical)}
        case, call, result = catalogues[canonical][row['id']]
        source = sources[row['source']]
        if ((canonical.parent / case['source']) != ROOT / source['canonical_source']
                or row['canonical_source'] != source['canonical_source']):
            raise ValueError('Inconsistent source selection ' + row['id'])
        for key in ('production_parser', 'production_runtime'):
            if row[key] != 'NOT_RUN':
                raise ValueError('Preserve the actual execution record for ' + row['id'])
        # The expected outcome is an independent assertion. A changed observation
        # needs explicit review, even when the source text has been updated.
        if (call, result, case['negative']) != (row['entrypoint'], row['expected'], row['negative']):
            raise ValueError('Review pending expectation ' + row['id'])
        for key in ('title', 'note', 'inputs'):
            if key in row and key in case:
                row[key] = case[key]
        digest = source['sha256']
        if row['source_sha256'] != digest:
            row['source_sha256'] = digest
            row['observation_revision_id'] = f"{row['id']}.{expected['revision'].replace('-', '')}.{digest[:12]}"
    outputs[manifest_path] = dump(manifest)
    outputs[expected_path] = dump(expected)
    return outputs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    changed = []
    for path, data in targets().items():
        if not path.exists() or path.read_bytes() != data:
            changed.append(path.relative_to(ROOT).as_posix())
            if not args.check:
                path.write_bytes(data)
    print(json.dumps({'changed': changed, 'production_execution': 'NOT_RUN'}))
    return int(args.check and bool(changed))


if __name__ == '__main__':
    raise SystemExit(main())
