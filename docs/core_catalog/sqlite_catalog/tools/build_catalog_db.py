#!/usr/bin/env python3
"""Index canonical generated LMX metadata; preserve all source bytes.

This reuses the catalogue's bounded NativeReader. It is NOT a general LMX
parser, compiler, runtime graph exporter, or proof that draft CODE executes.
"""
from __future__ import annotations
import argparse
import datetime
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import sys

from catalog_store import Snapshot, active_snapshot, connect, initialize, json_text, names, read_adapter_plan

def module(path, name):
    # Existing catalogue tools import their sibling modules.
    directory = str(Path(path).resolve().parent)
    if directory not in sys.path:
        sys.path.insert(0, directory)
    spec = importlib.util.spec_from_file_location(name, path)
    value = importlib.util.module_from_spec(spec)
    sys.modules[name] = value
    spec.loader.exec_module(value)
    return value

def source_files(root):
    return sorted(p for p in root.rglob('*')
                  if p.is_file() and p.suffix in ('.lmx', '.lm3', '.lm2'))

def role(path):
    if path.parts[:3] == ('bindings', 'source', 'catalog'):
        return 'canonical-api-metadata'
    if path.parts[:3] == ('bindings', 'source', 'plans'):
        return 'typed-adapter-plan'
    if path.parts[:2] == ('bindings', 'native'):
        return 'native-declaration-facts'
    first = path.parts[0]
    return {'bindings': 'draft-code', 'types': 'shared-type-model',
            'new_primitives': 'primitive-proposal'}.get(first, 'lmx-source')

def type_key(component, spelling):
    return hashlib.sha256((component + '\x00' + spelling).encode()).hexdigest()

def add_type(snapshot, seen, component, entry_id, role_name, ordinal, spelling):
    if spelling is None:
        return
    key = type_key(component, spelling)
    if key not in seen:
        snapshot.insert('types', (key, component, spelling))
        seen.add(key)
    snapshot.insert('type_uses', (entry_id, role_name, ordinal, key))

def build(root, output, table='lmx_catalog', owner='core_catalog', only=None,
          include_plans=True, fail_after=None):
    root = Path(root).resolve()
    if not (root / 'bindings/source/catalog/schema.lmx').is_file():
        raise ValueError('catalog root must contain bindings/source/catalog/schema.lmx')
    builder = module(root / 'tools/build_c_catalog.py', 'lmx_canonical_catalog_reader')
    # Read models once; subsequent components are released after insertion.
    models = builder.Pool()
    for line in (root / 'bindings/source/catalog/schema.lmx').read_text(encoding='utf-8').splitlines():
        match = re.fullmatch(r'        @: m[0-9]+ (.*)', line)
        if match:
            models.rows.append(builder.NativeReader(match[1]).read())
    files = source_files(root)
    fingerprint = hashlib.sha256()
    digests = {}
    for path in files:
        relative = path.relative_to(root).as_posix()
        content = path.read_bytes()
        digest = hashlib.sha256(content).hexdigest()
        digests[relative] = digest
        fingerprint.update(relative.encode() + b'\x00' + digest.encode() + b'\n')
    source_digest = fingerprint.hexdigest()
    now = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='microseconds')
    snapshot_id = hashlib.sha256((source_digest + now + owner).encode()).hexdigest()
    coverage = {
        'scope': 'canonical generated C API metadata plus exact LMX source files',
        'source_bytes': 'complete', 'api_metadata_fields': 'complete',
        'source_code_ast': 'unavailable', 'runtime_graph': 'unavailable',
        'metadata_search_graph': 'partial: component/entry/parameter order only',
        'execution': 'NOT_RUN', 'reader': 'existing build_c_catalog.NativeReader',
        'component_filter': only, 'adapter_plans_requested': include_plans,
        'reader_sha256': hashlib.sha256((root/'tools/build_c_catalog.py').read_bytes()).hexdigest(),
        'importer_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    connection = connect(output)
    counts = {key: 0 for key in ('files','components','symbols','parameters','types',
                                 'type_uses','headers','adapter_plans','callable_adapter_plans',
                                 'adapter_parameters','abi_descriptors','facts')}
    try:
        initialize(connection, table)
        with Snapshot(connection, table, snapshot_id, owner, 'lmx-catalog-metadata',
                      coverage, source_digest, now) as snap:
            for path in files:
                relative = path.relative_to(root)
                content = path.read_bytes()
                if hashlib.sha256(content).hexdigest() != digests[relative.as_posix()]:
                    raise ValueError('source changed during import: ' + relative.as_posix())
                snap.file(relative.as_posix(), content, role(relative))
                counts['files'] += 1
            seen_types, known_entries = set(), set()
            component_paths = [p for p in sorted((root / 'bindings/source/catalog').glob('*.lmx'))
                               if p.name != 'schema.lmx']
            for path in component_paths:
                if only and path.stem != builder.ident(only):
                    continue
                component = builder.read_component(path, models)
                if only and component.cid != only:
                    raise ValueError('component identity mismatch')
                snap.insert('components', (component.cid, json_text(component.info)))
                snap.fact('component:' + component.cid, 'node', 'component:' + component.cid,
                          name_bytes=component.cid.encode(), type_lmx=b'ComponentMetadata',
                          evidence='decoded-generated-metadata')
                counts['components'] += 1
                for position, (entry_id, row) in enumerate(component.entries.items()):
                    entry, placement = component.decode_entry(entry_id, row)
                    known_entries.add(entry_id)
                    snap.insert('symbols', (entry_id, component.cid, entry['name'],
                        entry['classification'], entry.get('return_type'), entry.get('signature',''),
                        placement['package'], int(builder.is_callable(entry)), builder.status_of(entry),
                        json_text(entry), json_text(placement)))
                    counts['symbols'] += 1
                    snap.fact(entry_id, 'node', entry_id, name_bytes=entry['name'].encode(),
                              type_lmx=b'CDeclaration', evidence='decoded-generated-metadata')
                    snap.fact('member:' + entry_id, 'field', 'component:' + component.cid,
                              predicate='metadata-entry', object_key=entry_id, ordinal=position,
                              evidence='decoded-generated-metadata')
                    add_type(snap, seen_types, component.cid, entry_id, 'return', -1,
                             entry.get('return_type'))
                    for ordinal, parameter in enumerate(entry.get('parameters', [])):
                        snap.insert('parameters', (entry_id, ordinal, parameter.get('name',''),
                            parameter.get('c_type'), parameter.get('declaration'), json_text(parameter)))
                        counts['parameters'] += 1
                        parameter_key = entry_id + ':parameter:' + str(ordinal)
                        snap.fact(parameter_key, 'node', parameter_key,
                            name_bytes=parameter.get('name','').encode(), type_lmx=b'CParameter',
                            evidence='decoded-generated-metadata')
                        snap.fact('member:' + parameter_key, 'field', entry_id,
                            predicate='metadata-parameter', object_key=parameter_key, ordinal=ordinal,
                            evidence='decoded-generated-metadata')
                        add_type(snap, seen_types, component.cid, entry_id, 'parameter', ordinal,
                                 parameter.get('c_type'))
                    if fail_after is not None and counts['symbols'] >= fail_after:
                        raise RuntimeError('injected import failure')
            if counts['components'] == 0:
                raise ValueError('no matching components')
            for ordinal, header in enumerate(builder.read_source_coverage(root)):
                if only and header['component'] != only:
                    continue
                snap.insert('headers', (ordinal, header['component'], header['path'],
                                       header['sha256'], json_text(header)))
                counts['headers'] += 1
            adapter_builder = root / 'tools/build_adapter_drafts.py'
            if include_plans:
                if not adapter_builder.is_file():
                    raise ValueError('adapter plan reader missing; use --without-plans explicitly')
                plans = module(adapter_builder, 'lmx_adapter_plan_reader')
                seen_abi={}
                for plan in plans.iterate_adapter_plans(root):
                    entry_id = plan['id']
                    if entry_id not in known_entries:
                        if only:
                            continue
                        raise ValueError('adapter plan has no canonical symbol: ' + entry_id)
                    core={key:value for key,value in plan.items() if key not in ('parameters','return')}
                    snap.insert('adapter_plans', (entry_id, plan['status'], plan['c_gate'],
                        plan['binding_path'], json_text(core)))
                    counts['adapter_plans'] += 1
                    counts['callable_adapter_plans'] += int(plan['callable'])
                    descriptions = [('return', -1, plan['return'])]
                    descriptions += [('parameter', i, parameter)
                                     for i, parameter in enumerate(plan['parameters'])]
                    for kind, ordinal, descriptor in descriptions:
                        abi = descriptor['abi']
                        abi_json=json_text(abi)
                        abi_key=hashlib.sha256(abi_json.encode()).hexdigest()
                        if abi_key not in seen_abi:
                            old=connection.execute(f'SELECT descriptor_json FROM {snap.table["abi_descriptors"]} '
                                                   'WHERE descriptor_key=?',(abi_key,)).fetchone()
                            if old is None:
                                connection.execute(f'INSERT INTO {snap.table["abi_descriptors"]} VALUES(?,?)',
                                                   (abi_key,abi_json))
                            elif old[0]!=abi_json:
                                raise ValueError('ABI descriptor hash collision')
                            seen_abi[abi_key]=abi_json
                        elif seen_abi[abi_key]!=abi_json:
                            raise ValueError('ABI descriptor hash collision')
                        descriptor_core={key:value for key,value in descriptor.items() if key!='abi'}
                        snap.insert('adapter_parameters', (entry_id,kind,ordinal,
                            descriptor.get('c_type'),descriptor.get('lmx_type'),
                            abi.get('kind'),abi.get('abi_family'),descriptor.get('direction'),
                            abi_key,json_text(descriptor_core)))
                        counts['adapter_parameters'] += 1
                    if read_adapter_plan(connection,table,snapshot_id,entry_id)!=plan:
                        raise ValueError('adapter plan storage roundtrip mismatch: '+entry_id)
                counts['abi_descriptors']=len(seen_abi)
                expected = connection.execute(
                    f'SELECT count(*) FROM {snap.table["symbols"]} WHERE snapshot_id=?',
                    (snapshot_id,)).fetchone()[0]
                if counts['adapter_plans'] != expected:
                    raise ValueError(f'adapter plan coverage {counts["adapter_plans"]} != {expected}')
                expected_callable = connection.execute(
                    f'SELECT count(*) FROM {snap.table["symbols"]} WHERE snapshot_id=? AND callable=1',
                    (snapshot_id,)).fetchone()[0]
                if counts['callable_adapter_plans'] != expected_callable:
                    raise ValueError('callable adapter coverage mismatch')
            for key in ('types','type_uses','facts'):
                counts[key] = connection.execute(
                    f'SELECT count(*) FROM {snap.table[key]} WHERE snapshot_id=?',
                    (snapshot_id,)).fetchone()[0]
            # The source set must remain unchanged until publication.
            if [p.relative_to(root).as_posix() for p in source_files(root)] != list(digests):
                raise ValueError('source set changed during import')
            for relative, digest in digests.items():
                if hashlib.sha256((root / relative).read_bytes()).hexdigest() != digest:
                    raise ValueError('source changed before commit: ' + relative)
            if connection.execute('PRAGMA foreign_key_check').fetchall():
                raise ValueError('foreign key violation')
            snap.commit()
        integrity = connection.execute('PRAGMA integrity_check').fetchall()
        if integrity != [('ok',)]:
            raise ValueError('database integrity: ' + repr(integrity))
        return {'status': 'HOST_SQLITE_CATALOG_PASS', 'database': str(Path(output).resolve()),
                'table': table, 'snapshot_id': snapshot_id, 'source_digest': source_digest,
                'counts': counts, 'coverage': coverage, 'sqlite_version': sqlite3_version(connection),
                'integrity_check': 'ok', 'foreign_key_check': 'ok',
                'database_bytes': Path(output).stat().st_size,
                'adapter_plan_roundtrip': 'PASS_ALL_FIELDS' if include_plans else 'NOT_REQUESTED',
                'lmx_execution': 'NOT_RUN', 'native_c_bridge_execution': 'separate report'}
    finally:
        connection.close()

def sqlite3_version(connection):
    return connection.execute('SELECT sqlite_version()').fetchone()[0]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--catalog-root', type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument('--db', type=Path, required=True)
    parser.add_argument('--table', default='lmx_catalog')
    parser.add_argument('--owner', default='core_catalog')
    parser.add_argument('--component')
    parser.add_argument('--without-plans', action='store_true')
    parser.add_argument('--report', type=Path)
    args = parser.parse_args()
    result = build(args.catalog_root, args.db, args.table, args.owner, args.component,
                   not args.without_plans)
    text = json.dumps(result, ensure_ascii=False, indent=2) + '\n'
    if args.report:
        args.report.write_text(text, encoding='utf-8')
    print(text, end='')

if __name__ == '__main__':
    main()
