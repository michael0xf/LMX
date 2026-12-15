"""Small, captionless topic scenes for the curious-reading contents page.

These are original vector drawings of recognisable objects, with the same
sampled palette as the teaching diagrams. Accessible titles remain available
without adding visible labels. The original CC0 character sprites are embedded.
"""
from __future__ import annotations

from html import escape
import json

from reading_art_assets import get_creatures


PALETTE = {'canvas': '#7ca5ca', 'teal': '#61bbcb', 'gold': '#e7bb5f',
           'sage': '#a2c893', 'lavender': '#b79ad4', 'ink': '#0e1a2d'}
TEASERS = {
    'systems': {'topic': 'memory', 'size': (250, 156),
                'ru': 'Memory: блоки данных и свободные ячейки',
                'en': 'Memory: data blocks and spare cells'},
    'text': {'topic': 'pdf-print', 'size': (214, 160),
             'ru': 'Страница с текстом, vector graphics и маленьким изображением',
             'en': 'A page with text, vector graphics and a small image'},
    'data': {'topic': 'archives', 'size': (236, 164),
             'ru': 'Archive: файлы внутри коробки с застёжкой',
             'en': 'An archive: files inside a zipped box'},
    'networks': {'topic': 'mqtt', 'size': (260, 164),
                 'ru': 'MQTT: sensor отправляет сообщение через broker',
                 'en': 'MQTT: a sensor sends a message through a broker'},
    'graphics': {'topic': 'tilemaps', 'size': (238, 172),
                 'ru': 'Tile map: игровой остров из повторяющихся клеток',
                 'en': 'A tile map: a game island made from reusable cells'},
    'signals': {'topic': 'music-synthesis', 'size': (234, 154),
                'ru': 'Клавиши, нота и звук из динамика',
                'en': 'Piano keys, a note and sound from a speaker'},
    'math': {'topic': 'splines', 'size': (246, 160),
             'ru': 'Spline: плавная кривая и точки управления',
             'en': 'A spline: a smooth curve and its control points'},
    'science': {'topic': 'astronomy', 'size': (244, 164),
                'ru': 'Телескоп, Земля и наблюдаемая звезда',
                'en': 'A telescope, Earth and the observed star'},
}


def image_name(category):
    return 'index-' + category + '.svg'


def render_teaser(category):
    """Render one language-neutral scene at its native display dimensions."""
    spec = TEASERS[category]
    width, height = spec['size']
    ink = PALETTE['ink']
    parts = []

    def rect(x, y, w, h, colour, radius=7):
        parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" '
                     f'fill="{PALETTE.get(colour, colour)}" stroke="{ink}" stroke-width="3"/>')

    def path(d, colour='none', stroke=ink, thickness=3):
        parts.append(f'<path d="{d}" fill="{PALETTE.get(colour, colour)}" '
                     f'stroke="{stroke}" stroke-width="{thickness}" stroke-linecap="round" '
                     'stroke-linejoin="round"/>')

    def circle(x, y, r, colour):
        parts.append(f'<circle cx="{x}" cy="{y}" r="{r}" '
                     f'fill="{PALETTE.get(colour, colour)}" stroke="{ink}" stroke-width="3"/>')

    if category == 'systems':
        rect(29, 58, 192, 54, 'sage')
        for x in (43, 84, 125, 166):
            rect(x, 69, 29, 29, 'ink', 4)
        for x in range(43, 210, 13):
            path(f'M{x} 113v10', stroke=PALETTE['gold'], thickness=7)
        rect(52, 20, 27, 25, 'gold', 5)
        rect(105, 20, 27, 25, 'teal', 5)
        path('M80 32H98M92 26l6 6-6 6')
        positions = [(13, 15), (209, 18)]
    elif category == 'text':
        path('M49 18h92l24 24v94H49Z', 'gold')
        path('M141 18v24h24')
        for y, stop in ((48, 121), (60, 143), (72, 112)):
            path(f'M64 {y}H{stop}', thickness=4)
        path('M64 118l20-30 20 30Z', 'lavender')
        rect(115, 86, 36, 32, 'teal', 2)
        path('M118 114l10-14 9 8 11-16', 'sage')
        positions = [(13, 111), (177, 24), (170, 114)]
    elif category == 'data':
        rect(58, 59, 115, 78, 'gold')
        path('M58 60l-15-21h105l25 21', 'sage')
        path('M58 60l-14 25 114 1 15-26', 'teal')
        for x, y in ((75, 22), (101, 15), (127, 25)):
            rect(x, y, 28, 40, 'lavender', 3)
            path(f'M{x+7} {y+12}h13M{x+7} {y+21}h10', thickness=2)
        path('M117 88v33', thickness=4)
        for y in (91, 99, 107):
            path(f'M112 {y}h10', stroke=PALETTE['canvas'], thickness=3)
        rect(112, 118, 10, 12, 'sage', 3)
        positions = [(16, 101), (191, 105)]
    elif category == 'networks':
        rect(99, 64, 65, 37, 'lavender')
        path('M109 64V42M155 64V42', thickness=4)
        for x in (113, 128, 143):
            circle(x, 84, 3, 'gold')
        rect(28, 44, 31, 67, 'sage', 12)
        path('M44 54v36', stroke=PALETTE['gold'], thickness=6)
        circle(44, 95, 7, 'gold')
        circle(211, 65, 17, 'gold')
        path('M203 83v13h16V83M204 101h14')
        path('M65 75H89M82 69l7 6-7 6M171 75h17M181 69l7 6-7 6')
        positions = [(15, 122), (119, 122), (225, 121)]
    elif category == 'graphics':
        for row in range(3):
            for col in range(5):
                colour = ('teal' if col in (0, 4) or (row == 2 and col == 1)
                          else 'gold' if col == 2 else 'sage')
                rect(29+col*35, 30+row*32, 35, 32, colour, 1)
        path('M144 59v28', thickness=6)
        circle(144, 51, 13, 'sage')
        rect(92, 134, 26, 24, 'sage', 2)
        positions = [(15, 135), (190, 134)]
    elif category == 'signals':
        for x in range(32, 132, 20):
            rect(x, 70, 20, 57, 'gold', 2)
        for x in (46, 66, 106):
            rect(x, 70, 10, 31, 'ink', 2)
        rect(155, 66, 43, 59, 'lavender')
        circle(176, 96, 13, 'teal')
        path('M205 82q12 14 0 28M215 74q18 22 0 44')
        path('M96 49V25l26-7v25M96 25l26-7', thickness=4)
        circle(89, 49, 6, 'ink')
        circle(115, 43, 6, 'ink')
        positions = [(18, 20), (173, 20), (132, 124)]
    elif category == 'math':
        path('M30 115C45 27 95 28 119 82S178 145 217 56', stroke=PALETTE['gold'], thickness=18)
        path('M30 115C45 27 95 28 119 82S178 145 217 56', thickness=3)
        path('M59 61L59 30M119 82L145 51M194 100L213 125', thickness=2)
        for x, y in ((59, 30), (145, 51), (213, 125)):
            circle(x, y, 6, 'lavender')
        path('M14 130l11-4-5 12Z', 'gold')
        positions = [(15, 18), (154, 20)]
    elif category == 'science':
        circle(61, 101, 30, 'teal')
        path('M42 81l16-6 11 8-5 12-16 4-10-8ZM69 105l14 2-3 16-12 7-3-15Z', 'sage', thickness=2)
        path('M124 74l49-20 9 20-49 20Z', 'lavender')
        path('M153 88v32M153 103l-20 33M153 103l21 33', thickness=4)
        path('M196 20l4 10 11 1-8 7 2 11-9-6-10 6 3-11-9-7 11-1Z', 'gold')
        path('M186 56L193 50', thickness=2)
        positions = [(100, 115), (15, 20), (211, 114)]
    else:
        raise ValueError('Unknown reading teaser: ' + category)

    creatures = get_creatures('index:' + category, len(positions))
    metadata = []
    for item, (x, y) in zip(creatures, positions):
        h = 26
        w = round(h * item['width'] / item['height'], 2)
        parts.append(f'<image x="{x}" y="{y}" width="{w}" height="{h}" '
                     f'href="{item["data_uri"]}" data-creature-id="{item["id"]}" '
                     f'data-collection="{item["collection"]}"/>')
        metadata.append({'id': item['id'], 'collection': item['collection'], 'box': [x, y, w, h]})
    title = spec['en']
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc" '
            f'data-reading-art="teaser" data-topic="{spec["topic"]}">\n'
            f'<title id="title">{escape(title)}</title>\n'
            f'<desc id="desc">{escape(title + ". " + spec["ru"])}</desc>\n'
            '<metadata>' + escape(json.dumps({'creatures': metadata}, ensure_ascii=False)) + '</metadata>\n'
            f'<rect width="{width}" height="{height}" rx="16" fill="{PALETTE["canvas"]}"/>\n'
            + '\n'.join(parts) + '\n</svg>\n')
