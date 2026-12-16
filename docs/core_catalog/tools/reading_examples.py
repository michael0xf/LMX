"""Inline LMX illustrations with internal API provenance for reading chapters."""
from __future__ import annotations

from functools import lru_cache
from pathlib import Path
import re
from urllib.parse import parse_qs, unquote, urlsplit

from implementation_help import source_viewer_url
from package_notation import PACKAGE_ROOTS, package_code


_ADAPTER_SOURCE = re.compile(
    r'(?:^|/)docs/core_catalog/bindings/(?:[^/]+/)*[^/]+\.(?:lm[123]|lmx)$')


def is_adapter_source_url(url):
    """Recognize declaration sources without hiding method-help backlinks.

    The retained context contains both source-viewer URLs and ordinary links.
    Match their target paths, never labels: an external article may legitimately
    contain ``Adapter`` in an API name.
    """
    target = urlsplit(url)
    paths = [target.path, *parse_qs(target.query).get('doc', ())]
    return any(_ADAPTER_SOURCE.search(unquote(path).replace('\\', '/'))
               for path in paths)


def full_example_sources(row):
    """Only complete example programs are useful optional reading links.

    ``sources`` and ``uses`` retain their source coordinates for editorial API
    review. Declaration links belong to that evidence, not the reading text.
    """
    result = []
    seen = set()
    for source in row.get('sources', ()):
        path = Path(source['path'])
        if path.parts[:3] != ('docs', 'core_catalog', 'examples') or path.suffix not in {'.lm2', '.lm3'}:
            continue
        key = (source['path'], source['line'])
        if key not in seen:
            seen.add(key)
            result.append(source)
    return result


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
        local_roots = row.get('local_roots', [])
        if not isinstance(local_roots, list) or any(name not in PACKAGE_ROOTS for name in local_roots):
            raise ValueError('Invalid local package-name shadow: ' + ident + '/' + row['id'])
        if package_code(code, local_roots=local_roots) != code:
            raise ValueError('Kernel package access needs a first dot: ' + ident + '/' + row['id'])
        if not row.get('sources'):
            raise ValueError('An example needs internal source provenance: ' + ident)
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
    for source in full_example_sources(row):
        caption = Path(source['path']).name
        url = source_viewer_url(source['path'], source['line'], document, language)
        references.append('[' + label(caption) + '](' + url + ')')
    if references:
        lines += [('Полный пример: ' if language == 'ru' else 'Full example: ')
                  + ' · '.join(references) + '.', '']
    return lines
