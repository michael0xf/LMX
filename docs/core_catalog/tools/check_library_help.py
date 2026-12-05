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

from build_adapter_drafts import _read_component, binding_index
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


def direct_strings(text, path, strict=False):
    """Read fields owned by this block, never fields in a nested translation."""
    prefix = '    ' * len(path.split('\\'))
    result = {}
    for line in block(text, path).splitlines():
        if not line.strip() or line.lstrip().startswith('#'):
            continue
        if not line.startswith(prefix) or line.startswith(prefix + ' '):
            if strict:
                raise ValueError('unexpected nested content in ' + path)
            continue
        match = STRINGS.fullmatch(line)
        if match:
            name, value = match.groups()
            if name in result:
                raise ValueError('duplicate string field ' + path + '\\' + name)
            result[name] = json.loads(value)
        elif strict:
            raise ValueError('unexpected field in ' + path + ': ' + line.strip())
    return result


def child_blocks(text, path, strict=False):
    prefix = '    ' * len(path.split('\\'))
    result = []
    for line in block(text, path).splitlines():
        if not line.startswith(prefix) or line.startswith(prefix + ' '):
            continue
        value = line[len(prefix):]
        if not value or value.startswith('#') or value == '---':
            continue
        if value.endswith(':') and not any(char.isspace() for char in value[:-1]):
            result.append(value[:-1])
        elif strict:
            raise ValueError('expected a language block in ' + path + ': ' + value)
    if len(result) != len(set(result)):
        raise ValueError('duplicate child block in ' + path)
    return result


def brief_languages(manifest):
    default = manifest['language']
    languages = manifest.get('brief_languages', [default])
    if not isinstance(languages, list) or not languages:
        raise ValueError('brief_languages must be a nonempty list')
    if any(not isinstance(tag, str) or not re.fullmatch(r'[A-Za-z]{2,8}(?:-[A-Za-z0-9]{1,8})*', tag)
           for tag in languages):
        raise ValueError('invalid Brief language tag')
    if len(set(tag.casefold() for tag in languages)) != len(languages) or default not in languages:
        raise ValueError('Brief languages must be unique and include the default language')
    return languages


def audit_brief(text, root, topic, languages, default):
    """Compare source and translated prose independently of the generator."""
    selected = topic['selected_candidate']
    original = {'title': topic['title'], 'summary': topic['brief'], 'operation': topic['operation'],
                'nativeSymbol': selected['symbol'], 'cDeclaration': selected['signature'],
                'nativeResult': selected['native_return_c'], 'resultModel': selected['native_return_lmx'],
                'adapterResult': selected['exposed_return_lmx'],
                'version': topic.get('version') or 'Recorded source snapshot',
                'license': topic.get('license') or 'See the retained license notices',
                'nativeAvailability': selected['availability']}
    original.update((f'upstreamNote{i:02}', note) for i, note in enumerate(topic.get('upstream_notes', [])))
    if topic.get('native_result_note'):
        original['resultNote'] = topic['native_result_note']
    if direct_strings(text, root + '\\Brief', strict=True) != original:
        raise ValueError('Brief differs from its original source fields')
    translations = topic.get('brief_translations', {})
    expected_languages = set(languages) - {default}
    if not isinstance(translations, dict) or set(translations) != expected_languages:
        raise ValueError('Brief translation language coverage differs from brief_languages')
    blocks = child_blocks(text, root)
    if not expected_languages:
        if 'BriefTranslations' in blocks:
            raise ValueError('unexpected BriefTranslations block')
        return 0
    if 'Brief' not in blocks or 'BriefTranslations' not in blocks or blocks.index('BriefTranslations') != blocks.index('Brief') + 1:
        raise ValueError('BriefTranslations must immediately follow Brief')
    root_lines = block(text, root).splitlines()
    following = root_lines[root_lines.index('    Brief:') + 1:]
    next_sibling = next((line for line in following
                         if line.startswith('    ') and not line.startswith('        ')
                         and line.strip() != '---' and not line.lstrip().startswith('#')), None)
    if next_sibling != '    BriefTranslations:':
        raise ValueError('a field separates Brief from BriefTranslations')
    path = root + '\\BriefTranslations'
    keys = child_blocks(text, path, strict=True)
    expected_keys = {('`' + tag + '`') if '-' in tag else tag for tag in expected_languages}
    if set(keys) != expected_keys:
        raise ValueError('generated Brief language blocks differ from the source')
    total = 0
    for language, translation in translations.items():
        required = {'title', 'brief', 'operation'}
        if topic.get('upstream_notes'):
            required.add('upstream_notes')
        if topic.get('native_result_note'):
            required.add('native_result_note')
        if not isinstance(translation, dict) or set(translation) != required:
            raise ValueError('incomplete or unexpected Brief translation fields: ' + language)
        translated = {'title': translation['title'], 'summary': translation['brief'], 'operation': translation['operation']}
        if 'upstream_notes' in required:
            notes = translation['upstream_notes']
            if not isinstance(notes, list) or len(notes) != len(topic['upstream_notes']):
                raise ValueError('Brief translation note count differs: ' + language)
            translated.update((f'upstreamNote{i:02}', note) for i, note in enumerate(notes))
        if 'native_result_note' in required:
            translated['resultNote'] = translation['native_result_note']
        if any(not isinstance(value, str) or not value.strip() for value in translated.values()):
            raise ValueError('empty or non-text Brief translation: ' + language)
        key = ('`' + language + '`') if '-' in language else language
        if direct_strings(text, path + '\\' + key, strict=True) != translated:
            raise ValueError('generated Brief translation differs from its source: ' + language)
        total += len(translated)
    return total


def header(text, root):
    parent = block(text, root)
    prefix = '    ' * len(root.split('\\'))
    formals, required, result = [], [], 'void'
    for line in parent.splitlines():
        if not line.startswith(prefix) or line.startswith(prefix + ' '):
            continue
        owned = line[len(prefix):]
        if re.fullmatch(r'[^:]+:', owned):
            break
        match = re.fullmatch(r'([^:]+): (.+)', owned)
        if not match:
            if owned.strip() and not owned.startswith('#') and owned != '---':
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
    grouped_bindings = binding_index(core)['entries']
    inputs['docs/core_catalog/bindings/index.json.gz'] = hashlib.sha256((core / 'bindings/index.json.gz').read_bytes()).hexdigest()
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
        languages = brief_languages(manifest)
        source_ids = [row['id'] for row in json.loads(read(project / 'third_party/lmx_c99_compact/SOURCES.json'))['components']]
        actual_ids = [topic['component'] for topic in topics]
        require(len(source_ids) == 181 and len(set(source_ids)) == 181, 'coverage', 'expected exactly 181 unique SOURCES components')
        require(sorted(actual_ids) == sorted(source_ids), 'coverage', 'help coverage differs from current SOURCES')
        require(manifest['execution'] == 'NOT_RUN', 'manifest', 'execution status changed')
        index_path = core / 'bindings/_help_index.lmx'
        index_text = read(index_path)
        require(direct_strings(index_text, 'C99LibraryHelpIndex').get('language') == manifest['language'], 'index', 'default language differs')
        index_fields = [(k, json.loads(v)) for k, v in STRINGS.findall(index_text)]
        require(sorted(v for k, v in index_fields if k == 'component') == sorted(source_ids), 'index', 'index component coverage differs')
        index_entries = {}
        for name in re.findall(r'^        (item[0-9]+):$', index_text, re.M):
            record = direct_strings(index_text, 'C99LibraryHelpIndex\\Entries\\' + name)
            require(record['component'] not in index_entries, 'index', 'duplicate index component')
            index_entries[record['component']] = record
        help_paths = [index_path]
        for topic in topics:
            cid = topic['component']
            try:
                key = re.sub('[^A-Za-z0-9_]', '_', cid)
                root = 'C99Help_' + key
                selected = topic['selected_candidate']
                binding = grouped_bindings[selected['id']]
                for selected_field, index_field in (('binding_path', 'body_path'), ('public_path', 'public_path'),
                                                     ('prepared_binding_path', 'prepared_binding_path')):
                    require(selected[selected_field] == binding[index_field], cid, 'help route differs from grouped adapter index: ' + selected_field)
                direct = selected['adapter_mode'] == 'direct_scalar'
                paths = {name: core / directory / (key + suffix) for name, directory, suffix in (
                    ('catalog', 'catalog', '.lmx'),
                    ('plan', 'adapter_plans', '.lmx'), ('signatures', 'signatures/components', '.lmx'))}
                paths['binding'] = project / selected['binding_source']['path']
                require(paths['binding'].suffix == '.lm2', cid, 'adapter is not an L2 source')
                bodies = {name: read(path) for name, path in paths.items()}
                plans = [p for p in _read_component(paths['plan']) if p['id'] == topic['call_id']]
                require(len(plans) == 1, cid, 'selected call not unique in primary adapter plan')
                plan = plans[0]
                for field in ('component', 'id', 'symbol', 'signature', 'binding_path', 'prepared_binding_path', 'adapter_mode', 'c_gate', 'availability'):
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
                parent, entry = selected['binding_path'].rsplit('\\', 1)
                observed = header(bodies['binding'], parent)
                require(observed == selected['actual_data_header'], cid, 'actual adapter DATA header differs')
                require(observed['formals'] == binding['data'] and not observed['required'], cid, 'grouped adapter DATA declarations differ')
                require(bodies['binding'].splitlines()[selected['binding_source']['line'] - 1].strip() == entry + ':', cid, 'binding provenance line is not selected body')
                invoke = block(bodies['binding'], selected['binding_path'])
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
                root_fields = direct_strings(text, root)
                fixture_fields = direct_strings(text, root + '\\Fixture')
                require(fixture_fields.get('adapter') == selected['public_path'] and
                        fixture_fields.get('call') == (selected['public_path'] if direct else selected['prepared_binding_path']),
                        cid, 'fixture does not expose its real public and call routes')
                require(not re.search(r'^\s*required:', text, re.M), cid, 'help adds a blanket required declaration')
                require(root_fields.get('language') == manifest['language'] and root_fields.get('component') == cid, cid, 'help identity/language differs')
                counts['translated_brief_fields'] += audit_brief(text, root, topic, languages, manifest['language'])
                counts['brief_translations'] += len(languages) - 1
                for field, location in (('adapterFile', paths['binding'].relative_to(core / 'bindings').as_posix()), ('catalogFile', '../catalog/' + key + '.lmx'), ('plansFile', '../adapter_plans/' + key + '.lmx'), ('signaturesFile', '../signatures/components/' + key + '.lmx')):
                    require(root_fields.get(field) == location, cid, 'wrong adjacent companion link: ' + field)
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
                require(index_entries.get(cid, {}).get('title') == topic['title'], cid, 'index title differs from default Brief')
                require(example_path + '(' in check and 'return: 1' in check, cid, 'test does not invoke its real example and return success')
                require(bool(topic['evidence']), cid, 'no source evidence')
                for evidence in topic['evidence']:
                    provenance(evidence, cid)
                if direct:
                    require(selected['c_gate'] + '(' in invoke, cid, 'direct adapter body does not call selected native gate')
                    require(observed['return_type'] == selected['exposed_return_lmx'] and observed['return_type'] in PRIMITIVES, cid, 'direct result is not its actual scalar header type')
                    calls = re.findall(re.escape(selected['public_path']) + r'\(([^\n]*)\)', example)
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
                    prepared_path = selected['prepared_binding_path']
                    prepared = block(bodies['binding'], prepared_path)
                    prepared_header = header(bodies['binding'], prepared_path.rsplit('\\', 1)[0])
                    require(prepared_header == {'formals': [{'name': 'request', 'type': '@BridgeData\\CallRequest'}], 'required': [], 'return_type': '@BridgeData\\CallResult'}, cid, 'prepared DATA header differs from single-request contract')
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
