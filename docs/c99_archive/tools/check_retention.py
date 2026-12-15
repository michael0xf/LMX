#!/usr/bin/env python3
"""Check the audited third_party file set and the global extras byte budget."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import sys


def main():
    project = Path(__file__).resolve().parents[3]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path,
                        default=project / 'third_party/lmx_c99_compact')
    parser.add_argument('--manifest', type=Path,
                        default=Path(__file__).resolve().parents[1] /
                        'THIRD_PARTY_RETENTION_2026-11-30.json')
    parser.add_argument('--verify-hashes', action='store_true')
    args = parser.parse_args()
    data = json.loads(args.manifest.read_text())
    args.root = args.root.resolve()
    rows = data['files']
    expected = {row['path']: row for row in rows}
    errors = []
    if len(rows) != len(expected):
        errors.append('Duplicate paths in the retention manifest')
    if args.root.parent.name == 'third_party':
        for sibling in args.root.parent.iterdir():
            if sibling == args.root:
                continue
            if sibling.is_file() or sibling.is_symlink() or any(
                    p.is_file() or p.is_symlink() for p in sibling.rglob('*')):
                errors.append('Unclassified third_party sibling: ' + sibling.name)
    current = {}
    for path in args.root.rglob('*'):
        if path.is_symlink():
            errors.append('Unclassified symbolic link: ' + str(path.relative_to(args.root)))
        elif path.is_file():
            current[path.relative_to(args.root).as_posix()] = path
    missing = sorted(set(expected) - set(current))
    unknown = sorted(set(current) - set(expected))
    errors += ['Missing retained file: ' + name for name in missing]
    errors += ['File needs explicit classification: ' + name for name in unknown]
    totals = Counter()
    counts = Counter()
    changed = []
    for name in sorted(set(expected) & set(current)):
        row = expected[name]
        category = row['category']
        if category not in {'B', 'E', 'L', 'P'}:
            errors.append('Invalid category for ' + name)
            continue
        path = current[name]
        size = path.stat().st_size
        totals[category] += size
        counts[category] += 1
        if args.verify_hashes:
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            if digest != row['sha256'] or size != row['bytes']:
                changed.append(name)
    errors += ['Snapshot content changed: ' + name for name in changed]
    within_budget = 3 * totals['E'] <= totals['B']
    if not within_budget:
        errors.append('Budget exceeded: 3 * E > B')
    result = {
        'status': 'FAIL' if errors else 'PASS',
        'regular_files': sum(counts.values()),
        'categories': {key: {'files': counts[key], 'bytes': totals[key]}
                       for key in ('B', 'E', 'L', 'P')},
        'extras_to_build_sources_percent':
            round(100 * totals['E'] / totals['B'], 6) if totals['B'] else None,
        'constraint': '3 * E <= B',
        'within_budget': within_budget,
        'hashes_checked': args.verify_hashes,
        'errors': errors,
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main())
