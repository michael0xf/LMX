#!/usr/bin/env python3
"""Build source-grounded multilingual LMX help, examples and behavioral checks.

This generator does not execute LMX, create native resources, infer an ABI, or
turn historical C test results into LMX execution evidence.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import sys

MAX_HELP_BYTES = 48 * 1024
REVISION = '2026-12-05'
PRIMITIVES = {'int', 'unsigned', 'long', 'ulong', 'llong', 'ullong', 'size_t',
              'i8', 'u8', 'i16', 'u16', 'i32', 'u32', 'i64', 'u64',
              'float', 'double', 'short', 'ushort', 'char', 'uchar', 'bool', '_Bool', 'ptrdiff_t'}
LANGUAGE_TAG = re.compile(r'[A-Za-z]{2,8}(?:-[A-Za-z0-9]{1,8})*')
BRIEF_TEXT_FIELDS = (('title', 'title'), ('summary', 'brief'), ('operation', 'operation'))


def quote(value):
    return json.dumps(str(value), ensure_ascii=False)


def language_key(language):
    """A language tag is an LMX key; tags with '-' need an exact identifier."""
    if not isinstance(language, str) or not LANGUAGE_TAG.fullmatch(language):
        raise ValueError(f'Invalid help language tag: {language!r}')
    return '`' + language + '`' if '-' in language else language


def translated_brief_fields(topic, language):
    """Validate a complete translation of the human-readable Brief fields."""
    translation = topic['brief_translations'][language]
    expected = {source for _, source in BRIEF_TEXT_FIELDS}
    if topic.get('upstream_notes'):
        expected.add('upstream_notes')
    if topic.get('native_result_note'):
        expected.add('native_result_note')
    scope = f'{topic["component"]}: {language}'
    if not isinstance(translation, dict) or set(translation) != expected:
        raise ValueError(f'Brief translation fields differ from the source: {scope}')
    fields = [(name, translation[source]) for name, source in BRIEF_TEXT_FIELDS]
    if 'upstream_notes' in expected:
        notes = translation['upstream_notes']
        if not isinstance(notes, list) or len(notes) != len(topic['upstream_notes']):
            raise ValueError(f'Brief translation note count differs from the source: {scope}')
        fields.extend((f'upstreamNote{index:02}', note) for index, note in enumerate(notes))
    if 'native_result_note' in expected:
        fields.append(('resultNote', translation['native_result_note']))
    if any(not isinstance(value, str) or not value.strip() for _, value in fields):
        raise ValueError(f'Brief translation contains empty or non-text fields: {scope}')
    return fields


def validate_brief_languages(document):
    default = document['language']
    languages = document.get('brief_languages', [default])
    if not isinstance(languages, list) or not languages:
        raise ValueError('brief_languages must be a nonempty list of language tags')
    for language in languages:
        language_key(language)
    if len({language.casefold() for language in languages}) != len(languages) or default not in languages:
        raise ValueError('brief_languages must be unique and include the default language')
    expected = set(languages) - {default}
    for topic in document['topics']:
        translations = topic.get('brief_translations', {})
        if not isinstance(translations, dict) or set(translations) != expected:
            raise ValueError(f'Brief language coverage differs from brief_languages: {topic["component"]}')
        for language in translations:
            translated_brief_fields(topic, language)


def slug(value):
    return re.sub(r'[^A-Za-z0-9_]', '_', value)


def symbol_name(value):
    parts = re.findall(r'[A-Za-z0-9]+', value)
    name = ''.join(part[:1].upper() + part[1:] for part in parts)
    return name if name and not name[0].isdigit() else 'Value' + name


def sha(data):
    return hashlib.sha256(data).hexdigest()


def primitive(typ):
    return typ in PRIMITIVES


def lines_text(lines):
    return '\n'.join(lines) + '\n'


def text_field(lines, level, name, value):
    lines.append('    ' * level + '[]char: ' + name + ' ' + quote(value))


def relative(project_path):
    return Path(os.path.relpath(project_path, 'docs/core_catalog/bindings')).as_posix()


def comparison(lines, level, actual, expectation):
    prefix = '    ' * level
    kind = expectation.get('kind', 'equal')
    expected = expectation.get('expected_lmx', '')
    if kind == 'bytes':
        values = expectation['expected_bytes']
        lines.extend([prefix + f'if: length({actual}) != {len(values)}',
                      prefix + '    return: 0'])
        for index, value in enumerate(values):
            if not isinstance(value, int) or not 0 <= value <= 255:
                raise ValueError('Byte expectations must be integer values from 0 through 255')
            lines.extend([prefix + f'if: {actual}[{index}] != {value}',
                          prefix + '    return: 0'])
    elif kind == 'one_of':
        options = expectation['expected_options_lmx']
        if not options:
            raise ValueError('An accepted-value check needs at least one value')
        condition = ' && '.join(f'({actual} != ({value}))' for value in options)
        lines.extend([prefix + f'if: {condition}', prefix + '    return: 0'])
    elif kind == 'approx':
        tolerance = expectation['tolerance_lmx']
        lines.extend([prefix + f'if: {actual} < ({expected}) - ({tolerance})',
                      prefix + '    return: 0',
                      prefix + f'if: ({actual} <= ({expected}) + ({tolerance})) = 0',
                      prefix + '    return: 0'])
    elif kind == 'range':
        lines.extend([prefix + f'if: {actual} < ({expectation["minimum_lmx"]})',
                      prefix + '    return: 0',
                      prefix + f'if: ({actual} <= ({expectation["maximum_lmx"]})) = 0',
                      prefix + '    return: 0'])
    else:
        if not expected:
            raise ValueError('A behavioral check needs an explicit expected result')
        lines.extend([prefix + f'if: {actual} != ({expected})', prefix + '    return: 0'])


def call_expression(path, formals, values):
    if len(formals) != len(values):
        raise ValueError(f'Argument count mismatch for {path}: {len(values)} vs {len(formals)}')
    actuals = '; '.join(f'{formal["name"]} := {value}' for formal, value in zip(formals, values))
    return path + '(' + actuals + ')'


def observations(topic):
    """Ordinary LMX observation callbacks are explicit fixture dependencies."""
    result = []
    if topic.get('needs_typed_oracle'):
        entry = dict(topic['observation'])
        entry['kind'] = entry.get('kind', topic.get('test_kind', 'equal'))
        if entry['kind'] in ('pointer_null', 'pointer_nonnull', 'fixture_equal'):
            entry['kind'] = 'equal'
        if 'expected_lmx' not in entry:
            entry['expected_lmx'] = topic['expected_lmx']
        if 'tolerance_lmx' in topic:
            entry.setdefault('tolerance_lmx', topic['tolerance_lmx'])
        result.append(entry)
    for postcondition in topic.get('postconditions', []):
        entry = dict(postcondition)
        entry.setdefault('kind', 'equal')
        result.append(entry)
    for entry in result:
        if not primitive(entry['result_type']) and not (entry.get('kind') == 'bytes' and entry['result_type'] == '[]u8'):
            raise ValueError(f'Observation must have an explicit scalar result: {topic["component"]}: {entry}')
        entry['token'] = symbol_name(entry['name'])
        entry['formal'] = 'observe' + entry['token']
        entry['local'] = 'saved' + entry['token']
    tokens = [entry['token'] for entry in result]
    if len(tokens) != len(set(tokens)):
        raise ValueError(f'Duplicate observation names in {topic["component"]}')
    return result


def source_section(topic):
    lines = ['    Sources:']
    for index, evidence in enumerate(topic['evidence']):
        lines.append(f'        local{index:03}:')
        text_field(lines, 3, 'file', relative(evidence['path']))
        lines.append(f'            int: line {evidence["line"]}')
        text_field(lines, 3, 'role', 'Source of this example and its expected behavior; not the LMX test entry.')
        text_field(lines, 3, 'note', evidence['note'])
        text_field(lines, 3, 'sha256', evidence['sha256'])
    for index, reference in enumerate(topic.get('upstream', [])):
        lines.append(f'        upstream{index:03}:')
        text_field(lines, 3, 'url', reference['url'])
        text_field(lines, 3, 'review', reference.get('review', 'Recorded source URL; not independently retrieved for this topic.'))
    return lines


def help_source(topic, language='en'):
    component = topic['component']
    key = slug(component)
    root = 'C99Help_' + key
    selected = topic['selected_candidate']
    mode = selected['adapter_mode']
    direct = mode == 'direct_scalar'
    observer_entries = observations(topic)
    if direct and observer_entries:
        raise ValueError(f'Direct scalar examples cannot use CallResult observers: {component}')
    formals = selected['actual_data_header']['formals'] if direct else []
    test_kind = topic['test_kind']
    fixture_expected = topic.get('fixture_expected')
    if test_kind == 'fixture_equal' and not fixture_expected:
        raise ValueError(f'Missing independent fixture expectation: {component}')
    examples_path = root + '\\Examples\\usage\\run'
    test_path = root + '\\Tests\\behavior\\check'
    lines = ['# LMX help DATA with adjacent Brief translations, examples and test bodies.',
             '# Production P0, translator and LMX runtime: NOT_RUN.', root + ':',
             '    int: formatVersion 1']
    for name, value in [('language', language), ('component', component), ('revision', REVISION),
                        ('adapterFile', relative(selected['binding_source']['path'])),
                        ('catalogFile', '../catalog/' + key + '.lmx'),
                        ('plansFile', '../adapter_plans/' + key + '.lmx'),
                        ('signaturesFile', '../signatures/components/' + key + '.lmx')]:
        text_field(lines, 1, name, value)
    lines.append('    Brief:')
    for name, value in [('title', topic['title']), ('summary', topic['brief']),
                        ('operation', topic['operation']), ('nativeSymbol', selected['symbol']),
                        ('cDeclaration', selected['signature']), ('nativeResult', selected['native_return_c']),
                        ('resultModel', selected['native_return_lmx']), ('adapterResult', selected['exposed_return_lmx']),
                        ('version', topic.get('version') or 'Recorded source snapshot'),
                        ('license', topic.get('license') or 'See the retained license notices'),
                        ('nativeAvailability', selected['availability'])]:
        text_field(lines, 2, name, value)
    for index, note in enumerate(topic.get('upstream_notes', [])):
        text_field(lines, 2, f'upstreamNote{index:02}', note)
    if topic.get('native_result_note'):
        text_field(lines, 2, 'resultNote', topic['native_result_note'])
    if topic.get('brief_translations'):
        lines.extend(['    ---', '    BriefTranslations:'])
        for tag in sorted(topic['brief_translations'], key=str.casefold):
            lines.append('        ' + language_key(tag) + ':')
            for name, value in translated_brief_fields(topic, tag):
                text_field(lines, 3, name, value)
    lines.append('    ---')
    lines.append('    Requirements:')
    text_field(lines, 2, 'load', 'Load the selected catalog, common BridgeData/BridgeAbi types and the package adapter named by adapterFile under its admitted native build profile.')
    if not direct:
        text_field(lines, 2, 'request', 'Pass a complete, admitted CallRequest for the exact entry below. Arguments, native types, owners, storage and callback lifetimes must match this fixture.')
        text_field(lines, 2, 'bridge', 'BridgeLower and the selected C gate require runtime integration. Supply an admitted request with the stated native profile, values and owners; this help does not invent a native pointer.')
    for index, note in enumerate(topic.get('prerequisites', [])):
        text_field(lines, 2, f'condition{index:02}', note)
    if observer_entries:
        text_field(lines, 2, 'observations', 'Observation arguments are ordinary typed LMX callables supplied by the admitted fixture. They read the real returned value or published output; the assertions themselves are implemented below in LMX.')
        text_field(lines, 2, 'observationScope', 'Do not cast opaque NativeValue storage, equate wrapper identity with native value, or fabricate observations. Keep each observer DATA owner and output resource alive through this synchronous check.')
    lines.append('    ---')
    lines.append('    Fixture:')
    text_field(lines, 2, 'entry', selected['id'])
    text_field(lines, 2, 'adapter', selected['public_path'])
    text_field(lines, 2, 'call', selected['public_path'] if direct else selected['prepared_binding_path'])
    text_field(lines, 2, 'state', 'Use fresh or explicitly reset native fixture state for each independent check. DATA reuse applies within the active call chain; an independent activation is fresh, but a native resource can outlive it.')
    if not topic.get('fixture_arguments'):
        text_field(lines, 2, 'arguments', 'No external argument fixture is needed for the shown literal calls.' if direct else 'This selected C operation has no ordinary C arguments; the admitted request/context is still required.')
    for index, argument in enumerate(topic.get('fixture_arguments', [])):
        lines.append(f'        argument{index:02}:')
        text_field(lines, 3, 'name', argument['name'])
        text_field(lines, 3, 'meaning', argument['meaning'])
        if 'value_lmx' in argument:
            text_field(lines, 3, 'valueNotation', argument['value_lmx'])
    lines.append('    ---')
    if observer_entries:
        lines.append('    Contracts:')
        for item in observer_entries:
            lines.append(f'        Observe{item["token"]} :: (@BridgeData\\CallResult: outcome; return: {item["result_type"]})')
        lines.append('    ---')
    lines.extend(['    Examples:', '        usage:'])
    if direct:
        cases = topic.get('direct_cases', [])
        if not cases:
            if formals:
                raise ValueError(f'Direct example with inputs needs literal cases: {component}')
            cases = [{'args_lmx': [], 'expected_lmx': topic['expected_lmx']}]
        example_args = topic.get('example_args_lmx', cases[0]['args_lmx'])
        if len(example_args) != len(formals):
            raise ValueError(f'Example default argument count mismatch: {component}')
        for formal, default in zip(formals, example_args):
            lines.append(f'            {formal["type"]}: {formal["name"]} {default}')
        lines.append(f'            return: {selected["exposed_return_lmx"]}')
        lines.append('            run:')
        lines.append('                return: ' + call_expression(selected['public_path'], formals, [x['name'] for x in formals]))
    else:
        lines.extend(['            @BridgeData\\CallRequest: request',
                      '            return: @BridgeData\\CallResult', '            run:',
                      '                throws: BridgeLowerError',
                      '                @BridgeData\\CallRequest: activeRequest request',
                      f'                return: {selected["prepared_binding_path"]}(request := activeRequest)'])
    lines.extend(['    ---', '    Tests:'])
    text_field(lines, 2, 'file', key + '.help.lmx')
    text_field(lines, 2, 'entry', test_path)
    text_field(lines, 2, 'exampleEntry', examples_path)
    text_field(lines, 2, 'status', 'NOT_RUN')
    text_field(lines, 2, 'result', '1 means that the concrete assertions passed; 0 means mismatch. Unexpected exceptions propagate.')
    text_field(lines, 2, 'oracle', topic.get('oracle_description') or topic['operation'])
    if fixture_expected:
        text_field(lines, 2, 'expectedFixture', fixture_expected['meaning'])
    for item in observer_entries:
        lines.append('        observation' + item['token'] + ':')
        text_field(lines, 3, 'argument', item['formal'])
        text_field(lines, 3, 'meaning', item['meaning'])
        text_field(lines, 3, 'resultType', item['result_type'])
        expected_description = str(item['expected_bytes']) if item.get('kind') == 'bytes' else item.get('expected_lmx', 'See the explicit range in check.')
        text_field(lines, 3, 'expected', expected_description)
    lines.append('        behavior:')
    if not direct:
        lines.append('            @BridgeData\\CallRequest: request')
    if fixture_expected:
        lines.append(f'            {fixture_expected["type"]}: {fixture_expected["name"]}')
    for item in observer_entries:
        lines.append(f'            @{root}\\Contracts\\Observe{item["token"]}: {item["formal"]}')
    lines.extend(['            return: int', '            check:'])
    if not direct or observer_entries:
        throws = ['BridgeLowerError'] if not direct else []
        throws += [f'copy(@{x["formal"]}\\throws)' for x in observer_entries]
        lines.append('                throws: ' + ' '.join(throws))
    if fixture_expected:
        lines.append(f'                {fixture_expected["type"]}: wanted {fixture_expected["name"]}')
        if fixture_expected.get('minimum_lmx') is not None:
            lines.extend([f'                if: wanted < ({fixture_expected["minimum_lmx"]})', '                    return: 0'])
    for item in observer_entries:
        lines.append(f'                @{root}\\Contracts\\Observe{item["token"]}: {item["local"]} {item["formal"]}')
    if direct:
        for index, case in enumerate(cases):
            actual = f'actual{index:02}'
            lines.append(f'                {selected["exposed_return_lmx"]}: {actual} ' + call_expression(examples_path, formals, case['args_lmx']))
            expectation = {'kind': case.get('test_kind', topic['test_kind']),
                           'expected_lmx': case.get('expected_lmx', topic.get('expected_lmx'))}
            for key_ in ('tolerance_lmx', 'minimum_lmx', 'maximum_lmx', 'expected_options_lmx'):
                if key_ in case or key_ in topic:
                    expectation[key_] = case.get(key_, topic.get(key_))
            comparison(lines, 4, actual, expectation)
    else:
        lines.extend(['                @BridgeData\\CallRequest: activeRequest request',
                      f'                @BridgeData\\CallResult: outcome {examples_path}(request := activeRequest)',
                      '                if: outcome = 0', '                    return: 0',
                      '                if: outcome\\ok != 1', '                    return: 0'])
        if topic['result_type'] not in ('void', '@BridgeAbi\\Pointer'):
            lines.extend(['                if: outcome\\value = 0', '                    return: 0'])
        if not topic.get('needs_typed_oracle') and topic['result_type'] != 'void':
            if not primitive(topic['result_type']):
                raise ValueError(f'Opaque result requires a typed observer: {component}')
            lines.append(f'                {topic["result_type"]}: actual \\(outcome\\value)')
            expectation = {'kind': topic['test_kind'], 'expected_lmx': 'wanted' if fixture_expected else topic.get('expected_lmx')}
            if expectation['kind'] == 'fixture_equal':
                expectation['kind'] = 'equal'
            for key_ in ('tolerance_lmx', 'minimum_lmx', 'maximum_lmx', 'expected_options_lmx'):
                if key_ in topic:
                    expectation[key_] = topic[key_]
            comparison(lines, 4, 'actual', expectation)
        if topic.get('needs_typed_oracle') and not observer_entries:
            raise ValueError(f'Missing observation for {component}')
    for item in observer_entries:
        actual = 'actual' + item['token']
        lines.append(f'                {item["result_type"]}: {actual} {item["local"]}(outcome := outcome)')
        expectation = dict(item)
        if fixture_expected and expectation.get('expected_lmx') == fixture_expected['name']:
            expectation['expected_lmx'] = 'wanted'
        comparison(lines, 4, actual, expectation)
    if not direct and topic['result_type'] == 'void' and not observer_entries:
        raise ValueError(f'Void operation needs concrete output assertions: {component}')
    lines.append('                return: 1')
    lines.append('    ---')
    lines.extend(source_section(topic))
    text = lines_text(lines)
    outputs = {key + '.help.lmx': text}
    if len(text.encode('utf-8')) > MAX_HELP_BYTES:
        source_root = 'C99HelpSources_' + key
        section = source_section(topic)
        source_text = lines_text([source_root + ':'] + [line[4:] for line in section[1:]])
        body = lines[:lines.index('    Sources:')]
        body.append('    SourcesLink:')
        text_field(body, 2, 'file', key + '.help.sources.lmx')
        text_field(body, 2, 'entry', source_root)
        outputs[key + '.help.lmx'] = lines_text(body)
        outputs[key + '.help.sources.lmx'] = source_text
        if len(outputs[key + '.help.lmx'].encode()) > MAX_HELP_BYTES:
            raise ValueError(f'Executable help body exceeds the documented limit: {component}')
    return outputs


def index_source(topics, language='en'):
    lines = ['# LMX library help index; load topic source as ordinary graph data.',
             'C99LibraryHelpIndex:', '    int: formatVersion 1', '    []char: language ' + quote(language),
             f'    int: libraries {len(topics)}', '    Entries:']
    for index, topic in enumerate(topics):
        lines.append(f'        item{index:03}:')
        text_field(lines, 3, 'component', topic['component'])
        text_field(lines, 3, 'title', topic['title'])
        text_field(lines, 3, 'file', slug(topic['component']) + '.help.lmx')
        text_field(lines, 3, 'entry', 'C99Help_' + slug(topic['component']))
    return lines_text(lines)


def refresh_binding_sources(catalog_root):
    """Refresh derived adapter locations after reviewing regenerated source."""
    from build_adapter_drafts import binding_index
    from check_library_help import block, header

    input_path = catalog_root / 'help/library_topics.json'
    document = json.loads(input_path.read_text(encoding='utf-8'))
    entries = binding_index(catalog_root)['entries']
    project = catalog_root.parents[1]
    sources = {}
    changed = []
    for topic in document['topics']:
        selected = topic['selected_candidate']
        entry = entries[selected['id']]
        for selected_field, entry_field in (('component', 'component'), ('adapter_mode', 'mode'),
                                            ('binding_path', 'body_path'), ('public_path', 'public_path'),
                                            ('alias_path', 'alias_path'),
                                            ('prepared_binding_path', 'prepared_binding_path')):
            if selected[selected_field] != entry[entry_field]:
                raise ValueError(f'Adapter route changed; review help scenario: {topic["component"]}: {selected_field}')
        path = 'docs/core_catalog/' + entry['adapter_file']
        if path not in sources:
            data = (project / path).read_bytes()
            sources[path] = (data.decode('utf-8'), sha(data))
        text, digest = sources[path]
        if header(text, entry['data_path']) != selected['actual_data_header']:
            raise ValueError(f'Adapter DATA changed; review help scenario: {topic["component"]}')
        block(text, entry['body_path'])
        if text.splitlines()[entry['body_line'] - 1].strip() != entry['body_path'].rsplit('\\', 1)[-1] + ':':
            raise ValueError(f'Grouped index does not locate the adapter body: {topic["component"]}')
        stored = selected['binding_source']
        if stored['path'] != path:
            raise ValueError(f'Adapter file changed; review help scenario: {topic["component"]}')
        location = {'path': path, 'line': entry['body_line'], 'sha256': digest}
        changed_topic = stored != location
        for evidence in topic['evidence']:
            if evidence['path'].startswith('docs/core_catalog/bindings/'):
                if evidence['path'] != path or evidence['line'] != stored['line']:
                    raise ValueError(f'Adapter evidence has a different target; review help scenario: {topic["component"]}')
                changed_topic |= evidence['line'] != location['line'] or evidence['sha256'] != digest
                evidence.update(line=location['line'], sha256=digest)
        if changed_topic:
            selected['binding_source'] = location
            changed.append(topic['component'])
    if changed:
        input_path.write_text(json.dumps(document, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    return changed


def expected_files(catalog_root):
    input_path = catalog_root / 'help/library_topics.json'
    document = json.loads(input_path.read_text(encoding='utf-8'))
    validate_brief_languages(document)
    topics = document['topics']
    project = catalog_root.parents[1]
    sources = json.loads((project / 'third_party/lmx_c99_compact/SOURCES.json').read_text())
    expected_components = sorted(c['id'] for c in sources['components'])
    actual_components = sorted(c['component'] for c in topics)
    if actual_components != expected_components or len(actual_components) != len(set(actual_components)):
        raise ValueError('Help must cover every current source component exactly once')
    outputs = {}
    for topic in sorted(topics, key=lambda row: row['component']):
        for evidence in topic['evidence']:
            path = project / evidence['path']
            if not path.is_file() or sha(path.read_bytes()) != evidence['sha256']:
                raise ValueError(f'Pinned source evidence changed: {evidence["path"]}')
        selected = topic['selected_candidate']
        binding = project / selected['binding_source']['path']
        if sha(binding.read_bytes()) != selected['binding_source']['sha256']:
            raise ValueError(f'Adapter changed; review help call before regeneration: {binding}')
        if selected.get('excluded_reason'):
            raise ValueError(f'Unavailable native operation selected: {topic["component"]}')
        for name, text in help_source(topic, document['language']).items():
            outputs[catalog_root / 'bindings' / name] = text
    outputs[catalog_root / 'bindings/_help_index.lmx'] = index_source(topics, document['language'])
    return outputs, topics


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--catalog-root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--check', action='store_true')
    parser.add_argument('--refresh-binding-sources', action='store_true',
                        help='refresh adapter body lines and hashes from the grouped index after reviewing source changes')
    parser.add_argument('--report', type=Path)
    args = parser.parse_args()
    if args.check and args.refresh_binding_sources:
        parser.error('--check cannot be combined with --refresh-binding-sources')
    root = args.catalog_root.resolve()
    refreshed = refresh_binding_sources(root) if args.refresh_binding_sources else []
    outputs, topics = expected_files(root)
    changed = []
    for path, text in outputs.items():
        data = text.encode('utf-8')
        if not path.is_file() or path.read_bytes() != data:
            changed.append(path.relative_to(root).as_posix())
            if not args.check:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(data)
    report = {'mode': 'LMX_HELP_SOURCE_GENERATION_NOT_EXECUTION',
              'libraries': len(topics), 'files': len(outputs), 'changed': changed,
              'refreshed_binding_sources': refreshed,
              'brief_translations': {language: sum(language in t.get('brief_translations', {}) for t in topics)
                                     for language in sorted({language for t in topics for language in t.get('brief_translations', {})})},
              'direct_examples': sum(t['selected_candidate']['adapter_mode'] == 'direct_scalar' for t in topics),
              'prepared_examples': sum(t['selected_candidate']['adapter_mode'] != 'direct_scalar' for t in topics),
              'tests_with_typed_observers': sum(bool(observations(t)) for t in topics),
              'external_source_sections': sum(p.name.endswith('.help.sources.lmx') for p in outputs),
              'production_p0': 'NOT_RUN', 'production_translator': 'NOT_RUN', 'lmx_runtime': 'NOT_RUN'}
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps(report, ensure_ascii=False))
    return int(args.check and bool(changed))


if __name__ == '__main__':
    sys.exit(main())
