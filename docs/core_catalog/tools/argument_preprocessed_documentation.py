"""Parameter prose for source-generated APIs under retained C99 profiles.

Uses the same cglm/liquid-dsp preprocessing profiles as extract_inventory,
retains comments and original line markers, and accepts only exact existing
method parameter vectors. It does not generate or admit native call bodies.
"""
from __future__ import annotations

import argparse
from bisect import bisect_right
from collections import Counter, defaultdict
import gzip
import json
from pathlib import Path
import re
import subprocess

from argument_documentation import (_clean_lines, _declarations, _pinned_files,
                                    _same_signature, _source_data, _verified_source,
                                    parse_argument_comment)
from argument_help import enrich_argument_meanings, load_argument_help

PROFILES = {
    'extras:cglm': ('vendor/cglm/include/cglm/struct.h', ['-DCGLM_USE_ANONYMOUS_STRUCT=0'],
                    'vendor/cglm/include/cglm/', ['vendor/cglm/include/cglm/common.h']),
    'acoustic:liquid_dsp': ('vendor/liquid_dsp/include/liquid.h', [],
                          'vendor/liquid_dsp/include/', []),
}


def line_map(value):
    """Map physical origins while keeping file boundaries between comments."""
    pieces, origins, filename, number = [], [], None, 0
    for line in value.splitlines(keepends=True):
        found = re.match(r'^#\s+(\d+)\s+"([^"]+)"(?:\s+\d+)*\s*$', line)
        if found:
            filename, number = found[2], int(found[1])
            # Keep a lexical barrier so comments from two included files are
            # not merged into one block. Declaration-prefix parsing already
            # strips preprocessor directives without treating them as C code.
            pieces.append(line)
            origins.append((None, 0))
        else:
            pieces.append(line)
            origins.append((filename, number))
            number += 1
    return ''.join(pieces), origins


def collect_preprocessed_arguments(project_root, records, source_revision, components=None):
    project = Path(project_root).resolve()
    compact = project/'third_party/lmx_c99_compact'
    pinned = _pinned_files(project, source_revision)
    iterable = records.values() if isinstance(records, dict) else records
    selected = defaultdict(lambda: defaultdict(list))
    for row in iterable:
        if (row['component'] in PROFILES and (components is None or row['component'] in components)
                and any(not a.get('description') for a in row.get('arguments', []))):
            selected[row['component']][row['symbol']].append(row)
    result = {}
    for component, targets in selected.items():
        entry, definitions, allowed_prefix, supporting = PROFILES[component]
        entrypoint = _verified_source(project, compact/entry, pinned, source_revision,
                                     'preprocessed_argument_contract_entrypoint')
        support = [_verified_source(project, compact/path, pinned, source_revision,
                                    'preprocessed_argument_name_macros') for path in supporting]
        command = ['gcc', '-E', '-CC', '-x', 'c', '-std=c99', '-D_XOPEN_SOURCE=700',
                   '-I'+str(compact/'vendor/cglm/include'), *definitions, str(compact/entry)]
        completed = subprocess.run(command, cwd=project, capture_output=True, text=True, check=True)
        text, origins = line_map(completed.stdout)
        verified = {}

        def evidence(line, role):
            if not 0 < line <= len(origins):
                return None
            filename, physical = origins[line-1]
            if not filename or not physical:
                return None
            path = Path(filename).resolve()
            try:
                relative = path.relative_to(compact).as_posix()
            except ValueError:
                return None
            if not relative.startswith(allowed_prefix):
                return None
            if path not in verified:
                verified[path] = _verified_source(project, path, pinned, source_revision, role, physical)
            return {**verified[path], 'role': role, 'line': physical}

        # Every contributing component header is pinned, not just the selected
        # declaration. This includes the macros that produced its public name.
        for generated_line, (filename, _) in enumerate(origins, 1):
            if filename and not filename.startswith('<'):
                evidence(generated_line, 'preprocessed_argument_dependency')
        source = _source_data(text.encode())
        offsets = source[3]
        for declaration in _declarations(source, targets):
            native = evidence(declaration['line'], 'preprocessed_native_parameter_contract')
            if native is None:
                continue
            for record in targets[declaration['symbol']]:
                shapes = _same_signature(declaration['parts'], record['arguments'])
                if not shapes or not all(shape[0] for shape in shapes):
                    continue
                remap = {shape[0]: argument['c_name'] for shape, argument in zip(shapes, record['arguments'])}
                missing = {a['c_name'] for a in record['arguments'] if not a.get('description')}
                for begin, _, raw, _ in declaration['comments']:
                    lines = _clean_lines(raw, bisect_right(offsets, begin))
                    brief = []
                    for _, line in lines:
                        start = re.match(r'^\s*[@\\]brief\s+(.*)', line)
                        if start:
                            brief = [start[1].strip()]
                        elif brief:
                            if not line.strip() or re.match(r'^\s*[@\\]', line):
                                break
                            brief.append(line.strip())
                    parsed = parse_argument_comment(lines, remap)
                    for name, meaning in parsed.items():
                        formal = remap[name]
                        if formal not in missing:
                            continue
                        original = evidence(meaning['line'], 'preprocessed_parameter_documentation')
                        if original is None:
                            continue
                        item = {'description': meaning['description'], 'source': original,
                                'related_sources': [native, entrypoint, *support],
                                'meaning_kind': 'pinned_preprocessed_parameter_documentation'}
                        if brief:
                            item['operation_summary'] = ' '.join(brief)
                        if meaning.get('direction'):
                            item['direction'] = meaning['direction']
                        result.setdefault(record['id'], {}).setdefault(formal, item)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project-root', type=Path, default=Path(__file__).resolve().parents[3])
    parser.add_argument('--component', action='append')
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    root = args.project_root.resolve()
    records = json.loads(gzip.decompress((root/'docs/core_catalog/bindings/help/index.json.gz').read_bytes()))['entries']
    records = enrich_argument_meanings(records, load_argument_help(root/'docs/core_catalog'))
    revision = json.loads((root/'docs/core_catalog/bindings/method_help_sources.json').read_text())['source_revision']
    proposal = collect_preprocessed_arguments(root, records, revision, set(args.component) if args.component else None)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(proposal, ensure_ascii=False, indent=2, sort_keys=True)+'\n')
    counts = Counter(records[eid]['component'] for eid, arguments in proposal.items() for name in arguments)
    print(json.dumps({'methods': len(proposal), 'arguments': sum(counts.values()), 'components': dict(counts),
                      'unique_descriptions': len({m['description'] for args in proposal.values() for m in args.values()})}))


if __name__ == '__main__':
    main()
