#!/usr/bin/env python3
"""Apply reviewed native-availability facts without reparsing C typedefs.

The input is an explicit evidence ledger, not an nm-missing-symbol list.
Inline functions, macros and disabled platform branches must not be inferred
to be absent implementations. Source declarations and stable IDs are retained.
Run the ordinary projection refresh and check_adapter_drafts after applying.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
from pathlib import Path

import build_c_catalog as catalog
import build_adapter_drafts as adapters


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def apply(project, findings, check_only=False):
    root = project / 'docs/core_catalog'
    rows = findings['entries']
    by_id = {r['id']: r for r in rows}
    if len(by_id) != len(rows):
        raise ValueError('Duplicate admission finding')
    permitted = {'availability', 'ffi_disposition', 'targets'}
    for row in rows:
        if not set(row['set']) <= permitted:
            raise ValueError('This audit cannot rewrite a declaration or ABI: ' + row['id'])
        source = project / row['header']['path']
        if digest(source) != row['header_sha256']:
            raise ValueError('Reviewed header changed; repeat native review: ' + str(source))
    components, models = catalog.read_catalog(root)
    models_before = copy.deepcopy(models.rows)
    models.lookup = {catalog.frozen(row): i for i, row in enumerate(models.rows)}
    receipts, seen = [], set()
    for component in components:
        if not any(r['component'] == component.cid for r in rows):
            continue
        original = [component.decode_entry(eid, raw) for eid, raw in component.entries.items()]
        previous_plans = list(adapters._read_component(root / 'bindings/source/plans' / (component.ci + '.lmx')))
        if [p['id'] for p in previous_plans] != [e['id'] for e, _ in original]:
            raise ValueError('Canonical entries and stored plans differ: ' + component.cid)
        rebuilt = catalog.Component(copy.deepcopy(component.info), models)
        plans, expected_entries, changed = [], [], []
        for (entry, placement), previous_plan in zip(original, previous_plans):
            entry = copy.deepcopy(entry)
            plan = copy.deepcopy(previous_plan)
            row = by_id.get(entry['id'])
            if row:
                if row['component'] != component.cid or row['symbol'] != entry['name']:
                    raise ValueError('Finding identity differs from canonical source: ' + entry['id'])
                if row['header'] != entry['source']:
                    raise ValueError('Finding source location differs: ' + entry['id'])
                seen.add(entry['id'])
                before = {key: entry.get(key) for key in row['set']}
                entry.update(copy.deepcopy(row['set']))
                note = 'Native admission audit 2026-11-30: ' + row['reason']
                if note not in entry.setdefault('notes', []):
                    entry['notes'].append(note)
                # Routing and selected-profile facts do not change a typedef
                # proof. Preserve the exact reviewed argument/result ABI data.
                fresh = adapters.make_plan(entry, placement, {})
                plan.update({key: value for key, value in fresh.items()
                             if key not in {'parameters', 'return'}})
                if plan['parameters'] != previous_plan['parameters'] or plan['return'] != previous_plan['return']:
                    raise ValueError('Admission migration changed ABI facts')
                plan.update(adapters.grouped_route(entry, placement, plan))
                errors = adapters.plan_contract_errors(plan, entry, placement)
                if errors:
                    raise ValueError(entry['id'] + ': ' + repr(errors))
                if entry != original[len(plans)][0] or plan != previous_plan:
                    changed.append(entry['id'])
                receipts.append({'id': entry['id'], 'symbol': entry['name'],
                                 'component': component.cid, 'before': before,
                                 'after': row['set'], 'status': plan['status'],
                                 'parameter_and_result_abi': 'UNCHANGED',
                                 'native_gate': plan['c_gate']})
            rebuilt.add_entry(entry, placement)
            plans.append(plan)
            expected_entries.append((entry, placement))
        if models.rows != models_before:
            raise ValueError('Admission migration unexpectedly introduced a type model')
        if check_only:
            if changed:
                raise ValueError('Pending admission migration: ' + ', '.join(changed))
            continue
        if not changed:
            continue
        catalog.write(root / 'bindings/source/catalog' / (component.ci + '.lmx'), rebuilt.text())
        catalog.write(root / 'bindings/source/plans' / (component.ci + '.lmx'), adapters.encode_component(rebuilt, plans))
        reread = catalog.read_catalog(root, component.cid)[0][0]
        if [reread.decode_entry(eid, raw) for eid, raw in reread.entries.items()] != expected_entries:
            raise ValueError('Canonical roundtrip changed source facts: ' + component.cid)
        if list(adapters._read_component(root / 'bindings/source/plans' / (component.ci + '.lmx'))) != plans:
            raise ValueError('Typed plan roundtrip changed ABI facts: ' + component.cid)
    if seen != set(by_id):
        raise ValueError('Unknown entry IDs: ' + ', '.join(sorted(set(by_id) - seen)))
    if not check_only:
        adapters.generate_bindings_only(root)
    return {'status': 'NATIVE_ADMISSION_CHECK_PASS' if check_only else 'NATIVE_ADMISSION_MIGRATION_PASS',
            'entries': receipts, 'declarations_and_ids': 'PRESERVED',
            'lmx_runtime': 'NOT_RUN',
            'scope': 'Reviewed availability/routing facts; this tool is not a linker or ABI/runtime acceptance test.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project', type=Path, default=Path(__file__).resolve().parents[3])
    parser.add_argument('--findings', type=Path)
    parser.add_argument('--report', type=Path)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    project = args.project.resolve()
    findings_file = args.findings or project / 'docs/core_catalog/validation/native_admission_findings_20261130.json'
    findings = json.loads(findings_file.read_text(encoding='utf-8'))
    result = apply(project, findings, args.check)
    result['findings_sha256'] = digest(findings_file)
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({'status': result['status'], 'entries': len(result['entries']),
                      'lmx_runtime': 'NOT_RUN'}, ensure_ascii=False))


if __name__ == '__main__':
    main()
