#!/usr/bin/env python3
"""Read-only source/mirror check. Reuses the existing Markdown extractor; never parses LMX."""
from __future__ import annotations
import argparse
from collections import Counter
import hashlib
import importlib.util
import json
from pathlib import Path


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def check(root: Path) -> dict:
    directory = root / 'tests/spec_revision_examples'
    manifest_path = directory / 'manifest.json'
    manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
    extractor_path = root / 'tests/doc_examples/tools/author/audit_merged_catalogue.py'
    spec = importlib.util.spec_from_file_location('doc_example_fences', extractor_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    issues, mappings, cache = [], [], {}
    fixtures = manifest['fixtures']
    listed = set()
    identities = set()
    origins_seen = set()
    for key in ('parser_execution', 'build_execution', 'runtime_execution'):
        if manifest.get(key) != 'NOT_RUN':
            issues.append({'kind': 'unexpected_execution_claim', 'field': key})
    if manifest.get('extractor_sha256') != sha(extractor_path.read_bytes()):
        issues.append({'kind': 'extractor_changed'})
    for fixture in fixtures:
        ident = fixture['id']
        if ident in identities:
            issues.append({'kind': 'duplicate_id', 'id': ident})
        identities.add(ident)
        file = root / fixture['source']
        listed.add(file.resolve())
        data = file.read_bytes() if file.is_file() else None
        if data is None or sha(data) != fixture['sha256']:
            issues.append({'kind': 'fixture_missing_or_changed', 'id': ident})
        for key in ('parser_execution', 'build_execution', 'runtime_execution'):
            if fixture.get(key) != 'NOT_RUN':
                issues.append({'kind': 'unexpected_execution_claim', 'id': ident, 'field': key})
        if fixture.get('fixture_kind') not in ('complete_example', 'fragment', 'implementation_listing'):
            issues.append({'kind': 'unknown_fixture_kind', 'id': ident})
        for origin in fixture['origins']:
            source = root / origin['doc']
            key = (origin['doc'], origin['block'])
            if key in origins_seen:
                issues.append({'kind': 'duplicate_source_place', 'source': origin})
            origins_seen.add(key)
            if origin['doc'] not in cache:
                if source.is_file():
                    blocks, unclosed, _ = module.fenced_blocks(source, root)
                    cache[origin['doc']] = (sha(source.read_bytes()), {b['block']: b for b in blocks})
                    issues.extend({'kind': 'unclosed_lmx_fence', **entry} for entry in unclosed)
                else:
                    cache[origin['doc']] = (None, {})
            document_hash, blocks = cache[origin['doc']]
            block = blocks.get(origin['block'])
            errors = []
            if document_hash != origin['source_sha256']:
                errors.append('document_hash_changed')
            if block is None:
                errors.append('block_missing')
            else:
                if any(block[k] != origin[k] for k in ('line', 'open_line', 'close_line')):
                    errors.append('source_position_changed')
                if sha(block['data']) != origin['normalized_code_sha256']:
                    errors.append('source_code_hash_changed')
                if data != block['data']:
                    errors.append('mirror_content_differs')
            mapping = {'id': ident, 'source': fixture['source'], 'mirror_sha256': sha(data) if data is not None else None,
                       'fixture_kind': fixture['fixture_kind'], **origin, 'status': 'FAIL' if errors else 'PASS', 'errors': errors}
            mappings.append(mapping)
            if errors:
                issues.append(mapping)
    actual = {p.resolve() for p in (directory / 'src').glob('*') if p.is_file()}
    if actual != listed:
        issues.append({'kind': 'source_inventory_mismatch', 'unlisted': sorted(str(p.relative_to(root)) for p in actual-listed),
                       'missing': sorted(str(p.relative_to(root)) for p in listed-actual)})
    if len(fixtures) != manifest['distinct_fixtures'] or len(mappings) != manifest['source_places']:
        issues.append({'kind': 'summary_count_mismatch'})
    retired_count = 0
    if manifest.get('schema') == 'lmx-spec-revision-example-mirrors-v2':
        selection_path = root / manifest['source_selection']
        if not selection_path.is_file() or sha(selection_path.read_bytes()) != manifest['source_selection_sha256']:
            issues.append({'kind': 'source_selection_changed'})
        for doc, expected in manifest['input_hashes'].items():
            source = root / doc
            actual_hash = sha(source.read_bytes()) if source.is_file() else None
            if actual_hash != expected:
                issues.append({'kind': 'input_document_changed', 'doc': doc})
        snapshot = sha(json.dumps({'documents': manifest['input_hashes'],
                                  'selection': manifest['source_selection_sha256']},
                                 sort_keys=True, separators=(',', ':')).encode())
        if snapshot != manifest['input_snapshot_sha256']:
            issues.append({'kind': 'input_snapshot_digest_mismatch'})
        historical_ids = {}
        for entry in manifest['history_manifests']:
            path = root / entry['path']
            if not path.is_file() or sha(path.read_bytes()) != entry['sha256']:
                issues.append({'kind': 'historical_manifest_missing_or_changed', 'path': entry['path']})
                continue
            old = json.loads(path.read_text(encoding='utf-8'))
            for fixture in old['fixtures']:
                ident, digest = fixture['id'], fixture['sha256']
                if ident in historical_ids and historical_ids[ident] != digest:
                    issues.append({'kind': 'historical_identity_reused', 'id': ident})
                historical_ids[ident] = digest
        retired_path = directory / 'retired_manifest.json'
        if not retired_path.is_file():
            issues.append({'kind': 'retired_manifest_missing'})
        else:
            retired = json.loads(retired_path.read_text(encoding='utf-8'))
            retired_count = len(retired['fixtures'])
            retired_files = set()
            registered_hashes = {f['id']: f['sha256'] for f in fixtures}
            removed_path = directory / 'removed_sources.json'
            if removed_path.is_file():
                removed = json.loads(removed_path.read_text())['sources']
                for entry in removed:
                    ident = entry['id']
                    if ident in registered_hashes:
                        issues.append({'kind': 'removed_identity_active_again', 'id': ident})
                    registered_hashes[ident] = entry['sha256']
                    if not entry.get('source_git') or (root / entry['removed_source']).exists():
                        issues.append({'kind': 'removed_source_provenance', 'id': ident})
                if manifest.get('removed_fixtures', 0) != len(removed):
                    issues.append({'kind': 'removed_summary_count_mismatch'})
            for entry in retired['fixtures']:
                fixture = entry['fixture']
                ident = fixture['id']
                if ident in registered_hashes:
                    issues.append({'kind': 'duplicate_active_or_retired_id', 'id': ident})
                registered_hashes[ident] = fixture['sha256']
                path = root / fixture['source']
                retired_files.add(path.resolve())
                if not path.is_file() or sha(path.read_bytes()) != fixture['sha256']:
                    issues.append({'kind': 'retired_fixture_missing_or_changed', 'id': ident})
                if entry.get('provenance_status') != 'historical_not_current':
                    issues.append({'kind': 'retired_provenance_not_historical', 'id': ident})
            actual_retired = {p.resolve() for p in (directory / 'retired/src').glob('*') if p.is_file()}
            if actual_retired != retired_files:
                issues.append({'kind': 'retired_source_inventory_mismatch'})
            if retired_count != manifest['retired_fixtures']:
                issues.append({'kind': 'retired_summary_count_mismatch'})
            for ident, digest in historical_ids.items():
                if registered_hashes.get(ident) != digest:
                    issues.append({'kind': 'historical_identity_lost_or_reused', 'id': ident})
    return {'schema': 'lmx-spec-revision-sync-check-v1', 'status': 'FAIL' if issues else 'PASS',
            'manifest_sha256': sha(manifest_path.read_bytes()), 'source_read_only': True,
            'summary': {'fixtures': len(fixtures), 'source_places': len(mappings),
                        'fixture_kinds': dict(Counter(f['fixture_kind'] for f in fixtures)),
                        'retired_fixtures': retired_count, 'issues': len(issues)},
            'mappings': mappings, 'issues': issues,
            'parser_execution': 'NOT_RUN', 'build_execution': 'NOT_RUN', 'runtime_execution': 'NOT_RUN'}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    report = check(args.root.resolve())
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print(json.dumps({'status': report['status'], **report['summary'], 'issues': report['issues']}, ensure_ascii=False))
    return 0 if report['status'] == 'PASS' else 1


if __name__ == '__main__':
    raise SystemExit(main())
