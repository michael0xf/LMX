"""Measured, offline cartoon lettering for the reading illustrations.

The font size is a physical SVG/CSS pixel size.  Layout code may make a canvas
or a card larger, but it must never reduce these sizes to fit a label.  Every
SVG carries a small, deterministic subset of the bundled fonts, so Cyrillic
looks the same in an image element, an inline preview and an offline copy.

Nunito Black is distributed under the SIL Open Font License 1.1.  DejaVu's
separately licensed symbol subset supplies arrows and the dotted combining
circle; it is not used as an alternative style for Cyrillic letters.
"""
from __future__ import annotations

import base64
from functools import lru_cache
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import re
import unicodedata

from fontTools import subset
from fontTools.ttLib import TTFont


# Authored diagram coordinates and exceptional letter specimens use the
# original design units.  The article renderer converts them once to these
# smaller physical font sizes; no SVG/CSS transform scales the text later.
DESIGN_BODY_SIZE = 28
DESIGN_TITLE_SIZE = 36
ART_SCALE = .75
BODY_SIZE = DESIGN_BODY_SIZE * ART_SCALE
TITLE_SIZE = DESIGN_TITLE_SIZE * ART_SCALE
LINE_HEIGHT = 1.22
FONT_ROOT = Path(__file__).with_name('reading_art_fonts')
FONT_FILES = {
    'cartoon': FONT_ROOT / 'Nunito-Black.ttf',
    'symbols': FONT_ROOT / 'DejaVuSans-Symbols.ttf',
}


@lru_cache(maxsize=2)
def _font(which):
    return TTFont(FONT_FILES[which], recalcTimestamp=False)


@lru_cache(maxsize=2)
def _cmap(which):
    return _font(which).getBestCmap()


@lru_cache(maxsize=4096)
def text_runs(value):
    """Return (text, font key) runs, keeping combining marks with their base."""
    clusters = []
    for char in unicodedata.normalize('NFC', str(value)):
        if unicodedata.combining(char) and clusters:
            clusters[-1] += char
        else:
            clusters.append(char)
    runs = []
    for cluster in clusters:
        which = ('cartoon' if all(ord(c) in _cmap('cartoon') for c in cluster)
                 else 'symbols')
        missing = [c for c in cluster if ord(c) not in _cmap(which)]
        if missing:
            raise ValueError('Uncovered illustration glyphs: ' + ', '.join(
                f'U+{ord(c):04X} {c!r}' for c in missing))
        if runs and runs[-1][1] == which:
            runs[-1] = (runs[-1][0] + cluster, which)
        else:
            runs.append((cluster, which))
    return tuple(runs)


@lru_cache(maxsize=4096)
def _glyph(which, char):
    font = _font(which)
    name = _cmap(which)[ord(char)]
    advance = font['hmtx'][name][0]
    shape = font['glyf'][name]
    bounds = ((shape.xMin, shape.yMin, shape.xMax, shape.yMax)
              if hasattr(shape, 'xMin') else None)
    return advance, bounds, font['head'].unitsPerEm


@lru_cache(maxsize=16384)
def line_metrics(value, size=BODY_SIZE):
    """Return exact advances and a conservative ink box relative to baseline.

    Kerning and discretionary ligatures are disabled in the emitted SVG, so
    these advances also describe the browser's line widths.  The two-pixel
    allowance covers anti-aliasing at rounded letter edges.
    """
    cursor = 0.0
    boxes = []
    for run, which in text_runs(str(value)):
        for char in run:
            advance, bounds, units = _glyph(which, char)
            factor = size / units
            if bounds:
                x0, y0, x1, y1 = bounds
                boxes.append((cursor + x0 * factor, -y1 * factor,
                              cursor + x1 * factor, -y0 * factor))
            cursor += advance * factor
    if not boxes:
        return {'advance': cursor, 'box': (0.0, 0.0, cursor, 0.0)}
    return {'advance': cursor,
            'box': (min(b[0] for b in boxes) - 1,
                    min(b[1] for b in boxes) - 1,
                    max(b[2] for b in boxes) + 1,
                    max(b[3] for b in boxes) + 1)}


def measure_text(value, size=BODY_SIZE):
    metrics = line_metrics(str(value), size)
    left, _, right, _ = metrics['box']
    return max(metrics['advance'], right) - min(0, left)


@lru_cache(maxsize=4096)
def _glyph_control_points(which, char):
    font = _font(which)
    shape = font['glyf'][_cmap(which)[ord(char)]]
    coordinates, _, _ = shape.getCoordinates(font['glyf'])
    return tuple(coordinates)


@lru_cache(maxsize=4096)
def line_control_points(value, size=BODY_SIZE):
    """Return the glyph control hull relative to a line's left baseline.

    Every quadratic outline stays in the convex hull of its control points.
    Testing this hull against a round card is conservative, without treating
    the empty corners of a rectangular ink box as parts of a letter.
    """
    cursor = 0.0
    result = []
    for run, which in text_runs(str(value)):
        for char in run:
            advance, _, units = _glyph(which, char)
            factor = size/units
            result.extend((cursor+x*factor, -y*factor)
                          for x,y in _glyph_control_points(which,char))
            cursor += advance*factor
    return tuple(result)


def wrap_text(value, width, size=BODY_SIZE):
    """Wrap at spaces using the font's actual widths, without changing size.

    An indivisible word remains intact, even when it is wider than ``width``.
    That is a layout constraint for the caller to solve by growing the card.
    """
    lines = []
    for paragraph in str(value).split('\n'):
        words = re.findall(r'\S+', paragraph)
        if not words:
            lines.append('')
            continue
        current = words[0]
        for word in words[1:]:
            candidate = current + ' ' + word
            if measure_text(candidate, size) <= width:
                current = candidate
            else:
                lines.append(current)
                current = word
        lines.append(current)
    return lines or ['']


@lru_cache(maxsize=512)
def _subset_font(which, characters):
    font = TTFont(FONT_FILES[which], recalcTimestamp=False)
    options = subset.Options()
    options.recalc_timestamp = False
    options.name_IDs = [0, 1, 2, 3, 4, 5, 6, 13, 14]
    options.name_languages = ['*']
    options.layout_features = ['mark', 'mkmk']
    # WOFF uses the standard-library zlib encoder.  Rebuilds do not depend on
    # a platform-specific Brotli extension, and every output is reproducible.
    subsetter = subset.Subsetter(options=options)
    subsetter.populate(text=characters)
    subsetter.subset(font)
    font.flavor = 'woff'
    output = BytesIO()
    font.save(output, reorderTables=True)
    return output.getvalue()


def font_bundle(texts):
    """Return embedded CSS and a CSS-ready family stack for these strings.

    Public keys: ``css``, ``family``, ``cartoon_family``, ``fallback_family``,
    ``font_bytes``, ``glyph_count``, ``font_keys``. Unique family names make several inline
    SVGs safe on one page, even when their subsets contain different letters.
    """
    if isinstance(texts, str):
        texts = [texts]
    characters = {'cartoon': set(), 'symbols': set()}
    for value in texts:
        for run, which in text_runs(str(value).replace('\n', ' ')):
            characters[which].update(run)
    signature = sha256(''.join(''.join(sorted(characters[k]))
                               for k in ('cartoon', 'symbols')).encode()).hexdigest()[:12]
    families = {'cartoon': 'LMXCartoon-' + signature,
                'symbols': 'LMXSymbols-' + signature}
    css = []
    byte_count = 0
    for which in ('cartoon', 'symbols'):
        if not characters[which]:
            continue
        binary = _subset_font(which, ''.join(sorted(characters[which])))
        byte_count += len(binary)
        data = base64.b64encode(binary).decode('ascii')
        css.append('@font-face{font-family:"' + families[which] + '";'
                   'src:url(data:font/woff;base64,' + data + ') format("woff");'
                   'font-style:normal;font-weight:400;font-display:block;}')
    return {'css': '\n'.join(css),
            'family': f'"{families["cartoon"]}","{families["symbols"]}",sans-serif',
            'cartoon_family': families['cartoon'],
            'fallback_family': families['symbols'],
            'font_keys': tuple(key for key in ('cartoon', 'symbols') if characters[key]),
            'font_bytes': byte_count,
            'glyph_count': sum(map(len, characters.values()))}


def font_provenance(font_keys=('cartoon', 'symbols')):
    """Carry full licence text only for font subsets embedded in this SVG."""
    keys = set(font_keys)
    if keys - set(FONT_FILES):
        raise ValueError('Unknown reading font in provenance')
    records = [
        {'name': 'Nunito Black (weight 1000)', 'license': 'SIL Open Font License 1.1',
         'license_url': 'https://openfontlicense.org/open-font-license-official-text/',
         'source': 'https://github.com/google/fonts/tree/main/ofl/nunito',
         'license_text': (FONT_ROOT / 'Nunito-OFL.txt').read_text()},
        {'name': 'DejaVu Sans (symbol subset)', 'license': 'Bitstream Vera / DejaVu',
         'license_url': 'https://dejavu-fonts.github.io/License.html',
         'source': 'https://dejavu-fonts.github.io/',
         'license_text': (FONT_ROOT / 'DejaVuSans-LICENSE.txt').read_text()},
    ]
    return [row for key, row in zip(('cartoon', 'symbols'), records) if key in keys]
