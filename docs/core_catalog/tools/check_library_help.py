#!/usr/bin/env python3
"""Independently audit the generated library-help subset and its source links.

This is a bounded source/metadata audit, not P0, a semantic parser, an ABI
validator or an LMX execution test. Native fixtures and their observers are
requirements, not implementations proved by this checker.
"""
from __future__ import annotations
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re

from build_adapter_drafts import _read_component
from check_lmx_sources import check as lexical_check

PRIMITIVES = set('int unsigned long ulong llong ullong size_t i8 u8 i16 u16 i32 u32 i64 u64 float double short ushort char uchar bool _Bool ptrdiff_t'.split())
STRINGS = re.compile(r'^\s*\[\]char: (\w+) ("(?:[^"\\]|\\.)*")\s*$', re.M)


def normalized(value):
    return value.replace('\\\\', '\\')


def block(text, path):
    """Locate only generated, indentation-delimited named blocks."""
    lines = text.splitlines()
    for depth, name in enumerate(path.split('\\')):
        marker = '    ' * depth + name + ':'
        starts = [i for i, line in enumerate(lines) if line == marker]
        if len(starts) != 1:
            raise ValueError('missing or duplicate block ' + path)
        start = starts[0] + 1
        end = start
        while end < len(lines):
            line = lines[end]
            if not line.strip():
                break
            if not line.lstrip().startswith('#') and len(line) - len(line.lstrip()) <= depth * 4:
                break
            end += 1
        lines = lines[start:end]
    return '\n'.join(lines)


def header(text, root):
    parent = block(text, root)
    before, separator, _ = parent.partition('    invoke:')
    if not separator:
        raise ValueError('adapter has no invoke body: ' + root)
    formals, required, result = [], [], 'void'
    for line in before.splitlines():
        match = re.fullmatch(r'    ([^:]+): (.+)', line)
        if not match:
            if line.strip() and not line.lstrip().startswith('#'):
                raise ValueError('unsupported adapter header line: ' + line)
            continue
        typ, value = match.groups()
        if typ == 'return':
            result = value
        elif typ == 'required':
            required.extend(value.split())
        elif typ != 'throws':
            if not re.fullmatch(r'[A-Za-z_]\w*', value):
                raise ValueError('unsupported non-formal adapter header: ' + line)
            formals.append({'name': value, 'type': typ})
    return {'formals': formals, 'required': required, 'return_type': result}


def run(project):
    project = Path(project).resolve()
    core = project / 'docs/core_catalog'
    errors, inputs, bounded, cache, counts = [], {}, [], {}, Counter()
    def require(condition, scope, message):
        if not condition:
            errors.append({'scope': scope, 'error': message})
    def read(path):
        path = path.resolve()
        relative = path.relative_to(project).as_posix()
        if path not in cache:
            data = path.read_bytes()
            cache[path] = data.decode('utf-8')
            inputs[relative] = hashlib.sha256(data).hexdigest()
        return cache[path]
    def provenance(item, scope, hashed=True):
        path = project / item['path']
        contents = read(path)
        line = item['line']
        require(type(line) is int and 1 <= line <= len(contents.splitlines()), scope, 'source line outside file')
        if hashed:
            expected = item.get('sha256', '')
            require(bool(re.fullmatch('[0-9a-f]{64}', expected)), scope, 'missing finite SHA-256 provenance')
            require(inputs[path.resolve().relative_to(project).as_posix()] == expected, scope, 'source SHA-256 changed: ' + item['path'])
    def comparison(code, actual, spec, scope):
        kind = spec.get('kind', spec.get('test_kind', 'equal'))
        if kind == 'bytes':
            values = spec['expected_bytes']
            require(spec['result_type'] == '[]u8' and all(type(v) is int and 0 <= v <= 255 for v in values), scope, 'invalid byte oracle')
            guards = [f'if: length({actual}) != {len(values)}'] + [f'if: {actual}[{i}] != {v}' for i, v in enumerate(values)]
        elif kind == 'one_of':
            options = spec['expected_options_lmx']
            require(len(options) >= 2 and len(set(options)) == len(options), scope, 'invalid finite option oracle')
            guards = ['if: ' + ' && '.join(f'({actual} != ({value}))' for value in options)]
        elif kind == 'approx':
            value, tolerance = spec['expected_lmx'], spec['tolerance_lmx']
            guards = [f'if: {actual} < ({value}) - ({tolerance})', f'if: ({actual} <= ({value}) + ({tolerance})) = 0']
        elif kind == 'range':
            guards = [f'if: {actual} < ({spec["minimum_lmx"]})', f'if: ({actual} <= ({spec["maximum_lmx"]})) = 0']
        else:
            require(bool(spec.get('expected_lmx')), scope, 'missing concrete expected result')
            guards = [f'if: {actual} != ({spec.get("expected_lmx", "")})']
        positions = []
        for guard in guards:
            match = re.search(re.escape(guard) + r'\s*\n\s+return: 0\b', code)
            require(match is not None, scope, 'missing concrete rejection check: ' + guard)
            positions.append(match.start() if match else -1)
        if kind == 'bytes':
            require(positions == sorted(positions), scope, 'byte indexing precedes length check')
    try:
        manifest = json.loads(read(core / 'help/library_topics.json'))
        topics = manifest['topics']
        source_ids = [row['id'] for row in json.loads(read(project / 'third_party/lmx_c99_compact/SOURCES.json'))['components']]
        actual_ids = [topic['component'] for topic in topics]
        require(len(source_ids) == 181 and len(set(source_ids)) == 181, 'coverage', 'expected exactly 181 unique SOURCES components')
        require(sorted(actual_ids) == sorted(source_ids), 'coverage', 'help coverage differs from current SOURCES')
        require(manifest['language'] == 'en' and manifest['execution'] == 'NOT_RUN', 'manifest', 'language/execution status changed')
        index_path = core / 'bindings/_help_index.lmx'
        index_text = read(index_path)
        index_fields = [(k, json.loads(v)) for k, v in STRINGS.findall(index_text)]
        require(sorted(v for k, v in index_fields if k == 'component') == sorted(source_ids), 'index', 'index component coverage differs')
        index_entries = {}
        for name in re.findall(r'^        (item[0-9]+):$', index_text, re.M):
            record = {k: json.loads(v) for k, v in STRINGS.findall(block(index_text, 'C99LibraryHelpIndex\\Entries\\' + name))}
            require(record['component'] not in index_entries, 'index', 'duplicate index component')
            index_entries[record['component']] = record
        help_paths = [index_path]
        for topic in topics:
            cid = topic['component']
            try:
                key = re.sub('[^A-Za-z0-9_]', '_', cid)
                root = 'C99Help_' + key
                selected = topic['selected_candidate']
                direct = selected['adapter_mode'] == 'direct_scalar'
                paths = {name: core / directory / (key + suffix) for name, directory, suffix in (
                    ('binding', 'bindings', '.lm3'), ('catalog', 'catalog', '.lmx'),
                    ('plan', 'adapter_plans', '.lmx'), ('signatures', 'signatures/components', '.lmx'))}
                bodies = {name: read(path) for name, path in paths.items()}
                plans = [p for p in _read_component(paths['plan']) if p['id'] == topic['call_id']]
                require(len(plans) == 1, cid, 'selected call not unique in primary adapter plan')
                plan = plans[0]
                for field in ('component', 'id', 'symbol', 'signature', 'binding_path', 'adapter_mode', 'c_gate', 'availability'):
                    require(normalized(str(selected[field])) == normalized(str(plan[field])), cid, 'candidate differs from primary plan: ' + field)
                require(selected['source'] == plan['source'] and selected['native_return_c'] == plan['return']['c_type'], cid, 'selected C source/return differs from primary plan')
                require(plan['callable'] and not selected['excluded_reason'], cid, 'selected call unavailable')
                require(plan['profile'].get('native_gate_status') not in ('UNAVAILABLE', 'NOT_IMPLEMENTED') and plan['profile'].get('ffi_disposition') != 'unimplemented_declaration_contract', cid, 'unimplemented native gate')
                require(plan['availability'] not in ('declared_unimplemented', 'declared_without_implementation') and not plan['availability'].startswith(('outside_', 'not_built_', 'header_only_not_in_selected_')), cid, 'unavailable native source profile')
                for name in ('catalog', 'signatures'):
                    require(topic['call_id'] in bodies[name], cid, 'selected ID absent from ' + name)
                provenance(selected['binding_source'], cid)
                provenance(selected['source'], cid, False)
                require((project / selected['binding_source']['path']).resolve() == paths['binding'].resolve(), cid, 'binding source is not adjacent adapter')
                parent, entry = selected['binding_path'].split('\\')
                observed = header(bodies['binding'], parent)
                require(observed == selected['actual_data_header'], cid, 'actual adapter DATA header differs')
                require(bodies['binding'].splitlines()[selected['binding_source']['line'] - 1] == parent + ':', cid, 'binding provenance line is not selected parent')
                invoke = block(bodies['binding'], selected['binding_path'])
                require(entry == 'invoke', cid, 'unsupported adapter entry')
                native_type = normalized(plan['return']['lmx_type'])
                require(selected['native_return_lmx'] == native_type, cid, 'native result metadata differs')
                require(topic['result_type'] == (observed['return_type'] if direct else native_type), cid, 'help result differs from actual selected return contract')
                formals = observed['formals'][0 if direct else 1:]
                require(len(formals) == len(plan['parameters']) == len(selected['arguments']), cid, 'C/LMX arity mismatch')
                aliases = []
                for formal, param, stored in zip(formals, plan['parameters'], selected['arguments']):
                    require(stored['c_name'] == param['c_name'] and stored['name'] == formal['name'], cid, 'argument mapping differs from source')
                    aliases.append({formal['name'], param['c_name'], param['lmx_name']})
                fixture_names = [arg['name'] for arg in topic.get('fixture_arguments', [])]
                require(all(any(name in group for group in aliases) for name in fixture_names), cid, 'unknown fixture argument name')
                if not direct:
                    require(len(fixture_names) == len(aliases) and all(sum(name in group for name in fixture_names) == 1 for group in aliases), cid, 'prepared fixture does not cover C arguments exactly once')
                help_path = core / 'bindings' / (key + '.help.lmx')
                text = read(help_path)
                help_paths.append(help_path)
                fields = [(k, json.loads(v)) for k, v in STRINGS.findall(text)]
                require(('language', 'en') in fields and ('component', cid) in fields, cid, 'help identity/language differs')
                for field, location in (('adapterFile', key + '.lm3'), ('catalogFile', '../catalog/' + key + '.lmx'), ('plansFile', '../adapter_plans/' + key + '.lmx'), ('signaturesFile', '../signatures/components/' + key + '.lmx')):
                    require((field, location) in fields, cid, 'wrong adjacent companion link: ' + field)
                for name, value in fields:
                    if name in ('file', 'adapterFile', 'catalogFile', 'plansFile', 'signaturesFile'):
                        target = (help_path.parent / value).resolve()
                        read(target)
                        if target.name.endswith('.help.sources.lmx'):
                            help_paths.append(target)
                    if name in ('entry', 'exampleEntry') and value.startswith(root + '\\'):
                        block(text, value)
                example_path, test_path = root + '\\Examples\\usage\\run', root + '\\Tests\\behavior\\check'
                example, check = block(text, example_path), block(text, test_path)
                require(('entry', test_path) in fields and ('exampleEntry', example_path) in fields, cid, 'missing executable test/example links')
                require(('status', 'NOT_RUN') in fields, cid, 'LMX test execution status must stay NOT_RUN')
                require(index_entries.get(cid, {}).get('file') == help_path.name and index_entries.get(cid, {}).get('entry') == root, cid, 'wrong index link for component')
                require(example_path + '(' in check and 'return: 1' in check, cid, 'test does not invoke its real example and return success')
                require(bool(topic['evidence']), cid, 'no source evidence')
                for evidence in topic['evidence']:
                    provenance(evidence, cid)
                if direct:
                    require(selected['c_gate'] + '(' in invoke, cid, 'direct adapter body does not call selected native gate')
                    require(observed['return_type'] == selected['exposed_return_lmx'] and observed['return_type'] in PRIMITIVES, cid, 'direct result is not its actual scalar header type')
                    calls = re.findall(re.escape(selected['binding_path']) + r'\(([^\n]*)\)', example)
                    require(len(calls) == 1, cid, 'example does not call selected direct adapter once')
                    if calls:
                        require(re.findall(r'(\w+)\s*:=', calls[0]) == [f['name'] for f in formals], cid, 'direct actual names differ from binding DATA')
                    cases = topic.get('direct_cases') or [{'args_lmx': [], 'expected_lmx': topic['expected_lmx']}]
                    actual_calls = re.findall(re.escape(example_path) + r'\(([^\n]*)\)', check)
                    require(len(actual_calls) == len(cases), cid, 'direct test call count differs from scenarios')
                    for i, case in enumerate(cases):
                        require(len(case['args_lmx']) == len(formals), cid, 'direct literal arity mismatch')
                        if i < len(actual_calls):
                            require(re.findall(r'(\w+)\s*:=', actual_calls[i]) == [f['name'] for f in formals], cid, 'test actual names differ from binding DATA')
                            written = [part.strip() for part in actual_calls[i].split(';')] if actual_calls[i].strip() else []
                            expected_actuals = [f'{formal["name"]} := {value}' for formal, value in zip(formals, case['args_lmx'])]
                            require(written == expected_actuals, cid, 'direct test literals differ from source-grounded scenario')
                        comparison(check, f'actual{i:02}', dict(topic, **case), cid)
                else:
                    prepared_path = 'C99Calls_' + key + '\\' + topic['call_id']
                    prepared = block(bodies['binding'], prepared_path)
                    prepared_header = block(bodies['binding'], 'C99Calls_' + key).split('    capi_', 1)[0]
                    require(all(line in prepared_header for line in ('    @BridgeData\\CallRequest: request', '    required: request', '    return: @BridgeData\\CallResult')), cid, 'prepared DATA header differs from single-request contract')
                    require(selected['c_gate'] + '(' in prepared and prepared_path + '(request := activeRequest)' in example, cid, 'prepared example/native gate mismatch')
                    require('outcome\\ok != 1' in check, cid, 'prepared bridge failure is not checked')
                    if native_type not in ('void', '@BridgeAbi\\Pointer'):
                        require('outcome\\value = 0' in check, cid, 'nonvoid result payload has no null guard')
                    if not topic.get('needs_typed_oracle') and native_type != 'void':
                        require(native_type in PRIMITIVES and '\\(outcome\\value)' in check and 'outcome\\value = 0' in check, cid, 'missing typed scalar result/null guard')
                        expected = dict(topic, expected_lmx='wanted' if topic.get('fixture_expected') else topic.get('expected_lmx'))
                        comparison(check, 'actual', expected, cid)
                    elif native_type not in PRIMITIVES:
                        require('\\(outcome\\value)' not in check, cid, 'opaque/void result is dereferenced as a scalar')
                observers = ([topic['observation']] if topic.get('needs_typed_oracle') else []) + topic.get('postconditions', [])
                require(direct or native_type in PRIMITIVES or bool(observers), cid, 'opaque/void result has no concrete output observation')
                for raw_observation in observers:
                    observation = dict(raw_observation)
                    if raw_observation is topic.get('observation'):
                        observation.setdefault('kind', topic['test_kind'])
                        if 'tolerance_lmx' in topic:
                            observation.setdefault('tolerance_lmx', topic['tolerance_lmx'])
                    token = ''.join(p[:1].upper() + p[1:] for p in re.findall('[A-Za-z0-9]+', observation['name']))
                    token = token if token and not token[0].isdigit() else 'Value' + token
                    formal, local, actual = 'observe' + token, 'saved' + token, 'actual' + token
                    typ = observation['result_type']
                    require(typ in PRIMITIVES or typ == '[]u8', cid, 'observer has an opaque result type')
                    require(f'Observe{token} :: (@BridgeData\\CallResult: outcome; return: {typ})' in text, cid, 'observer signature missing')
                    require(f'copy(@{formal}\\throws)' in check and f'{typ}: {actual} {local}(outcome := outcome)' in check, cid, 'typed observer invocation/throws propagation missing')
                    require(0 <= check.find(local + ' ' + formal) < check.find(example_path + '('), cid, 'observer is not snapshotted before native call')
                    comparison(check, actual, observation, cid)
                counts['direct' if direct else 'prepared'] += 1
                counts['topics'] += 1
            except (OSError, ValueError, KeyError, IndexError, TypeError) as exc:
                errors.append({'scope': cid, 'error': str(exc)})
        for path in dict.fromkeys(help_paths):
            result = lexical_check(path)
            result['file'] = path.relative_to(project).as_posix()
            bounded.append(result)
            require(not result['errors'] and not result['unsupported'], str(path.relative_to(project)), 'bounded lexical/layout check failed')
        require({p.name for p in (core / 'bindings').glob('*.help.lmx')} == {re.sub('[^A-Za-z0-9_]', '_', cid) + '.help.lmx' for cid in source_ids}, 'coverage', 'extra or missing adjacent help files')
    except (OSError, ValueError, KeyError, TypeError) as exc:
        errors.append({'scope': 'manifest', 'error': str(exc)})
    return {'format': 'lmx.library-help-source-audit.v1', 'status': 'FAIL' if errors else 'PASS',
            'mode': 'BOUNDED_SOURCE_AUDIT_NOT_P0_NOT_RUNTIME', 'counts': dict(counts), 'errors': errors,
            'source_sha256': inputs, 'bounded_source_checks': bounded,
            'production_p0': 'NOT_RUN', 'production_translator': 'NOT_RUN', 'lmx_runtime': 'NOT_RUN',
            'limits': ['No general LMX parsing or semantic/type/ABI proof', 'No execution of fixtures or observation callbacks', 'No C source behavior proof from metadata alone']}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project-root', type=Path, default=Path(__file__).resolve().parents[3])
    parser.add_argument('--report', type=Path)
    args = parser.parse_args()
    report = run(args.project_root)
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({k: report[k] for k in ('status', 'counts', 'errors')}, ensure_ascii=False))
    return int(report['status'] != 'PASS')


if __name__ == '__main__':
    raise SystemExit(main())
