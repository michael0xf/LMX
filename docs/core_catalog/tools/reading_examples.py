"""Short, source-linked LMX illustrations embedded in the reading chapters."""
from __future__ import annotations

from functools import lru_cache
from pathlib import Path
import re

from implementation_help import source_viewer_url


@lru_cache(maxsize=256)
def _source_lines(path):
    return Path(path).read_text(encoding='utf-8').splitlines()


def validate_examples(topic, ident, root):
    examples = topic.get('examples', ())
    if len(examples) < 3:
        raise ValueError('A reading topic needs three short LMX examples: ' + ident)
    identifiers = set()
    for row in examples:
        if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', row.get('id', '')):
            raise ValueError('Invalid example identifier: ' + ident)
        if row['id'] in identifiers:
            raise ValueError('Duplicate reading example: ' + ident + '/' + row['id'])
        identifiers.add(row['id'])
        if not 0 <= row.get('after_section', -1) < len(topic['sections']):
            raise ValueError('Example has no explanation section: ' + ident)
        for field in ('title', 'lead', 'explanation'):
            for language in ('en', 'ru'):
                if not row.get(field, {}).get(language, '').strip():
                    raise ValueError('Incomplete example prose: ' + ident + '/' + field)
        code = row.get('code', '')
        if not isinstance(code, str) or not code.strip() or '```' in code:
            raise ValueError('Missing or malformed LMX snippet: ' + ident)
        if len(code.splitlines()) > 28:
            raise ValueError('A reading example has grown beyond a short illustration: ' + ident)
        if not row.get('sources'):
            raise ValueError('An example needs an inspectable source: ' + ident)
        for source in [*row.get('sources', ()), *row.get('uses', ())]:
            relative = Path(source.get('path', ''))
            if relative.is_absolute() or '..' in relative.parts or not (root / relative).is_file():
                raise ValueError('Example source is not in the repository: ' + repr(source))
            lines = _source_lines(str(root / relative))
            if not isinstance(source.get('line'), int) or not 1 <= source['line'] <= len(lines):
                raise ValueError('Example source line does not exist: ' + repr(source))
    paired = [figure.get('example_id') for figure in topic['figures'] if figure.get('example_id')]
    if set(paired) != identifiers or len(paired) != len(set(paired)):
        raise ValueError('Each LMX example needs its own explanatory figure: ' + ident)
    positions = {row['id']: row['after_section'] for row in examples}
    for figure in topic['figures']:
        if figure.get('example_id') and figure['after_section'] != positions[figure['example_id']]:
            raise ValueError('An example and its figure must explain the same section: ' + ident)
    return len(examples)


def render_example(row, document, language):
    def label(value):
        return re.sub(r'([\\`*_\[\]<>!])', r'\\\1', str(value))

    lines = ['<a id="reading-example-' + row['id'] + '"></a>', '',
             '### ' + row['title'][language].strip(), '', row['lead'][language].strip(), '',
             '```lmx', row['code'].strip('\n'), '```', '', row['explanation'][language].strip(), '']
    references = []
    seen = set()
    for source in [*row.get('sources', ()), *row.get('uses', ())]:
        key = (source['path'], source['line'])
        if key in seen:
            continue
        seen.add(key)
        caption = source.get('symbol') or Path(source['path']).name
        url = source_viewer_url(source['path'], source['line'], document, language)
        references.append('[' + label(caption) + '](' + url + ')')
    lines += [('Пример и операции: ' if language == 'ru' else 'Example and operations: ')
              + ' · '.join(references) + '.', '']
    return lines
