#!/usr/bin/env python3
"""Synchronize LMX binding examples and their source evidence; never run LMX."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[3]
BEGIN = '<!-- generated-dynamic-binding-sources:start -->'


def encoded(value):
    return json.dumps(value, ensure_ascii=False, indent=2) + '\n'


def table(header, rows):
    return '\n'.join('\t'.join(str(value) for value in row) for row in [header, *rows]) + '\n'


def expected_files():
    catalogue = json.loads((HERE / 'cases.json').read_text())
    grouped = {}
    for case in catalogue['cases']:
        grouped.setdefault(case['source'], []).append(case)
    outputs, sources, places, rows = {}, [], [], []
    readme = (HERE / 'README.md').read_text().split(BEGIN)[0].rstrip() + '\n\n' + BEGIN + '\n'
    for block_number, (source, cases) in enumerate(grouped.items(), 1):
        path = HERE / source
        data = path.read_bytes()
        code = data.decode('utf-8')
        if '\r' in code or not code.endswith('\n') or code.endswith('\n\n'):
            raise ValueError('Expected LF and one final LF: ' + source)
        identifier = 'dynamic_binding__' + Path(source).stem
        readme += '\n## ' + Path(source).stem + ': ' + cases[0]['title'] + '\n\n'
        for case in cases:
            result = case['expected'].get('value', case['expected'].get('diagnostic'))
            readme += ('Вызов `' + case['entrypoint'] + '`: ожидается ' +
                       json.dumps(result, ensure_ascii=False) + '. ' + case['note'] + '\n\n')
        readme += '```lmx\n'
        line_number = len(readme.splitlines()) + 1
        readme += code + '```\n'
        mirror = HERE / 'doc_examples/src' / (identifier + '.lm3')
        outputs[mirror] = code
        relative = path.relative_to(PROJECT).as_posix()
        markdown = (HERE / 'README.md').relative_to(PROJECT).as_posix()
        places.extend([[identifier, relative, 'file', '-', 1],
                       [identifier, markdown, 'block', block_number, line_number]])
        rows.append([identifier, 'fragment', 2, '-', '-', '-', 'не проверен', catalogue['revision'],
                     'Expected behavior only; P0/translator/runtime NOT_RUN'])
        sources.append({'source': relative, 'source_sha256': hashlib.sha256(data).hexdigest(),
                        'mirror': mirror.relative_to(PROJECT).as_posix(), 'markdown': markdown,
                        'block': block_number, 'line': line_number, 'cases': cases})
    outputs[HERE / 'README.md'] = readme
    outputs[HERE / 'doc_examples/places.tsv'] = table(['id', 'doc', 'kind', 'block', 'line'], places)
    outputs[HERE / 'doc_examples/index.tsv'] = table(
        ['id', 'kind', 'places', 'p0', 'build', 'run', 'class', 'step_or_fix', 'note'],
        [['#graph', '-', '-', 'label=NOT_RUN', '-', '-', '-', '-', 'No production execution'], *rows])
    outputs[HERE / 'doc_examples/README.md'] = (
        '# Зеркало примеров связывания\n\n'
        f'{len(sources)} канонических LMX-исходников, {len(catalogue["cases"])} нормативных наблюдений. '
        '`src` содержит точные копии; `places.tsv` указывает исходники и полные LMX-блоки README. '
        'Статус production P0/translator/runtime — NOT_RUN.\n\n'
        'Воспроизведение: `python3 -B docs/spec/examples/dynamic_binding/register.py`; '
        'проверка без записи — `--check`.\n')
    outputs[HERE.parents[1] / ('validation/dynamic_binding_examples_' + catalogue['revision'].replace('-', '') + '.json')] = encoded({
        'schema': 'lmx-binding-example-source-sync-v1', 'revision': catalogue['revision'],
        'status': 'SOURCE_MIRROR_SYNC', 'sources': sources,
        'source_count': len(sources), 'observation_count': len(catalogue['cases']),
        'parser_execution': 'NOT_RUN', 'translator_execution': 'NOT_RUN', 'runtime_execution': 'NOT_RUN',
        'scope': 'Exact LMX source/Markdown/local mirror synchronization, not execution or ABI proof.'})
    return outputs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    changed = []
    for path, text in expected_files().items():
        data = text.encode('utf-8')
        if not path.is_file() or path.read_bytes() != data:
            changed.append(path.relative_to(PROJECT).as_posix())
            if not args.check:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(data)
    print(encoded({'status': 'FAIL' if args.check and changed else 'SOURCE_SYNC_PASS',
                   'changed': changed, 'production_execution': 'NOT_RUN'}).rstrip())
    return int(args.check and bool(changed))


if __name__ == '__main__':
    raise SystemExit(main())
