"""Preserved half-size copies of teaching figures for the reading contents.

The SVG payload is kept byte for byte. Only its root display dimensions and
explicit provenance attributes change; the original viewBox, lettering,
geometry and characters are retained. Approved originals are pinned separately
so reducing topic lettering does not shrink the existing index miniatures.
No separate symbolic teaser is drawn.
"""
from __future__ import annotations

from html import escape
import hashlib
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET


PROTOTYPE_ROOT = Path('docs/core_catalog/reading/index-prototypes')


TEASERS = {
    'systems': {'topic': 'arrays-lists', 'figure': 1, 'scale': .5,
                'ru': 'Array: у каждого элемента есть номер',
                'en': 'An array: each element has an index'},
    'text': {'topic': 'binary-messages', 'figure': 2, 'scale': .5,
             'ru': 'Границы полей в binary message',
             'en': 'Field boundaries in a binary message'},
    'data': {'topic': 'scientific-arrays', 'figure': 2, 'scale': .5,
             'ru': 'Чтение dataset отдельными chunks',
             'en': 'Reading a dataset in chunks'},
    'networks': {'topic': 'hash-authentication', 'figure': 1, 'scale': .5,
                 'ru': 'Одинаковые данные дают одинаковый digest',
                 'en': 'Equal data produces the same digest'},
    'graphics': {'topic': 'pixels', 'figure': 1, 'scale': .5,
                 'ru': 'Изображение складывается из pixels',
                 'en': 'Pixels form an image'},
    'signals': {'topic': 'digital-audio', 'figure': 1, 'scale': .5,
                'ru': 'Волна и её samples',
                'en': 'A wave and its samples'},
    'math': {'topic': 'big-integers', 'figure': 1, 'scale': .5,
             'ru': 'Части большого числа',
             'en': 'The parts of a large integer'},
    'science': {'topic': 'geodesy', 'figure': 1, 'scale': .5,
                'ru': 'Путь по поверхности планеты',
                'en': 'A path along a planet surface'},
}


def image_name(category, language='ru'):
    return f'index-{category}.{language}.svg'


def source_name(category, language):
    row = TEASERS[category]
    return f"{row['topic']}-{row['figure']}.{language}.svg"


def display_size(svg):
    root = ET.fromstring(svg)
    return float(root.get('width')), float(root.get('height'))


def load_index_prototype(root, category, language):
    """Return the approved full-size original, checking both original and copy."""
    directory = Path(root) / PROTOTYPE_ROOT
    manifest = json.loads((directory / 'manifest.json').read_bytes())
    if manifest.get('format') != 'lmx.reading-index-prototypes.v1':
        raise ValueError('Unknown reading index prototype format')
    matches = [row for row in manifest['prototypes']
               if row['category'] == category and row['language'] == language]
    if len(matches) != 1:
        raise ValueError('Missing or repeated index prototype: '+category+'.'+language)
    row = matches[0]
    if (row['file'] != source_name(category, language)
            or row['source'] != 'html/reading/images/'+source_name(category, language)
            or row['preview'] != 'html/reading/images/'+image_name(category, language)
            or row['scale'] != TEASERS[category]['scale']):
        raise ValueError('Index prototype provenance differs: '+category+'.'+language)
    source = (directory / row['file']).read_bytes()
    if hashlib.sha256(source).hexdigest() != row['source_sha256']:
        raise ValueError('Approved index prototype bytes changed: '+row['file'])
    preview = render_teaser(category, language, source).encode()
    if (hashlib.sha256(preview).hexdigest() != row['preview_sha256']
            or display_size(preview) != (row['width'], row['height'])):
        raise ValueError('Approved index miniature changed: '+row['preview'])
    return source


def render_teaser(category, language, source_svg):
    """Copy the chosen localized figure at exactly half its native size."""
    spec = TEASERS[category]
    source = source_svg.decode() if isinstance(source_svg, bytes) else source_svg
    width, height = display_size(source)
    match = re.search(r'<svg\b[^>]*>', source)
    if match is None:
        raise ValueError('The chosen teaching figure is not an SVG')
    opening = match[0]
    for name, value in (('width', width * spec['scale']), ('height', height * spec['scale'])):
        opening, count = re.subn(r'\b' + name + r'="[^"]*"', f'{name}="{value:g}"', opening, count=1)
        if count != 1:
            raise ValueError('The source figure has no explicit display size')
    opening = re.sub(r'\sdata-reading-art="[^"]*"', '', opening)
    opening = opening[:-1] + (' data-reading-art="topic-preview"'
        f' data-preview-of="{escape(source_name(category, language), quote=True)}"'
        f' data-preview-scale="{spec["scale"]:g}">')
    return source[:match.start()] + opening + source[match.end():]


def validate_teaser(svg, original, category, language):
    """Require an exact, uncropped copy, including every explanatory label."""
    text = svg.decode() if isinstance(svg, bytes) else svg
    expected = render_teaser(category, language, original)
    if text != expected:
        raise ValueError('The index preview differs from its actual teaching figure: ' + category)
    width, height = display_size(text)
    return {'source': source_name(category, language), 'scale': TEASERS[category]['scale'],
            'width': width, 'height': height, 'exact_figure_copy': True}
