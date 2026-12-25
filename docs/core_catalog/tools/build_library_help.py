#!/usr/bin/env python3
"""Build source-grounded multilingual LMX help, examples and behavioral checks.

This generator does not execute LMX, create native resources, infer an ABI, or
turn historical C test results into LMX execution evidence.
"""
from __future__ import annotations

import argparse
import hashlib
from itertools import groupby
import json
import os
from pathlib import Path
import re
import sys

from call_syntax import format_actuals
from library_help_types import companion_header, observation_type
from native_type_table import load_table
from lmx_declarations import single, single_from_old
from package_notation import package_code, package_path, package_type

MAX_HELP_BYTES = 48 * 1024
REVISION = '2026-12-14'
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


def grouped_fields(fields):
    """Keep native parameter order and join only consecutive equal TYPEs."""
    for typ, run in groupby(fields, key=lambda field: field[0]):
        yield typ, [name for _, name in run]


def lines_text(lines):
    """Render generated declarations without touching their initializers."""
    def fields():
        for line in lines:
            match = re.fullmatch(r'( +)((?:const: )?[^ :]+): ([A-Za-z_]\w*(?: := .+)?)', line)
            if match and match[2] not in {'return', 'throws', 'if'}:
                yield (match[1], match[2]), match[3]
            else:
                yield None, line

    result = []
    for key, items in grouped_fields(fields()):
        if key is None:
            result.extend(items)
            continue
        indent, typ = key
        if len(items) == 1:
            result.append(indent + single_from_old(typ, items[0]))
            continue
        if any(' := ' in item for item in items[:-1]):
            result.append(indent + typ + ':')
            result.extend(indent + '    ' + item for item in items)
        else:
            result.append(indent + typ + ': ' + ' '.join(items))
    return '\n'.join(result) + '\n'


def text_field(lines, level, name, value):
    lines.append('    ' * level + single(name, '[]char', quote(value)))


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
    actuals = format_actuals(values)
    return package_path(path) + '(' + package_code(actuals) + ')'


def observations(topic, *, table=None):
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
        entry['result_type'] = observation_type(entry['result_type'], table=table)
        if entry['result_type'].startswith('[]') and entry.get('kind') != 'bytes':
            raise ValueError(f'Observation must have an explicit scalar result: {topic["component"]}: {entry}')
        entry['token'] = symbol_name(entry['name'])
        entry['formal'] = 'observe' + entry['token']
        entry['local'] = 'saved' + entry['token']
    tokens = [entry['token'] for entry in result]
    if len(tokens) != len(set(tokens)):
        raise ValueError(f'Duplicate observation names in {topic["component"]}')
    return result


def source_section(topic, implementations=None):
    lines = ['    Sources:']
    for index, evidence in enumerate(topic['evidence']):
        lines.append(f'        local{index:03}:')
        text_field(lines, 3, 'file', relative(evidence['path']))
        lines.append(f'            line :int {evidence["line"]}')
        text_field(lines, 3, 'role', 'Source of this example and its expected behavior; not the LMX test entry.')
        text_field(lines, 3, 'note', evidence['note'])
        text_field(lines, 3, 'sha256', evidence['sha256'])
    for index, reference in enumerate(topic.get('upstream', [])):
        lines.append(f'        upstream{index:03}:')
        text_field(lines, 3, 'url', reference['url'])
        text_field(lines, 3, 'review', reference.get('review', 'Recorded source URL; not independently retrieved for this topic.'))
    if implementations is not None:
        from implementation_help import macro_bodies, source_viewer_url, viewer_url
        for index, location in enumerate(implementations):
            lines.append(f'        nativeImplementation{index:03}:')
            text_field(lines, 3, 'file', relative(location['path']))
            lines.append(f'            line :int {location["line"]}')
            text_field(lines, 3, 'kind', location['implementation_kind'])
            text_field(lines, 3, 'symbol', location['symbol'])
            text_field(lines, 3, 'sha256', location['sha256'])
            text_field(lines, 3, 'role', 'Native implementation source; source variants do not select a build profile.')
            for language in ('en', 'ru'):
                text_field(lines, 3, 'viewer' + language.title(), viewer_url(
                    location, 'docs/core_catalog/bindings/example.help.lm2', language))
            for body_index, proof in enumerate(macro_bodies(location)):
                lines.append(f'            macroBody{body_index:03}:')
                text_field(lines, 4, 'file', relative(proof['path']))
                lines.append(f'                line :int {proof["line"]}')
                text_field(lines, 4, 'sha256', proof['sha256'])
                for language in ('en', 'ru'):
                    text_field(lines, 4, 'viewer' + language.title(), source_viewer_url(
                        proof['path'], proof['line'], 'docs/core_catalog/bindings/example.help.lm2', language))
    return lines


def native_cases(topic, formals):
    cases = topic.get('direct_cases', [])
    if cases and all(len(case['args_lmx']) == len(formals) for case in cases):
        return cases
    if not formals:
        return [{'args_lmx': [], 'expected_lmx': topic.get('expected_lmx')}]
    return []


def observer_formals(formals, result):
    fields = [(formal['type'], 'input' + str(i)) for i, formal in enumerate(formals)]
    if result != 'void':
        fields.append((result, 'nativeResult'))
    return fields


def help_source(topic, language='en', *, binding, table=None, implementations=None):
    """A native example uses the adapter's actual DATA and native result."""
    component, selected = topic['component'], topic['selected_candidate']
    key, root = slug(component), 'C99Help_' + slug(component)
    external = companion_header(binding, table=table)
    formals = [dict(field, type=package_type(field['type'])) for field in external['formals']]
    result = package_type(external['return_type'] or selected['actual_data_header']['return_type'] or 'void')
    examples_path = root + '\\Examples\\usage\\run'
    test_path = root + '\\Tests\\behavior\\check'
    observer_entries = observations(topic, table=table)
    cases = native_cases(topic, formals)
    fixture_expected = topic.get('fixture_expected')
    available = selected.get('available', True)
    lines = [root + ':', '    formatVersion :int 2']
    for name, value in [('language', language), ('component', component), ('revision', REVISION),
                        ('adapterFile', relative(selected['binding_source']['path'])),
                        ('typeSettings', '../types/type_table.lmx'),
                        ('nativeFile', 'native/' + key + '.lmx'),
                        ('methodGuide', 'help/' + key + '.md#method-' + selected['id'])]:
        text_field(lines, 1, name, value)
    lines.append('    Brief:')
    for name, value in [('title', topic['title']), ('summary', topic['brief']),
                        ('operation', topic['operation']), ('nativeSymbol', selected['symbol']),
                        ('cDeclaration', selected['signature']), ('nativeResult', selected['native_return_c']),
                        ('resultModel', package_type(selected['native_return_lmx'])),
                        ('adapterResult', package_type(selected['exposed_return_lmx'])),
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
    lines += ['    ---', '    Requirements:']
    text_field(lines, 2, 'load', 'Load the component native declarations and the named package adapter under the selected C header/build profile.')
    if formals and not cases:
        text_field(lines, 2, 'inputs', 'Supply the initialized native arguments described in Fixture. The caller creates, retains and releases their resources and backing storage. The example performs the named operation on those inputs.')
    for index, note in enumerate(topic.get('prerequisites', [])):
        text_field(lines, 2, f'condition{index:02}', note)
    for index, note in enumerate(selected.get('native_build_requirements', [])):
        text_field(lines, 2, f'nativeBuild{index:02}', note)
    if observer_entries:
        text_field(lines, 2, 'observations', 'Observation callables receive snapshots of the exact native inputs and the native result when present. They inspect real output storage or resources. Their independent expected values are checked below.')
        text_field(lines, 2, 'observationScope', 'Keep native storage and observation DATA alive until the synchronous check returns. An observer must not fabricate a value or equate pointer identity with resource contents.')
    lines += ['    ---', '    Fixture:']
    text_field(lines, 2, 'entry', selected['id'])
    text_field(lines, 2, 'adapter', package_path(selected['public_path']))
    text_field(lines, 2, 'call', package_path(selected['public_path']))
    text_field(lines, 2, 'state', 'Use fresh or explicitly reset native fixture state for independent checks. Native resources may outlive an LMX activation; their documented ownership remains in force.')
    for index, argument in enumerate(topic.get('fixture_arguments', [])):
        lines.append(f'        argument{index:02}:')
        text_field(lines, 3, 'name', argument['name'])
        text_field(lines, 3, 'meaning', argument['meaning'])
        if 'value_lmx' in argument:
            text_field(lines, 3, 'valueNotation', package_code(argument['value_lmx']))
    if not available:
        lines += ['    ---', '    Examples:', '        usage:']
        text_field(lines, 3, 'status', 'No fixed native wrapper is generated for this source declaration.')
        text_field(lines, 3, 'reason', '; '.join(selected.get('excluded_reason', [])))
        lines += ['    ---', '    Tests:']
        text_field(lines, 2, 'status', 'NOT_RUN')
        text_field(lines, 2, 'reason', 'The native declaration needs a concrete callable form before an executable example can be generated.')
    else:
        fields = observer_formals(formals, result)
        if observer_entries:
            lines += ['    ---', '    Contracts:']
            for item in observer_entries:
                signature = '; '.join(single_from_old(typ, names[0]) if len(names) == 1 else typ + ': ' + ' '.join(names) for typ, names in grouped_fields(fields))
                if signature:
                    signature += '; '
                lines.append(f'        Observe{item["token"]} :: (' + signature + f'return: {item["result_type"]})')
        lines += ['    ---', '    Examples:', '        usage:']
        defaults = topic.get('example_args_lmx', cases[0]['args_lmx']) if cases else []
        for i, formal in enumerate(formals):
            default = ' := ' + package_code(defaults[i]) if cases else ''
            lines.append(f'            {formal["type"]}: {formal["name"]}' + default)
        if result != 'void':
            lines.append('            return: ' + result)
        lines += ['            run:', '                ' + ('return: ' if result != 'void' else '') + call_expression(selected['public_path'], formals, [f['name'] for f in formals])]
        lines += ['    ---', '    Tests:']
        for name, value in [('file', key + '.help.lm2'), ('entry', test_path), ('exampleEntry', examples_path),
                            ('status', 'NOT_RUN'), ('result', '1 means that the concrete assertions passed; 0 means mismatch. Unexpected exceptions propagate.'),
                            ('oracle', topic.get('oracle_description') or topic['operation'])]:
            text_field(lines, 2, name, value)
        if fixture_expected:
            text_field(lines, 2, 'expectedFixture', fixture_expected['meaning'])
        for item in observer_entries:
            lines.append('        observation' + item['token'] + ':')
            for name, value in [('argument', item['formal']), ('meaning', item['meaning']), ('resultType', item['result_type']),
                                ('expected', str(item['expected_bytes']) if item.get('kind') == 'bytes' else item.get('expected_lmx', 'See the explicit range in check.'))]:
                text_field(lines, 3, name, value)
        lines.append('        behavior:')
        if not cases:
            lines.extend(f'            {f["type"]}: {f["name"]}' for f in formals)
        if fixture_expected:
            lines.append(f'            {fixture_expected["type"]}: {fixture_expected["name"]}')
        for item in observer_entries:
            lines.append(f'            @{root}\\Contracts\\Observe{item["token"]}: {item["formal"]}')
        lines += ['            return: int', '            check:']
        if observer_entries:
            lines.append('                throws: ' + ' '.join(f'copy(@({item["formal"]}\\throws))' for item in observer_entries))
        if fixture_expected:
            lines.append(f'                {fixture_expected["type"]}: wanted := {fixture_expected["name"]}')
            if fixture_expected.get('minimum_lmx') is not None:
                lines += [f'                if: wanted < ({fixture_expected["minimum_lmx"]})', '                    return: 0']
        for item in observer_entries:
            lines.append(f'                @{root}\\Contracts\\Observe{item["token"]}: {item["local"]} := {item["formal"]}')
        run_cases = cases or [{'args_lmx': [f['name'] for f in formals]}]
        for case_index, case in enumerate(run_cases):
            saved = []
            for i, (formal, value) in enumerate(zip(formals, case['args_lmx'])):
                name = f'input{case_index:02}_{i:02}'
                lines.append(f'                {formal["type"]}: {name} := {value}')
                saved.append(name)
            actual = f'actual{case_index:02}'
            call = call_expression(examples_path, formals, saved)
            lines.append('                ' + (result + ': ' + actual + ' := ' if result != 'void' else '') + call)
            if not topic.get('needs_typed_oracle') and result != 'void':
                expectation = dict(topic, **case)
                expectation['kind'] = expectation.get('test_kind', topic['test_kind'])
                if fixture_expected:
                    expectation['expected_lmx'] = 'wanted'
                if expectation['kind'] == 'fixture_equal':
                    expectation['kind'] = 'equal'
                if expectation['kind'] in ('pointer_null', 'pointer_nonnull'):
                    op = '!=' if expectation['kind'] == 'pointer_null' else '='
                    lines += [f'                if: {actual} {op} 0', '                    return: 0']
                else:
                    comparison(lines, 4, actual, expectation)
            for item in observer_entries:
                observed = 'observed' + str(case_index) + item['token']
                values = saved + ([actual] if result != 'void' else [])
                passed = format_actuals(values)
                lines.append(f'                {item["result_type"]}: {observed} := {item["local"]}(' + passed + ')')
                expectation = dict(item)
                if fixture_expected and expectation.get('expected_lmx') == fixture_expected['name']:
                    expectation['expected_lmx'] = 'wanted'
                comparison(lines, 4, observed, expectation)
            if result == 'void' and not observer_entries:
                raise ValueError('Void native example needs a concrete output observation: ' + component)
        lines.append('                return: 1')
    lines += ['    ---'] + source_section(topic, implementations)
    text = lines_text(lines)
    outputs = {key + '.help.lm2': text}
    if len(text.encode()) > MAX_HELP_BYTES:
        section = source_section(topic, implementations)
        source_root = 'C99HelpSources_' + key
        outputs[key + '.help.sources.lmx'] = lines_text([source_root + ':'] + [line[4:] for line in section[1:]])
        body = lines[:lines.index('    Sources:')] + ['    SourcesLink:']
        text_field(body, 2, 'file', key + '.help.sources.lmx')
        text_field(body, 2, 'entry', source_root)
        outputs[key + '.help.lm2'] = lines_text(body)
        if len(outputs[key + '.help.lm2'].encode()) > MAX_HELP_BYTES:
            raise ValueError('Executable native help body exceeds budget: ' + component)
    return outputs


def index_source(topics, language='en'):
    lines = ['# LMX library help index; load topic source as ordinary graph data.',
             'C99LibraryHelpIndex:', '    formatVersion :int 1', '    language :[]char ' + quote(language),
             f'    libraries :int {len(topics)}', '    Entries:']
    for index, topic in enumerate(topics):
        lines.append(f'        item{index:03}:')
        text_field(lines, 3, 'component', topic['component'])
        text_field(lines, 3, 'title', topic['title'])
        text_field(lines, 3, 'file', slug(topic['component']) + '.help.lm2')
        text_field(lines, 3, 'entry', 'C99Help_' + slug(topic['component']))
    return lines_text(lines)


NATIVE_RESULT_COMPARISONS = {
    'archives:lzma_sdk', 'base:sljit', 'bundles_extra:cute_aseprite',
    'documents:ezxml', 'documents:fast_obj', 'documents:libyaml',
    'embeddings:static_embeddings', 'geospatial:geodesic', 'graphics:qoi',
    'graphics:tjpgdec', 'graphics:tpng', 'knowledge_extra:matio',
    'media:TinySoundFont', 'netsurf_extra:libhubbub', 'netsurf_extra:libnsbmp',
    'netsurf_extra:libsvgtiny', 'netsurf_extra:libwapcaplet',
    'numeric_extra:libfixmatrix', 'storage_extra:fatfs',
    'storage_extra:heatshrink', 'storage_extra:spiffs',
    'text_hash_extra:xxhash_modern', 'xlsxio:xlsxio',
}


def migrate_native_scenario(topic):
    """Remove reviewed wrapper-decoding fixtures, preserving real observations.

    These selected scenarios already identify scalar/enum expected values or
    pointer nullness in their source evidence. Exact native result types now
    permit those comparisons directly. Buffer, record-field and aliasing
    observations remain ordinary fixture dependencies.
    """
    if topic['component'] in NATIVE_RESULT_COMPARISONS and topic.get('needs_typed_oracle'):
        topic.pop('needs_typed_oracle')
        topic.pop('observation')
        if topic['test_kind'] == 'pointer_null':
            topic['expected_lmx'] = '0'
        elif topic['test_kind'] == 'pointer_nonnull':
            topic.pop('expected_lmx', None)
    replacements = {
        'Run CrcGenerateTable once before admitting checksum requests; keep the input buffer alive for the call.':
            'Run CrcGenerateTable once before calculating a checksum; keep the input buffer alive for the call.',
        'The UInt32 return is hidden by Z7_FASTCALL in the scanned declaration; admit its exact unsigned 32-bit ABI before decoding the result.':
            'Select the header profile that defines UInt32 and Z7_FASTCALL before compiling the native declaration.',
        'The fixture checks allocation and evbuffer_add before admitting the request; no event loop is running on this buffer.':
            'The fixture checks allocation and evbuffer_add before calling the accessor; no event loop is running on this buffer.',
        'Resolve fix16_t to the pinned signed 32-bit typedef before constructing the prepared argument.':
            'Use fix16_t from the pinned native header; its value uses signed Q16.16 representation.',
        'Use an isolated in-memory or disposable output fixture and verify both append operations before admitting the accessor request.':
            'Use an isolated in-memory or disposable output fixture and verify both append operations before calling the accessor.',
        'Keep the dataset open through the request and close it with nc_close after the test.':
            'Keep the dataset open through the native call and close it with nc_close after the test.',
        'Check mount and file-open results before admitting this request.':
            'Check mount and file-open results before calling the file operation.',
        'The fixture checks parsing and the array kind before admitting the request.':
            'The fixture checks parsing and the array kind before calling the accessor.',
        'Admit the exact by-value jo_gif_t return layout; the saved plan uses NativeValue.':
            'Use the by-value jo_gif_t result under the selected C header/build profile.',
    }
    retired_projection_requirements = {
        'Admit the lmx_embedding_status enum through an explicit typed projection; the saved plan exposes NativeValue.',
        'The saved declaration includes GEOD_DLL in the C type and currently exposes NativeValue; admit an explicit double projection.',
        'Admit an explicit JRESULT ordinal observer; the saved return model is NativeValue.',
        'The retained signature carries EXTERN in its type and exposes NativeValue; admit a native int projection instead of treating the wrapper as an integer.',
    }
    topic['prerequisites'] = [replacements.get(text, text) for text in topic.get('prerequisites', [])
                              if text not in retired_projection_requirements]
    if topic.get('native_result_note', '').startswith('The generic C declaration scanner recorded NativeValue'):
        topic.pop('native_result_note')
        for translation in topic.get('brief_translations', {}).values():
            translation.pop('native_result_note', None)
    if topic['component'] == 'control_extra:fixkalman' and topic.get('observation'):
        topic['observation']['meaning'] = 'Return 1 exactly when the returned native pointer aliases the kf.x subobject of the same initialized input filter. Preserve its borrowed lifetime.'


def refresh_binding_sources(catalog_root):
    """Keep reviewed scenarios and replace their derived native declarations.

    Expected values and source behavior evidence are retained. Changes in C
    symbol, arity or exact declaration require review, rather than inventing a
    new scenario from a similar name.
    """
    from build_adapter_drafts import binding_index
    from check_library_help import block, header, file_field

    input_path = catalog_root / 'help/library_topics.json'
    document = json.loads(input_path.read_text(encoding='utf-8'))
    index = binding_index(catalog_root)
    table = load_table(catalog_root / 'types/type_table.lmx')
    if index.get('format') != 'lmx.native-bindings.v2':
        raise ValueError('Generate the direct native binding index before refreshing library help')
    entries = {**index['entries'], **index.get('unavailable', {})}
    project = catalog_root.parents[1]
    sources, changed = {}, []
    for topic in document['topics']:
        selected = topic['selected_candidate']
        before = json.dumps(topic, sort_keys=True)
        migrate_native_scenario(topic)
        for observation in ([topic['observation']] if topic.get('needs_typed_oracle') else []) + topic.get('postconditions', []):
            observation['result_type'] = observation_type(observation['result_type'], table=table)
        entry = entries[selected['id']]
        if selected['component'] != entry['component'] or selected['symbol'] != entry['symbol']:
            raise ValueError('Selected native symbol changed: ' + topic['component'])
        if selected['signature'] != entry['source_signature']:
            raise ValueError('Selected native declaration changed: ' + topic['component'])
        available = selected['id'] in index['entries']
        if available and len(entry['data']) != len(selected['arguments']):
            raise ValueError('Native argument count changed: ' + topic['component'])
        for selected_field, entry_field in (('adapter_mode', 'mode'), ('binding_path', 'body_path'),
                                            ('public_path', 'public_path'), ('alias_path', 'alias_path'),
                                            ('c_gate', 'native_gate'), ('native_gate_status', 'native_status')):
            selected[selected_field] = entry.get(entry_field, '')
        selected.pop('prepared_binding_path', None)
        selected['available'] = available
        selected['native_build_requirements'] = list(entry.get('native_build_requirements', []))
        selected['blockers'] = list(entry['requirements'])
        selected['excluded_reason'] = [] if available else list(entry['requirements'])
        selected['return_requirements'] = []
        selected['native_return_c'] = entry.get('native_return_source') or selected['native_return_c']
        native_result = entry['return'] or ('void' if available or selected['native_return_c'] == 'void' else 'unknown')
        selected['native_return_lmx'] = native_result
        selected['exposed_return_lmx'] = native_result
        selected['actual_data_header'] = {'formals': entry['data'], 'required': [], 'return_type': native_result}
        topic['result_type'] = native_result
        old_arguments = selected['arguments']
        selected['arguments'] = []
        for position, formal in enumerate(entry['data']):
            original = old_arguments[position] if position < len(old_arguments) else {}
            mapping = entry['parameter_mapping'][position]
            if original.get('c_name') and original['c_name'] != mapping['c_name']:
                raise ValueError('Native argument order changed: ' + topic['component'])
            selected['arguments'].append({'name': formal['name'], 'lmx_type': formal['type'],
                                          'c_name': mapping['c_name'], 'c_type': mapping['c_type']})
        fixtures = topic.get('fixture_arguments', [])
        if fixtures:
            native_arguments = selected['arguments']
            if len(fixtures) != len(native_arguments) or any(
                    fixture['name'] not in {argument['name'], argument['c_name'], 'arg_' + argument['c_name']}
                    for fixture, argument in zip(fixtures, native_arguments)):
                raise ValueError('Fixture arguments do not match the native declaration: ' + topic['component'])
            for fixture, argument in zip(fixtures, native_arguments):
                fixture['name'] = argument['name']
        selected['native_file'] = entry['native_facts']
        selected['help_file'] = entry['help_file']
        selected['help_anchor'] = entry['help_anchor']
        path = 'docs/core_catalog/' + (entry['adapter_file'] if available else entry['native_facts'])
        if path not in sources:
            data = (project / path).read_bytes()
            sources[path] = (data.decode('utf-8'), sha(data))
        text, digest = sources[path]
        if available:
            if header(text, file_field(entry, 'data_path')) != selected['actual_data_header']:
                raise ValueError('Native DATA differs from its binding index: ' + topic['component'])
            block(text, file_field(entry, 'body_path'))
            if text.splitlines()[entry['body_line'] - 1].strip() != entry['body_path'].rsplit('\\', 1)[-1] + ':':
                raise ValueError('Index does not locate the native body: ' + topic['component'])
        stored = selected['binding_source']
        location = {'path': path, 'line': entry['body_line'] if available else 1, 'sha256': digest}
        for evidence in topic['evidence']:
            if evidence['path'] == stored['path']:
                evidence.update(location)
        selected['binding_source'] = location
        if before != json.dumps(topic, sort_keys=True):
            changed.append(topic['component'])
    document['schema'] = 'lmx.library.help.topics.v2'
    document['revision'] = REVISION
    if changed or json.loads(input_path.read_text()).get('schema') != document['schema']:
        input_path.write_text(json.dumps(document, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    return changed


def expected_files(catalog_root):
    from build_adapter_drafts import binding_index
    from implementation_help import load_index, locations_for

    input_path = catalog_root / 'help/library_topics.json'
    document = json.loads(input_path.read_text(encoding='utf-8'))
    validate_brief_languages(document)
    topics = document['topics']
    native_index = binding_index(catalog_root)
    table = load_table(catalog_root / 'types/type_table.lmx')
    bindings = {**native_index['entries'], **native_index.get('unavailable', {})}
    implementations = load_index(catalog_root, required=True)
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
        record = bindings[selected['id']]
        result = record['return'] or ('void' if selected.get('available', True) or selected['native_return_c'] == 'void' else 'unknown')
        if selected['actual_data_header'] != {'formals': record['data'], 'required': [], 'return_type': result}:
            raise ValueError('Retained companion DATA needs refresh: ' + topic['component'])
        binding = project / selected['binding_source']['path']
        if sha(binding.read_bytes()) != selected['binding_source']['sha256']:
            raise ValueError(f'Adapter changed; review help call before regeneration: {binding}')
        for name, text in help_source(topic, document['language'], binding=record, table=table,
                                     implementations=locations_for(implementations, record)).items():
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
    obsolete = []
    for path in sorted((root / 'bindings').glob('*.help.lmx')):
        replacement = path.with_suffix('.lm2')
        if replacement in outputs:
            obsolete.append(path.relative_to(root).as_posix())
            if not args.check:
                if replacement.read_bytes() != outputs[replacement].encode('utf-8'):
                    raise ValueError('Refusing to remove help source before its replacement is written: ' + str(path))
                path.unlink()
    report = {'mode': 'LMX_HELP_SOURCE_GENERATION_NOT_EXECUTION',
              'libraries': len(topics), 'files': len(outputs), 'changed': changed,
              'obsolete_lmx_help': obsolete,
              'refreshed_binding_sources': refreshed,
              'brief_translations': {language: sum(language in t.get('brief_translations', {}) for t in topics)
                                     for language in sorted({language for t in topics for language in t.get('brief_translations', {})})},
              'direct_examples': sum(t['selected_candidate']['adapter_mode'] == 'direct_scalar' for t in topics),
              'native_examples': sum(t['selected_candidate'].get('available', True) for t in topics),
              'unavailable_examples': sum(not t['selected_candidate'].get('available', True) for t in topics),
              'tests_with_typed_observers': sum(bool(observations(t)) for t in topics),
              'external_source_sections': sum(p.name.endswith('.help.sources.lmx') for p in outputs),
              'production_p0': 'NOT_RUN', 'production_translator': 'NOT_RUN', 'lmx_runtime': 'NOT_RUN'}
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps(report, ensure_ascii=False))
    return int(args.check and bool(changed or obsolete))


if __name__ == '__main__':
    sys.exit(main())
