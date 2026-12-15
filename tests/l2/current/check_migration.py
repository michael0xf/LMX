#!/usr/bin/env python3
"""Verify source selection, provenance hashes and pending status; never parse or run LMX."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check(root):
    issues = []
    def read(relative):
        return json.loads((root / relative).read_text())
    retired = {row['removed_source']: row for row in
               read('tests/retired_source_files.json')['sources']}
    def verify(relative, expected, kind):
        path = root / relative
        if not path.exists() and relative in retired:
            record = retired[relative]
            if (record['sha256'] == expected and record.get('source_git')
                    and (root / record['current_counterpart']).is_file()):
                return
        if not path.is_file() or digest(path) != expected:
            issues.append({'kind': kind, 'path': relative})
    provenance = read('tests/l2/history/call_data_revision_2026-11-30/manifest.json')
    originals = {r['original_path']: r for r in provenance['sources'] if r['original_path'].endswith('.lm2')}
    migration = read('tests/l2/current/migration.json')
    for source in migration['inputs']:
        verify(source['source'], source['sha256'], 'migration_group_hash')
    seen, selected = set(), set()
    for row in migration['cases']:
        name = row['original']
        if name in seen or name not in originals:
            issues.append({'kind': 'duplicate_or_unknown_original', 'path': name})
        seen.add(name)
        if name in originals and row['original_sha256'] != originals[name]['sha256']:
            issues.append({'kind': 'original_hash', 'path': name})
        for field in ('parser', 'compiler', 'runtime'):
            if row.get(field) != 'NOT_RUN':
                issues.append({'kind': 'unexpected_execution_claim', 'path': name, 'field': field})
        if row.get('current'):
            selected.add(row['current'])
            verify(row['current'], row['current_sha256'], 'current_l2_hash')
            if row.get('source_role') not in ('DATA_FRAGMENT', 'R0_CODE', 'P0_GRAPH_INPUT', 'PURE_GRAPH'):
                issues.append({'kind': 'missing_source_role', 'path': row['current']})
            if '/native_pending/' in row['current']:
                if row.get('migration_status') != 'BLOCKED_CURRENT_ABI' or row.get('current_language_conformance') != 'NOT_ESTABLISHED':
                    issues.append({'kind': 'native_reference_promoted_without_rebase', 'path': row['current']})
                if not row.get('abi_rebase_requirement'):
                    issues.append({'kind': 'missing_native_rebase_reason', 'path': row['current']})
            review = row.get('revision_2026_12_02')
            if review:
                verify(review['incoming_source'], review['incoming_sha256'], 'incoming_pending_history_hash')
                revision = '20261214' if row.get('source_profile') == 'repair-2026-12-14' else '20261202'
                expected_id = 'l2-' + revision + '-' + row['current_sha256'][:16]
                if row.get('source_revision_id') != expected_id:
                    issues.append({'kind': 'revised_source_identity', 'path': row['current']})
        elif not row.get('blocker') and not row.get('limitations'):
            issues.append({'kind': 'unexplained_removed_rule', 'path': name})
        if row.get('removed_historical_source') and (root / row['removed_historical_source']).exists():
            issues.append({'kind': 'removed_source_restored', 'path': row['removed_historical_source']})
    if seen != set(originals):
        issues.append({'kind': 'incomplete_l2_map', 'missing': sorted(set(originals) - seen)})
    actual = {p.relative_to(root).as_posix() for p in (root / 'tests/l2/current').rglob('*.lm2')}
    if actual != selected:
        issues.append({'kind': 'l2_source_selection', 'unlisted': sorted(actual-selected), 'missing': sorted(selected-actual)})
    cohorts = [
        'tests/parser/current/call_data_revision/pending.json',
        'tests/parser/current/prefix_revision_2026-12-01/pending.json',
        'tests/parser/current/imported_revision_2026-12-01/pending.json',
    ]
    pending_sources = set()
    reviewed = {}
    records = 0
    for path in cohorts:
        cohort = read(path)
        # Some pending inputs have since received a grammar review. Results
        # from a previous source revision must never follow the file name.
        for entry in cohort.get('grammar_expectations', []):
            reviewed[entry['current_source']] = (entry['current_source_sha256'], entry['grammar_expectation'])
        for field in ('parser_execution', 'build_execution', 'runtime_execution'):
            if cohort.get(field) != 'NOT_RUN':
                issues.append({'kind': 'cohort_execution_claim', 'path': path, 'field': field})
        for row in cohort.get('cases', []) + cohort.get('additional_cases', []):
            records += 1
            source = row.get('current_source') or row.get('source')
            if source and row.get('status') not in ('RETIRED_RULE', 'REMOVED_RULE'):
                expected = row.get('current_source_sha256') or row.get('source_sha256')
                if expected is None:
                    issues.append({'kind': 'missing_source_hash', 'path': source})
                else:
                    verify(source, expected, 'pending_p0_source_hash')
                pending_sources.add(source)
            elif not row.get('reason') and not row.get('blocker') and not row.get('counterpart'):
                issues.append({'kind': 'unexplained_p0_retirement', 'record': row})
    exact = read('tests/parser/current/expectations.json')
    for row in exact:
        if not (root / row['path']).is_file():
            issues.append({'kind': 'missing_exact_source', 'path': row['path']})
        elif (row['path'] in pending_sources
              and row.get('expectation_status') != 'PENDING_KERNEL3'):
            verdict = {0: 'accept', 1: 'refuse'}.get(row.get('exit'))
            if not verdict or reviewed.get(row['path']) != (digest(root / row['path']), verdict):
                issues.append({'kind': 'pending_source_with_old_exact_receipt', 'path': row['path']})
        if row.get('stdout_file') and not (root / row['stdout_file']).is_file():
            issues.append({'kind': 'missing_exact_golden', 'path': row['stdout_file']})
    dynamic = read('tests/parser/current/dynamic_binding/pending.json')
    for row in dynamic['sources']:
        verify(row['source'], row['sha256'], 'dynamic_mirror_hash')
        verify(row['canonical_source'], row['sha256'], 'dynamic_canonical_hash')
        source, canonical = root / row['source'], root / row['canonical_source']
        if source.is_file() and canonical.is_file():
            if source.read_bytes() != canonical.read_bytes() or source.stat().st_size != row['bytes']:
                issues.append({'kind': 'dynamic_mirror_bytes', 'path': row['source']})
    expected = read('tests/l2/dynamic_binding/expectations.pending.json')
    documents = {}
    for row in expected['cases']:
        verify(row['source'], row['source_sha256'], 'dynamic_observation_source_hash')
        path = row['canonical_expectations']
        if path not in documents:
            by_id = {}
            for case in read(path)['cases']:
                if 'entries' in case:
                    for number, entry in enumerate(case['entries'], 1):
                        by_id[f"{case['id']}__{number}"] = (entry['call'], entry['expected'], case['negative'])
                else:
                    by_id[case['id']] = (case['entrypoint'], case['expected'], case['negative'])
            documents[path] = by_id
        observed = (row['entrypoint'], row['expected'], row['negative'])
        if documents[path].get(row['id']) != observed:
            issues.append({'kind': 'dynamic_case_differs_from_documentation', 'path': path, 'id': row['id']})
    dynamic_l2 = expected['revised_l2_fixtures']
    by_source = {row['current']: row for row in migration['cases'] if row.get('current')}
    for row in dynamic_l2:
        verify(row['source'], row['sha256'], 'dynamic_l2_endpoint_hash')
        selected_case = by_source.get(row['source'])
        if selected_case is None or row.get('current_counterpart') != row['source']:
            issues.append({'kind': 'dynamic_l2_source_selection', 'path': row['source']})
        elif row['expected_by_branch'] != selected_case['expected_return']:
            issues.append({'kind': 'dynamic_l2_pending_observations', 'path': row['source']})
        if row.get('source_format') != 'STRUCTURAL_DATA_CODE' or row.get('production_runtime') != 'NOT_RUN':
            issues.append({'kind': 'dynamic_l2_source_status', 'path': row['source']})
        origin = row.get('retired_origin', {})
        if origin.get('status') != 'REMOVED_OBSOLETE_SYNTAX' or not origin.get('original_sha256'):
            issues.append({'kind': 'dynamic_l2_retired_provenance', 'path': row['source']})
        elif (root / origin['removed_path']).exists():
            issues.append({'kind': 'removed_dynamic_source_restored', 'path': origin['removed_path']})
    return {'schema': 'lmx-current-migration-static-check-v2',
            'status': 'STATIC_MAPPING_FAIL' if issues else 'STATIC_MAPPING_PASS',
            'l2_original_sources': len(originals), 'l2_current_sources': len(selected),
            'l2_removed_rule_cases': len(originals)-len(selected),
            'l2_blocked_current_abi_sources': sum(row.get('migration_status') == 'BLOCKED_CURRENT_ABI' for row in migration['cases']),
            'parser_expectation_records': len(exact),
            'parser_pending_kernel3_records': sum(r.get('expectation_status') == 'PENDING_KERNEL3' for r in exact),
            'pending_mapping_records': records,
            'pending_source_files': len(pending_sources),
            'dynamic_mirror_sources': len(dynamic['sources']), 'dynamic_l2_endpoints': len(dynamic_l2), 'issues': issues,
            'parser_execution': 'NOT_RUN', 'build_execution': 'NOT_RUN', 'runtime_execution': 'NOT_RUN'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[3])
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    result = check(args.root.resolve())
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n')
    print(json.dumps(result, ensure_ascii=False))
    return int(bool(result['issues']))


if __name__ == '__main__':
    raise SystemExit(main())
