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

from build_adapter_drafts import binding_index
from check_lmx_sources import check as lexical_check
from call_syntax import format_actuals
from package_notation import package_code, package_path, package_type
from library_help_types import companion_header, observation_type
from native_type_table import load_table
from native_bindings import native_call_arguments
from lmx_declarations import inspection_line

STRINGS = re.compile(r'^\s*\[\]char: (\w+) := ("(?:[^"\\]|\\.)*")\s*$', re.M)


def normalized(value):
    return value.replace('\\\\', '\\')


def single_fields(line):
    """Read one generated DATA row, with a possible default on the final field."""
    line = inspection_line(line)
    match = re.fullmatch(r'( *)((?:const: )?[^ :]+): ([A-Za-z_]\w*(?: [A-Za-z_]\w*)+)( := .+)?', line)
    if not match or match[2] in {'return', 'throws', 'required', 'if'}:
        return [line]
    indent, typ, names, default = match.groups()
    fields = [indent + typ + ': ' + name for name in names.split()]
    fields[-1] += default or ''
    return fields


def expanded_lines(text):
    """Inspect the generated subset as ordered fields, keeping scope boundaries."""
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        i += 1
        head = re.fullmatch(r'( +)(?:const: )?[^ :]+:', line)
        if head:
            prefix = head[1] + '    '
            end = i
            while end < len(lines) and lines[end].startswith(prefix):
                end += 1
            children = [row[len(prefix):] for row in lines[i:end]]
            if children and all(re.fullmatch(r'[A-Za-z_]\w*(?: := .+)?', child) for child in children):
                for child in children:
                    yield line + ' ' + child
                i = end
                continue
        yield from single_fields(line)


def file_field(binding, key):
    """Look up a declaration relative to the package supplied by its file."""
    name, separator, field = binding[key].partition('\\')
    if not separator or name != Path(binding['adapter_file']).stem:
        raise ValueError('Adapter does not own ' + binding[key])
    return field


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
    for line in expanded_lines(block(text, path)):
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
    for line in expanded_lines(parent):
        if not line.startswith(prefix) or line.startswith(prefix + ' '):
            continue
        owned = line[len(prefix):]
        if owned.startswith('#'):
            continue
        if re.fullmatch(r'[^:]+:', owned):
            break
        match = re.fullmatch(r'((?:const: )?[^:]+): (.+)', owned)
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


def data_lines(text, root):
    """Keep exact declared values as well as TYPEs before the first child."""
    prefix = '    ' * len(root.split('\\'))
    result = []
    for line in expanded_lines(block(text, root)):
        if not line.startswith(prefix) or line.startswith(prefix + ' '):
            continue
        owned = line[len(prefix):]
        if not owned or owned.startswith('#') or owned == '---':
            continue
        if re.fullmatch(r'[^:]+:', owned):
            break
        result.append(owned)
    return result


def run(project):
    project = Path(project).resolve()
    core = project / 'docs/core_catalog'
    errors, inputs, bounded, cache, counts = [], {}, [], {}, Counter()
    native_index = binding_index(core)
    table = load_table(core / 'types/type_table.lmx')
    grouped_bindings = {**native_index['entries'], **native_index.get('unavailable', {})}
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
            require(spec['result_type'] == '[]uint8_t' and all(type(v) is int and 0 <= v <= 255 for v in values), scope, 'invalid byte oracle')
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
        elif kind in ('pointer_null', 'pointer_nonnull'):
            guards = [f'if: {actual} ' + ('!=' if kind == 'pointer_null' else '=') + ' 0']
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
        require(sorted(t['component'] for t in topics) == sorted(source_ids), 'coverage', 'help must cover current SOURCES exactly once')
        require(manifest['execution'] == 'NOT_RUN', 'manifest', 'execution status changed')
        require(native_index['format'] == 'lmx.native-bindings.v2', 'manifest', 'native binding index required')
        index_path = core / 'bindings/_help_index.lmx'
        index_text = read(index_path)
        require(direct_strings(index_text, 'C99LibraryHelpIndex').get('language') == manifest['language'], 'index', 'default language differs')
        index_entries = {}
        for name in re.findall(r'^        (item[0-9]+):$', index_text, re.M):
            record = direct_strings(index_text, 'C99LibraryHelpIndex\\Entries\\' + name)
            require(record['component'] not in index_entries, 'index', 'duplicate index component')
            index_entries[record['component']] = record
        require(set(index_entries) == set(source_ids), 'index', 'component coverage differs')
        help_paths = [index_path]
        for topic in topics:
            cid = topic['component']
            try:
                key = re.sub('[^A-Za-z0-9_]', '_', cid)
                root = 'C99Help_' + key
                selected = topic['selected_candidate']
                binding = grouped_bindings[selected['id']]
                available = selected['id'] in native_index['entries']
                require(selected['available'] == available, cid, 'native availability differs')
                require(selected['symbol'] == binding['symbol'] and selected['signature'] == binding['source_signature'], cid, 'selected C declaration differs')
                for stored_field, source_field in (('binding_path', 'body_path'), ('public_path', 'public_path'), ('c_gate', 'native_gate')):
                    require(selected[stored_field] == binding[source_field], cid, 'native route differs: ' + stored_field)
                native_result = binding['return'] or ('void' if available or selected['native_return_c'] == 'void' else 'unknown')
                formals = binding['data']
                require(selected['actual_data_header'] == {'formals': formals, 'required': [], 'return_type': native_result}, cid, 'stored DATA differs from native index')
                require(selected['native_return_lmx'] == selected['exposed_return_lmx'] == topic['result_type'] == native_result, cid, 'native result differs')
                provenance(selected['binding_source'], cid)
                provenance(selected['source'], cid, False)
                if available:
                    text_binding = read(core / binding['adapter_file'])
                    require(header(text_binding, file_field(binding, 'data_path')) == selected['actual_data_header'], cid, 'actual DATA differs from index')
                    invoke = block(text_binding, file_field(binding, 'body_path'))
                    operands = format_actuals(native_call_arguments(binding))
                    require(binding['native_gate'] + '(' + operands + ')' in invoke, cid, 'native body does not pass exact native operands')
                    require(binding['native_gate'].startswith('c.') and not binding['native_gate'].startswith('c.lmx_bridge_'), cid, 'body uses a bridge wrapper')
                    require(text_binding.splitlines()[selected['binding_source']['line'] - 1].strip() == binding['body_path'].rsplit('\\', 1)[-1] + ':', cid, 'provenance is not the first method declaration')
                    require(len(formals) == len(selected['arguments']), cid, 'native arity differs')
                    for declaration in binding['native_types']['declarations']:
                        path = file_field(binding, 'library_path') + '\\' + declaration['name']
                        actual = direct_strings(text_binding, path, strict=True)
                        require(all(actual.get(field) == declaration[field] for field in ('cType', 'cRole', 'binding')),
                                cid, 'companion local TYPE differs from its native declaration: ' + path)
                external = companion_header(binding, table=table)
                formals = [dict(field, type=package_type(field['type'])) for field in external['formals']]
                native_result = package_type(external['return_type'] or native_result)
                help_path = core / 'bindings' / (key + '.help.lm2')
                text = read(help_path)
                help_paths.append(help_path)
                fields = [(k, json.loads(v)) for k, v in STRINGS.findall('\n'.join(expanded_lines(text)))]
                root_fields = direct_strings(text, root)
                native_requirements = binding.get('native_build_requirements', [])
                require(selected.get('native_build_requirements', []) == native_requirements,
                        cid, 'native build profile differs from the binding index')
                for index, requirement in enumerate(native_requirements):
                    require((f'nativeBuild{index:02}', requirement) in fields,
                            cid, 'native build profile is missing from the example requirements')
                if topic.get('fixture_arguments'):
                    require([item['name'] for item in topic['fixture_arguments']] ==
                            [item['name'] for item in selected['arguments']],
                            cid, 'fixture argument names differ from the native DATA')
                require(root_fields.get('language') == manifest['language'] and root_fields.get('component') == cid, cid, 'help identity/language differs')
                require(not re.search(r'^\s*required:', text, re.M), cid, 'blanket required declaration')
                require(not any(word in text for word in ('@Bridge', 'CallRequest', 'CallResult', 'BridgeLower', 'prepared_binding_path')), cid, 'runtime help still depends on bridge protocol')
                require(not any(name in root_fields for name in ('catalogFile', 'plansFile', 'signaturesFile')), cid, 'runtime example links source censuses')
                counts['translated_brief_fields'] += audit_brief(text, root, topic, languages, manifest['language'])
                counts['brief_translations'] += len(languages) - 1
                require(root_fields.get('nativeFile') == 'native/' + key + '.lmx', cid, 'missing native declaration facts')
                require(root_fields.get('typeSettings') == '../types/type_table.lmx', cid, 'missing shared type settings')
                require(root_fields.get('methodGuide') == 'help/' + key + '.md#method-' + selected['id'], cid, 'missing per-method reference')
                require((core / binding['help_file']).is_file(), cid, 'per-method guide missing')
                for name, value in fields:
                    if name in ('file', 'adapterFile', 'nativeFile', 'typeSettings'):
                        target = (help_path.parent / value).resolve()
                        read(target)
                        if target.name.endswith('.help.sources.lmx'):
                            help_paths.append(target)
                require(index_entries.get(cid, {}).get('file') == help_path.name and index_entries.get(cid, {}).get('entry') == root, cid, 'index points to different help')
                require(index_entries.get(cid, {}).get('title') == topic['title'], cid, 'index title differs')
                for evidence in topic['evidence']:
                    provenance(evidence, cid)
                require(bool(topic['evidence']), cid, 'no independent behavior evidence')
                require(('status', 'NOT_RUN') in fields, cid, 'LMX execution must remain NOT_RUN')
                if not available:
                    require('            run:' not in text and '            check:' not in text, cid, 'unavailable operation has a fake executable example')
                    counts['unavailable'] += 1
                    counts['topics'] += 1
                    continue
                example_path, test_path = root + '\\Examples\\usage\\run', root + '\\Tests\\behavior\\check'
                example = block(text, example_path)
                check = '\n'.join(expanded_lines(block(text, test_path)))
                require(('entry', test_path) in fields and ('exampleEntry', example_path) in fields, cid, 'missing example/check links')
                forwarded = format_actuals(f['name'] for f in formals)
                require(package_path(selected['public_path']) + '(' + forwarded + ')' in example, cid, 'example does not forward its own native DATA to the adapter')
                require(example_path + '(' in check and 'return: 1' in check, cid, 'check does not invoke its example and return success')
                cases = topic.get('direct_cases', [])
                if not cases:
                    cases = [{'args_lmx': [f['name'] for f in formals], 'expected_lmx': topic.get('expected_lmx')}]
                require(all(len(c['args_lmx']) == len(formals) for c in cases), cid, 'scenario arity differs')
                require(check.count(example_path + '(') == len(cases), cid, 'scenario call count differs')
                direct = topic.get('direct_cases', [])
                defaults = topic.get('example_args_lmx', direct[0]['args_lmx']) if direct else []
                expected_header = [field['type'] + ': ' + field['name'] + (' := ' + package_code(defaults[i]) if direct else '')
                                   for i, field in enumerate(formals)]
                if native_result != 'void':
                    expected_header.append('return: ' + native_result)
                require(data_lines(text, root + '\\Examples\\usage') == expected_header,
                        cid, 'example DATA differs from the qualified native contract or scenario')
                fixture_expected = topic.get('fixture_expected')
                raw_observers = ([topic['observation']] if topic.get('needs_typed_oracle') else []) + topic.get('postconditions', [])
                observers = []
                for raw in raw_observers:
                    observation = dict(raw)
                    observation.setdefault('kind', topic['test_kind'] if raw is topic.get('observation') else 'equal')
                    if observation['kind'] in ('pointer_null', 'pointer_nonnull', 'fixture_equal'):
                        observation['kind'] = 'equal'
                    observation.setdefault('expected_lmx', topic.get('expected_lmx'))
                    if raw is topic.get('observation') and 'tolerance_lmx' in topic:
                        observation.setdefault('tolerance_lmx', topic['tolerance_lmx'])
                    token = ''.join(p[:1].upper() + p[1:] for p in re.findall('[A-Za-z0-9]+', observation['name']))
                    token = token if token and not token[0].isdigit() else 'Value' + token
                    formal, local = 'observe' + token, 'saved' + token
                    typ = observation['result_type']
                    require(typ == observation_type(typ, table=table), cid, 'observer result does not use the shared value type')
                    require(not typ.startswith('[]') or observation['kind'] == 'bytes', cid, 'array observer is not a byte check')
                    input_fields = [f['type'] + ': input' + str(i) for i, f in enumerate(formals)]
                    if native_result != 'void':
                        input_fields.append(native_result + ': nativeResult')
                    signatures = re.findall(r'^        Observe' + token + r' :: \((.*)\)$', text, re.M)
                    expected = input_fields + ['return: ' + typ]
                    require(len(signatures) == 1 and
                            [field for row in signatures[0].split('; ') for field in single_fields(row)] == expected,
                            cid, 'observer does not take exact native inputs/result')
                    require(f'copy(@({formal}\\throws))' in check, cid, 'observer exception contract missing')
                    require(0 <= check.find(local + ' := ' + formal) < check.find(example_path + '('), cid, 'observer reference not preserved before call')
                    observers.append((token, local, typ, observation))
                require(native_result != 'void' or bool(observers), cid, 'void operation has no output assertion')
                for i, case in enumerate(cases):
                    snapshots = []
                    for pos, (formal, value) in enumerate(zip(formals, case['args_lmx'])):
                        name = f'input{i:02}_{pos:02}'
                        saved = formal['type'] + ': ' + name + ' := ' + value
                        require(saved in check, cid, 'native input snapshot differs from scenario')
                        snapshots.append(name)
                    call = example_path + '(' + format_actuals(snapshots) + ')'
                    require(call in check, cid, 'check passes different arguments to example')
                    require(all(check.find(f['type'] + ': ' + saved + ' ') < check.find(call) for f, saved in zip(formals, snapshots)), cid, 'input snapshot occurs after native call')
                    actual = f'actual{i:02}'
                    if native_result != 'void':
                        require(native_result + ': ' + actual + ' := ' + call in check, cid, 'native result is wrapped or cast')
                        if not topic.get('needs_typed_oracle'):
                            spec = dict(topic, **case)
                            if fixture_expected:
                                spec['expected_lmx'] = 'wanted'
                            comparison(check, actual, spec, cid)
                    for token, local, typ, spec in observers:
                        actual_observed = 'observed' + str(i) + token
                        passed = list(snapshots)
                        if native_result != 'void':
                            passed.append(actual)
                        observation_call = typ + ': ' + actual_observed + ' := ' + local + '(' + format_actuals(passed) + ')'
                        require(observation_call in check and check.find(observation_call) > check.find(call), cid, 'observer does not inspect actual completed native call')
                        spec = dict(spec)
                        if fixture_expected and spec.get('expected_lmx') == fixture_expected['name']:
                            spec['expected_lmx'] = 'wanted'
                        comparison(check, actual_observed, spec, cid)
                counts['native'] += 1
                counts['topics'] += 1
            except (OSError, ValueError, KeyError, IndexError, TypeError) as exc:
                errors.append({'scope': cid, 'error': str(exc)})
        for path in dict.fromkeys(help_paths):
            result = lexical_check(path)
            result['file'] = path.relative_to(project).as_posix()
            bounded.append(result)
            require(not result['errors'] and not result['unsupported'], str(path.relative_to(project)), 'bounded lexical/layout check failed')
        require({p.name for p in (core / 'bindings').glob('*.help.lm2')} == {re.sub('[^A-Za-z0-9_]', '_', cid) + '.help.lm2' for cid in source_ids}, 'coverage', 'extra or missing component help')
        require(not list((core / 'bindings').glob('*.help.lmx')), 'coverage', 'obsolete help sources still exist beside their L2 replacements')
    except (OSError, ValueError, KeyError, TypeError) as exc:
        errors.append({'scope': 'manifest', 'error': str(exc)})
    return {'format': 'lmx.library-help-source-audit.v2', 'status': 'FAIL' if errors else 'PASS',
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
