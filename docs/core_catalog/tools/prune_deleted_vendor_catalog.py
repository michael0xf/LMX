#!/usr/bin/env python3
"""Remove catalogue declarations whose pinned vendor sources were removed.

This is a metadata migration, not a C/LMX parser or runtime acceptance test.
It preserves surviving declarations, typed plans and stable IDs, rewrites only
affected component projections, and updates the aggregate index/counts.

The 2026-11-30 migration can be reproduced with:
  python3 docs/core_catalog/tools/prune_deleted_vendor_catalog.py --project .
After SOURCES.json is finalized, run the same command with --finalize-manifest.
Optional --removed-manifest JSON and --removed-source PATH arguments extend the
explicit removal set. Missing files alone never authorize removal of an API.
"""
from __future__ import annotations

import argparse
from collections import Counter
import copy
import gzip
import hashlib
import json
from pathlib import Path
import re

import build_c_catalog as catalog
import build_adapter_drafts as adapters
from check_lmx_sources import check

PREFIX = 'third_party/lmx_c99_compact/'
REPORT = 'validation/vendor_pruning_catalog_20261130.json'
CONSISTENCY = 'validation/adapter_consistency_pruning_20261130.json'
DEFAULT_REMOVALS = (
    'vendor/hiredis/adapters/qt.h',
    'vendor/mongo_c_driver/src/kms-message/src/kms_b64.c',
)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def source_path(value):
    if not isinstance(value, str):
        return None
    return value.removeprefix(PREFIX)


def component_info(path):
    for line in path.read_text().splitlines():
        if line.startswith('    @: component '):
            return catalog.unpack(catalog.NativeReader(line[len('    @: component '):]).read())
    raise ValueError('Missing component metadata: ' + str(path))


def replace_info(path, info):
    text = path.read_text()
    replacement = '    @: component ' + catalog.native(catalog.pack(info))
    lines = text.splitlines(keepends=True)
    matches = [i for i, line in enumerate(lines) if line.startswith('    @: component ')]
    if len(matches) != 1:
        raise ValueError('Ambiguous component metadata: ' + str(path))
    lines[matches[0]] = replacement + '\n'
    path.write_text(''.join(lines))
    if component_info(path) != info:
        raise ValueError('Component metadata did not roundtrip')


def component_counts(component):
    entries = [component.decode_entry(eid, row)[0] for eid, row in component.entries.items()]
    return {'entries': len(entries), 'callables': sum(catalog.is_callable(e) for e in entries),
            'direct_scalar': sum(catalog.is_callable(e) and catalog.direct_scalar(e) for e in entries),
            'counts': dict(Counter(e['classification'] for e in entries))}


def plan_counts(plans):
    return {'entries': len(plans), 'callable': sum(p['callable'] for p in plans),
            'typed_facades': sum(p['adapter_mode'] == 'typed_prepared_gate' for p in plans),
            'parameter_declarations': sum(len(p['parameters']) for p in plans)}


def update_reference(path, before, after):
    text = path.read_text()
    old = f"Записей: **{before['entries']}**; кандидатов вызова: **{before['callables']}**; scalar prototypes: **{before['direct_scalar']}**."
    new = f"Записей: **{after['entries']}**; кандидатов вызова: **{after['callables']}**; scalar prototypes: **{after['direct_scalar']}**."
    if old not in text:
        raise ValueError('Unexpected component reference counts: ' + str(path))
    text = text.replace(old, new, 1)
    for name, count in before['counts'].items():
        text = text.replace(f'| {name} | {count} |', f"| {name} | {after['counts'].get(name, 0)} |")
    text = text.replace(f"все **{before['entries']}** записи", f"все **{after['entries']}** записи")
    text = text.replace(f"Для **{before['callables']}** кандидатов", f"Для **{after['callables']}** кандидатов")
    note = '\n## Очистка состава 2026-11-30\n\nПять записей адаптера Qt на C++ исключены вместе с его исходным заголовком. Сохранившиеся C API, их сигнатуры, идентификаторы и типизированные планы не изменены. Текущий состав и точные проверки приведены в [отчёте очистки](../validation/vendor_pruning_catalog_20261130.json).\n'
    if '## Очистка состава 2026-11-30' not in text:
        text += note
    path.write_text(text)


def generated_sizes(root):
    result = {name: sum(p.stat().st_size for p in (root / name).rglob('*') if p.is_file())
              for name in ('bindings/source/catalog', 'bindings', 'reference', 'c_shims', 'bindings/source/plans')}
    result['catalog_index.json.gz'] = (root / 'catalog_index.json.gz').stat().st_size
    return result


PROFILE_NOTES = {
    'graphics:sokol': '''
## Условия профиля сборки 2026-11-30

При `LMX_HEADLESS=OFF` renderer API требует выбранного backend и его SDK.
При `LMX_HEADLESS=ON` цели `LMX::sokol`, `LMX::sokol_glcore`,
`LMX::sokol_gles3`, `LMX::sokol_vulkan` отсутствуют. Остаётся
`LMX::sokol_headers`; наличие заголовков не предоставляет реализации renderer.
Черновик вызова renderer допускается только при наличии соответствующей
нативной цели в выбранном профиле.

Точные условия сохранены в `component.profile_availability` первичного
LMX-каталога и в `catalog_summary.json`. Индекс сохраняет описания исходного
API, а не обещание доступности каждой операции в любом профиле.
''',
    'platform_extra:sdl3': '''
## Условия профиля сборки 2026-11-30

При `LMX_HEADLESS=OFF` действует выбранный нативный video-профиль.
При `LMX_HEADLESS=ON` сохраняются audio, events, threads и CPU surfaces;
подсистемы video, render, GPU, camera, dialog и tray отключены. Операция,
которой нужна отключённая подсистема, в этом профиле недоступна. Один только
экспорт общего C-символа или наличие его объявления не подтверждает
доступность соответствующей операции.

Точные условия и ограничения сохранены в `component.profile_availability`,
`component.selected_profile` и `component.availability_notes` первичного
LMX-каталога, а также в `catalog_summary.json`. Полный census C-заголовков
сохраняется; допуск конкретного вызова требует выбранной подсистемы и backend.
''',
}


def finalize_manifest(project, root):
    report_file = root / REPORT
    receipt = json.loads(report_file.read_text())
    manifest_file = project / PREFIX / 'SOURCES.json'
    manifest = json.loads(manifest_file.read_text())
    manifest_hash = digest(manifest_file)
    by_id = {c['id']: c for c in manifest['components']}
    synced = []
    profile_checks = []
    profile_outputs = set()
    fields_by_component = {
        'databases:hiredis': ('embedded_notices', 'selected_profile_note'),
        'databases:mongo_c_driver': ('embedded_notices', 'selected_profile_note'),
        'graphics:sokol': ('profile_availability',),
        'platform_extra:sdl3': ('profile_availability', 'selected_profile', 'availability_notes'),
    }
    for cid, fields in fields_by_component.items():
        path = root / 'bindings/source/catalog' / (catalog.ident(cid) + '.lmx')
        info = component_info(path)
        source = by_id[cid]
        payload = lambda: ''.join(line for line in path.read_text().splitlines(keepends=True)
                                  if not line.startswith('    @: component '))
        old_payload = payload()
        for key in fields:
            if key in source and info.get(key) != source[key]:
                info[key] = copy.deepcopy(source[key]); synced.append({'component': cid, 'field': key})
        if info != component_info(path):
            replace_info(path, info)
        if payload() != old_payload:
            raise ValueError('Profile metadata update changed API tables: ' + cid)
        if cid in PROFILE_NOTES:
            profile_outputs.add(path.relative_to(root).as_posix())
            reference = root / 'reference' / (catalog.ident(cid) + '.md')
            text = reference.read_text().split('\n## Условия профиля сборки 2026-11-30\n', 1)[0]
            reference.write_text(text.rstrip() + '\n' + PROFILE_NOTES[cid])
            profile_outputs.add(reference.relative_to(root).as_posix())
            result = check(path)
            result['file'] = 'docs/core_catalog/' + path.relative_to(root).as_posix()
            if result['errors'] or result['unsupported']:
                raise ValueError('Invalid profile metadata LMX: ' + cid)
            profile_checks.append({'component': cid, 'metadata_matches_manifest': all(info.get(k) == source.get(k) for k in fields),
                                   'api_tables_preserved': True, 'api_payload_sha256': hashlib.sha256(old_payload.encode()).hexdigest(),
                                   'static_check': result})
    adapters.generate_bindings_only(root)
    allowed.update(p.relative_to(root).as_posix() for p in (root / 'bindings').glob('*.lm2'))
    allowed.update({'bindings/index.json.gz', 'bindings/defaults.lmx', 'bindings/verification/generation.json'})
    schema = root / 'bindings/source/catalog/schema.lmx'
    text = schema.read_text()
    text, count = re.subn(r'^    \[\]char: sourceManifestSha256 .*$',
                         '    []char: sourceManifestSha256 ' + catalog.q(manifest_hash), text, count=1, flags=re.M)
    if count != 1:
        raise ValueError('Missing source manifest receipt')
    schema.write_text(text)
    previous_sync = receipt.get('final_component_metadata_sync', [])
    receipt.update(source_manifest_sha256=manifest_hash, source_manifest_status='FINALIZED',
                   final_component_metadata_sync=list({(r['component'], r['field']): r for r in previous_sync + synced}.values()),
                   profile_condition_checks=profile_checks)
    newly_changed = profile_outputs - set(receipt['output_sha256'])
    receipt['preserved_component_files'] -= len(newly_changed)
    for name in profile_outputs:
        receipt['output_sha256'][name] = digest(root / name)
    receipt['output_sha256'] = {name: digest(root / name) for name in receipt['output_sha256']}
    receipt['output_sha256']['bindings/source/catalog/schema.lmx'] = digest(schema)
    receipt['output_sha256']['bindings/source/catalog/databases_mongo_c_driver.lmx'] = digest(root / 'bindings/source/catalog/databases_mongo_c_driver.lmx')
    summary_file = root / 'catalog_summary.json'
    summary = json.loads(summary_file.read_text())
    summary['source_manifest_sha256'] = manifest_hash
    summary['build_profiles'] = copy.deepcopy(manifest['build_profiles'])
    for row in summary['components']:
        for key in fields_by_component.get(row['component'], ()):
            if key in by_id[row['component']]:
                row[key] = copy.deepcopy(by_id[row['component']][key])
    summary['generated_bytes'] = generated_sizes(root)
    summary_file.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + '\n')
    receipt['output_sha256']['catalog_summary.json'] = digest(summary_file)
    receipt.setdefault('migration_generator_inputs', copy.deepcopy(receipt['generator_inputs']))
    receipt['generator_inputs'] = {p.name: digest(p) for p in (Path(__file__).resolve(), Path(catalog.__file__), Path(adapters.__file__))}
    report_file.write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + '\n')
    return {'status': 'MANIFEST_FINALIZED', 'source_manifest_sha256': manifest_hash, 'component_fields_synced': synced}


def migrate(project, root, removed, manifest_receipts):
    for path in removed:
        if (project / PREFIX / path).exists():
            raise ValueError('Explicitly removed source still exists: ' + path)
    snapshot = {p.relative_to(root).as_posix(): digest(p)
                for name, suffix in (('bindings/source/catalog', '.lmx'), ('bindings', '.lm3'), ('bindings/source/plans', '.lmx'), ('reference', '.md'))
                for p in (root / name).glob('*' + suffix)}
    summary_file = root / 'catalog_summary.json'
    summary = json.loads(summary_file.read_text())
    old_summary = copy.deepcopy(summary)
    removed_entries, changes, changed_components, metadata_changes, old_plans, new_plans = [], [], {}, [], [], []
    allowed = {'bindings/source/catalog/schema.lmx'}
    for path in sorted((root / 'bindings/source/catalog').glob('*.lmx')):
        if path.name == 'schema.lmx':
            continue
        text = path.read_text()
        if not any(s in text for s in removed):
            continue
        info = component_info(path); before_info = copy.deepcopy(info)
        for key in ('headers', 'embedded_notices', 'licenses_notices'):
            if key in info:
                info[key] = [s for s in info[key] if source_path(s) not in removed]
                if info[key] != before_info[key]:
                    metadata_changes.append({'component': info['id'], 'field': key,
                                             'removed': [s for s in before_info[key] if s not in info[key]]})
        components, models = catalog.read_catalog(root, info['id'])
        component = components[0]
        decoded = [component.decode_entry(eid, row) for eid, row in component.entries.items()]
        dropped = []
        for entry, placement in decoded:
            declarations = entry.get('declarations', [])
            flags = [source_path(d.get('source', {}).get('path')) in removed for d in declarations]
            primary_removed = source_path(entry.get('source', {}).get('path')) in removed
            if (any(flags) and not all(flags)) or (flags and primary_removed != all(flags)):
                raise ValueError('Mixed retained/removed declaration variants require review: ' + entry['id'])
            if primary_removed:
                dropped.append(entry)
        if not dropped:
            if info != before_info:
                replace_info(path, info)
                allowed.add(path.relative_to(root).as_posix())
            continue
        drop_ids = {e['id'] for e in dropped}
        plan_path = root / 'bindings/source/plans' / (component.ci + '.lmx')
        before_plans = list(adapters._read_component(plan_path))
        if [p['id'] for p in before_plans] != list(component.entries):
            raise ValueError('Original typed plans differ from the canonical entry list')
        surviving = [(entry, placement) for entry, placement in decoded if entry['id'] not in drop_ids]
        kept_plans = [p for p in before_plans if p['id'] not in drop_ids]
        models_before = copy.deepcopy(models.rows)
        models.lookup = {catalog.frozen(row): i for i, row in enumerate(models.rows)}
        rebuilt = catalog.Component(info, models)
        for entry, placement in surviving:
            rebuilt.add_entry(entry, placement)
        if models.rows != models_before:
            raise ValueError('Removal unexpectedly introduced a metadata model')
        before, after = component_counts(component), component_counts(rebuilt)
        catalog.write(path, rebuilt.text())
        reloaded = catalog.read_catalog(root, component.cid)[0][0]
        if [reloaded.decode_entry(eid, row) for eid, row in reloaded.entries.items()] != surviving:
            raise ValueError('Surviving declarations/placements changed')
        catalog.write(plan_path, adapters.encode_component(rebuilt, kept_plans))
        if list(adapters._read_component(plan_path)) != kept_plans:
            raise ValueError('Surviving typed plans changed')
        reference = root / 'reference' / (component.ci + '.md')
        update_reference(reference, before, after)
        allowed.update(p.relative_to(root).as_posix() for p in (path, plan_path, reference))
        removed_entries.extend({'id': e['id'], 'symbol': e['name'], 'component': e['component'], 'source': e['source'],
                                'classification': e['classification'], 'callable': catalog.is_callable(e)} for e in dropped)
        changes.append({'component': component.cid, 'before': before, 'after': after,
                        'surviving_entries_and_placements': 'UNCHANGED', 'surviving_typed_plans': 'UNCHANGED'})
        changed_components[component.cid] = {'component': rebuilt, 'before': before, 'after': after,
                                             'surviving': surviving, 'removed_ids': drop_ids}
        old_plans += before_plans; new_plans += kept_plans
    if not changes and not metadata_changes:
        return {'status': 'NO_PENDING_CATALOGUE_REFERENCES', 'removed_sources_checked': len(removed)}
    schema = root / 'bindings/source/catalog/schema.lmx'
    coverage = catalog.read_source_coverage(root)
    retained_coverage = [h for h in coverage if source_path(h['path']) not in removed]
    text = schema.read_text().split('\nC99SourceCoverage:\n', 1)[0]
    if '[]char: pruningRevision ' not in text:
        text = text.replace('    Models:\n', '    []char: pruningRevision ' + catalog.q(REPORT) + '\n    Models:\n', 1)
    catalog.write(schema, text + catalog.source_coverage_text({'source_root': PREFIX.rstrip('/'), 'header_coverage': retained_coverage}))
    if catalog.read_source_coverage(root) != retained_coverage:
        raise ValueError('Header coverage did not roundtrip')

    index_file = root / 'catalog_index.json.gz'
    index = json.loads(gzip.decompress(index_file.read_bytes()))
    expected_cols = ['id', 'symbol', 'component', 'package', 'status', 'catalogLine', 'publicationPath']
    if index['columns'] != expected_cols:
        raise ValueError('Unknown index schema')
    drop_ids = {e['id'] for e in removed_entries}
    old_index_rows = index['rows']
    removed_rows = [r for r in old_index_rows if r[0] in drop_ids]
    if len(removed_rows) != len(drop_ids):
        raise ValueError('Removed entry/index correspondence differs')
    # If deleting one overload changes an alias collision, a broader projection
    # migration is required; the current five Qt names have no such collisions.
    for removed_row in removed_rows:
        if any(r[0] not in drop_ids and r[1] == removed_row[1] and r[3] == removed_row[3] for r in old_index_rows):
            raise ValueError('Publication collision must be recomputed explicitly')
    if any(r['id'] in drop_ids for rows in summary.get('collisions', {}).values() for r in rows):
        raise ValueError('Removal intersects publication exception identities')
    lines = {}
    for change in changed_components.values():
        file = root / 'bindings/source/catalog' / (change['component'].ci + '.lmx')
        for number, line in enumerate(file.read_text().splitlines(), 1):
            match = re.match(r'        @: (capi_[A-Za-z0-9_]+) ', line)
            if match:
                lines[match[1]] = number
    index['rows'] = []
    for row in old_index_rows:
        if row[0] in drop_ids:
            continue
        row = list(row)
        if row[0] in lines:
            row[5] = lines[row[0]]
        index['rows'].append(row)
    index_file.write_bytes(gzip.compress(json.dumps(index, ensure_ascii=False, separators=(',', ':')).encode(), compresslevel=9, mtime=0))
    index_meta = root / 'catalog_index.json'
    meta = json.loads(index_meta.read_text()); meta['entries'] = len(index['rows'])
    index_meta.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + '\n')

    for row in summary['components']:
        change = changed_components.get(row['component'])
        if not change:
            continue
        if any(row[k] != change['before'][k] for k in ('entries', 'callables', 'direct_scalar', 'counts')):
            raise ValueError('Old component summary does not match its canonical entries')
        row.update(change['after'])
    summary['entries'] = sum(c['entries'] for c in summary['components'])
    summary['callable_candidates'] = sum(c['callables'] for c in summary['components'])
    summary['direct_scalar_prototypes'] = sum(c['direct_scalar'] for c in summary['components'])
    totals = Counter()
    for c in summary['components']:
        totals.update(c['counts'])
    summary['classification_counts'] = dict(totals)
    for row in removed_rows:
        summary['package_counts'][row[3]]['entries'] -= 1
        summary['package_counts'][row[3]]['callables'] -= int(next(e['callable'] for e in removed_entries if e['id'] == row[0]))
    for key, old in plan_counts(old_plans).items():
        summary['typed_adapter_drafts'][key] += plan_counts(new_plans)[key] - old
    summary['typed_adapter_drafts']['previous_report'] = summary['typed_adapter_drafts']['report']
    summary['typed_adapter_drafts']['report'] = REPORT
    summary['previous_binding_source_revision'] = summary['binding_source_revision']
    summary['binding_source_revision'] = {'mode': 'pruned-deleted-vendor-sources', 'report': REPORT,
        'surviving_declarations_and_plans': 'UNCHANGED', 'runtime': 'NOT_RUN'}
    summary['previous_incremental_consistency_report'] = summary.get('incremental_consistency_report')
    summary['incremental_consistency_report'] = CONSISTENCY
    summary['header_surfaces'] = len(retained_coverage)
    summary['pruning_revision'] = REPORT
    summary['metadata_roundtrip'] = 'BASE_RETAINED_INCREMENTAL_NNABLA_AND_VENDOR_PRUNING_ROUNDTRIP_PASS'
    summary['generated_bytes'] = generated_sizes(root)
    if summary['entries'] != len(index['rows']):
        raise ValueError('Catalogue summary/index totals differ')
    summary_file.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + '\n')
    packages_file = root / 'PACKAGES.ru.md'
    text = packages_file.read_text()
    for name, new in summary['package_counts'].items():
        old = old_summary['package_counts'][name]
        if old != new:
            before = f"| `{name}` | {old['callables']} | {old['entries']} |"
            after = f"| `{name}` | {new['callables']} | {new['entries']} |"
            if before not in text:
                raise ValueError('Missing package count row: ' + name)
            text = text.replace(before, after, 1)
    for cid, change in changed_components.items():
        label = f"[{cid}](reference/{catalog.ident(cid)}.md)"
        before = f"| {label} | {change['before']['callables']} | {change['before']['entries']} |"
        after = f"| {label} | {change['after']['callables']} | {change['after']['entries']} |"
        if before not in text:
            raise ValueError('Missing component count row: ' + cid)
        text = text.replace(before, after, 1)
    packages_file.write_text(text)
    preserved = {name: sha for name, sha in snapshot.items() if name not in allowed}
    differences = [name for name, sha in preserved.items() if digest(root / name) != sha]
    if differences:
        raise ValueError('Unrelated component files changed: ' + repr(differences))
    checks = []
    for name in sorted(allowed):
        path = root / name
        if path.suffix in ('.lmx', '.lm3'):
            result = check(path)
            result['file'] = 'docs/core_catalog/' + name
            checks.append(result)
    if any(r['errors'] or r['unsupported'] for r in checks):
        raise ValueError('Bounded LMX source checks failed')
    output_names = allowed | {'catalog_index.json.gz', 'catalog_index.json', 'catalog_summary.json', 'PACKAGES.ru.md'}
    receipt = {'schema_version': 1, 'status': 'TARGETED_ROUNDTRIP_PASS', 'scope': 'Removal of catalogue facts tied to explicitly removed vendor sources',
        'removed_sources_checked': sorted(removed), 'removal_manifest_receipts': manifest_receipts,
        'source_manifest_status': 'PENDING_FINALIZATION', 'source_manifest_sha256_at_migration': digest(project / PREFIX / 'SOURCES.json'),
        'changes': changes, 'metadata_changes': metadata_changes, 'removed_entries': removed_entries,
        'removed_header_surfaces': [h for h in coverage if h not in retained_coverage],
        'components': len(summary['components']), 'entries_before': old_summary['entries'], 'entries_after': summary['entries'],
        'callables_before': old_summary['callable_candidates'], 'callables_after': summary['callable_candidates'],
        'header_surfaces_before': len(coverage), 'header_surfaces_after': len(retained_coverage),
        'preserved_component_files': len(preserved), 'unrelated_component_changes': differences,
        'static_checks': checks, 'output_sha256': {name: digest(root / name) for name in sorted(output_names)},
        'generator_inputs': {p.name: digest(p) for p in (Path(__file__).resolve(), Path(catalog.__file__), Path(adapters.__file__))},
        'historical_receipts': {'scope': 'Earlier validation reports retain their original snapshot/counts; this receipt and adapter_consistency_pruning_20261130.json describe current metadata',
                                'prior_typed_adapter_report': old_summary['typed_adapter_drafts']['report'],
                                'prior_binding_source_revision': old_summary['binding_source_revision']},
        'sqlite_catalog_copies': 'No SQLite database or database archive exists inside docs/core_catalog; its SQLite prototype reads the current canonical LMX catalogue',
        'runtime': 'NOT_RUN', 'native_abi_coverage': 'NOT_PROVED_BY_METADATA'}
    (root / REPORT).write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + '\n')
    return {k: receipt[k] for k in ('status', 'components', 'entries_before', 'entries_after', 'callables_before', 'callables_after', 'preserved_component_files')}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project', type=Path, default=Path(__file__).resolve().parents[3])
    parser.add_argument('--removed-manifest', type=Path, action='append', default=[])
    parser.add_argument('--removed-source', action='append', default=[])
    parser.add_argument('--finalize-manifest', action='store_true')
    args = parser.parse_args()
    project = args.project.resolve(); root = project / 'docs/core_catalog'
    if args.finalize_manifest:
        result = finalize_manifest(project, root)
    else:
        removed = set(DEFAULT_REMOVALS) | set(args.removed_source)
        receipts = []
        for path in args.removed_manifest:
            rows = json.loads(path.read_text())
            removed.update(x['path'] for x in rows)
            receipts.append({'name': path.name, 'sha256': digest(path), 'paths': len(rows)})
        result = migrate(project, root, removed, receipts)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
