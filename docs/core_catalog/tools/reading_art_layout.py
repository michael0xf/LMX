"""Content-sized, fixed-letter SVG layout for the reading illustrations."""
from __future__ import annotations

from hashlib import sha256
from html import escape
import json
import math

from reading_art_assets import get_creatures
from reading_art_typography import (
    ART_SCALE, DESIGN_BODY_SIZE, BODY_SIZE, TITLE_SIZE, LINE_HEIGHT,
    font_bundle, font_provenance,
    line_control_points, line_metrics, measure_text, text_runs, wrap_text,
)


# Flat-region colours sampled from the author's approved cartoon mockup.
INK = '#0e1a2d'
PAPER = '#7ca5ca'
BLANK = '#bed3e4'
COLORS = ('#61bbcb', '#e7bb5f', '#a2c893', '#b79ad4')
TEXT_COLORS = dict(zip(COLORS, ('#0c2f3c', '#402239', '#173727', '#311c40')))
TEXT_COLORS[INK] = BLANK
STROKES = dict(zip(COLORS, ('#245776', '#79521c', '#285a3b', '#613b7b')))
TRACE_COLORS = {
    '#225f95': '#245776', '#1f5e84': '#245776', '#a23547': '#613b7b',
    '#9b541f': '#79521c', '#536f88': '#3b5d79', '#62778b': '#456783',
    '#50677d': '#456783', '#465f76': '#3b5d79', '#4e705f': '#285a3b',
}


def _number(value):
    return f'{value:.2f}'.rstrip('0').rstrip('.') or '0'


def _bounds(boxes):
    return (min(b[0] for b in boxes), min(b[1] for b in boxes),
            max(b[2] for b in boxes), max(b[3] for b in boxes))


def _expand(box, amount):
    x0, y0, x1, y1 = box
    return x0 - amount, y0 - amount, x1 + amount, y1 + amount


def _intersects(a, b, gap=0):
    return (a[0] < b[2] + gap and b[0] < a[2] + gap and
            a[1] < b[3] + gap and b[1] < a[3] + gap)


def _inside(inner, outer, padding=0):
    return (inner[0] >= outer[0] + padding and inner[1] >= outer[1] + padding and
            inner[2] <= outer[2] - padding and inner[3] <= outer[3] - padding)


def _point_in_polygon(x, y, points):
    inside = False
    previous = points[-1]
    for current in points:
        x0, y0 = previous
        x1, y1 = current
        if (y0 > y) != (y1 > y) and x < (x1-x0) * (y-y0) / (y1-y0) + x0:
            inside = not inside
        previous = current
    return inside


class Drawing:
    """Record semantic primitives, measure labels, then allocate their canvas.

    Legacy diagram coordinates describe relationships, not a fixed output
    resolution.  Article text and strokes use the compact physical sizes;
    geometry starts at the same 75 percent scale and grows only as needed to
    accommodate every label.  Decorations keep their original pixel sizes.
    The final canvas follows the actual occupied bounds.
    """

    def __init__(self, title, description, kind='', *, seed='', creature_count=None):
        self.title = str(title)
        self.description = str(description)
        self.kind = kind
        self.seed = str(seed or title)
        self.creature_count = (2 + sha256(self.seed.encode()).digest()[0] % 6
                               if creature_count is None else creature_count)
        if not isinstance(self.creature_count, int) or not 2 <= self.creature_count <= 7:
            raise ValueError('A reading illustration needs two to seven creatures')
        self.operations = []
        self.shapes = []
        self.texts = []
        self.text_measures = [(self.title, TITLE_SIZE)]
        self.axis_count = 0
        self.circle_count = 0
        self.minimum_scale = .60
        self.report = None
        self._finished = None

    def _shape(self, operation):
        operation['id'] = 'shape-' + str(len(self.shapes))
        self.shapes.append(operation)
        self.operations.append(operation)
        return operation

    def text(self, x, y, value, *, width=200, size=DESIGN_BODY_SIZE, max_lines=3,
             color=None, middle=False, height=None, _container=None):
        size = max(DESIGN_BODY_SIZE, size) * ART_SCALE
        operation = {'type': 'text', 'id': 'label-' + str(len(self.texts)),
                     'x': x, 'y': y, 'text': str(value), 'width': width,
                     'size': size, 'max_lines': max_lines, 'color': color,
                     'middle': middle, 'height': height, 'container': _container,
                     'role': 'specimen' if size > TITLE_SIZE else 'body'}
        # Some precise diagrams draw a cell and then its value separately.
        # Recognise their cards as well as their background colour.  A long
        # annotation crossing a narrow wall is not a caption for that wall.
        if _container is None:
            for shape in reversed(self.shapes):
                if shape.get('fill', 'none') == 'none':
                    continue
                if self._contains_point(shape, x, y):
                    operation['background_shape'] = shape
                    if shape['type'] == 'rect' and (width <= 2*shape['w'] or
                                                    operation['role'] == 'specimen'):
                        operation['container'] = shape
                        operation['inferred_container'] = True
                    elif (shape['type'] == 'circle' and width <= 2*shape['radius']
                          and math.hypot(x-shape['x'],y-shape['y']) <= shape['radius']/2):
                        # A node value belongs to its round panel.  Labels on
                        # a clock face retain their separate authored places.
                        operation['container'] = shape
                        operation['inferred_container'] = True
                    elif shape['type'] == 'rect':
                        panels = sorted((row for row in self.shapes
                                         if row['type'] == 'rect' and row['fill'] == shape['fill']
                                         and row['y'] == shape['y'] and row['h'] == shape['h']
                                         and row['x'] < x+width/2 and row['x']+row['w'] > x-width/2),
                                        key=lambda row: row['x'])
                        if len(panels)>1 and all(
                                b['x']-a['x']-a['w'] <= max(8,min(a['w'],b['w'])*.15)
                                for a,b in zip(panels,panels[1:])):
                            operation['role'] = 'annotation'
                            operation['annotation_panels'] = panels
                            operation['annotation_reason'] = 'Label spans adjacent cells of one highlighted band.'
                    break
        else:
            operation['background_shape'] = _container
        self.texts.append(operation)
        self.text_measures.append((str(value), size))
        self.operations.append(operation)

    def line(self, x1, y1, x2, y2, *, arrow=False, color=INK, width=6, dash=False):
        return self._shape({'type': 'line', 'x1': x1, 'y1': y1, 'x2': x2, 'y2': y2,
                            'arrow': arrow, 'color': color, 'width': width, 'dash': dash})

    def rect(self, x, y, w, h, fill, *, radius=15, stroke=INK, width=5):
        return self._shape({'type': 'rect', 'x': x, 'y': y, 'w': w, 'h': h,
                            'fill': fill, 'radius': radius, 'stroke': stroke, 'width': width})

    def circle(self, x, y, radius, fill, *, width=5):
        self.circle_count += 1
        return self._shape({'type': 'circle', 'x': x, 'y': y, 'radius': radius,
                            'fill': fill, 'stroke': INK, 'width': width})

    def ellipse(self, x, y, rx, ry, *, fill='none', width=4, stroke=INK):
        return self._shape({'type': 'ellipse', 'x': x, 'y': y, 'rx': rx, 'ry': ry,
                            'fill': fill, 'stroke': stroke, 'width': width})

    def path(self, points, *, color=INK, width=6, fill='none', close=False):
        return self._shape({'type': 'path', 'points': list(points), 'color': color,
                            'width': width, 'fill': fill, 'close': close})

    def label_box(self, x, y, w, h, label, fill):
        box = self.rect(x, y, w, h, fill, radius=20)
        self.text(x+w/2, y+h/2, label, width=w-24,
                  middle=True, height=h-18, _container=box)

    @staticmethod
    def _contains_point(shape, x, y):
        kind = shape['type']
        if kind == 'rect':
            return (shape['x'] < x < shape['x']+shape['w'] and
                    shape['y'] < y < shape['y']+shape['h'])
        if kind == 'circle':
            return math.hypot(x-shape['x'], y-shape['y']) < shape['radius']
        if kind == 'path' and shape.get('close'):
            return _point_in_polygon(x, y, shape['points'])
        return False

    @staticmethod
    def _shape_bounds(shape, scale):
        kind = shape['type']
        if kind == 'rect':
            box = (shape['x'], shape['y'], shape['x']+shape['w'], shape['y']+shape['h'])
        elif kind in {'circle', 'ellipse'}:
            rx = shape.get('rx', shape.get('radius'))
            ry = shape.get('ry', shape.get('radius'))
            box = (shape['x']-rx, shape['y']-ry, shape['x']+rx, shape['y']+ry)
        elif kind == 'line':
            box = (min(shape['x1'], shape['x2']), min(shape['y1'], shape['y2']),
                   max(shape['x1'], shape['x2']), max(shape['y1'], shape['y2']))
        else:
            box = _bounds([(x, y, x, y) for x, y in shape['points']])
        padding = max(shape.get('width', 0)/2, 12 if shape.get('arrow') else 0) * ART_SCALE
        return _expand(tuple(v * scale for v in box), padding)

    def _place_text(self, text, scale):
        size = text['size']
        container = text.get('container')
        round_card = container is not None and container['type'] == 'circle'
        available = text['width'] * scale
        padding = 10*ART_SCALE
        if container:
            if round_card:
                padding = container['width']*ART_SCALE/2+1
                available = 2*(container['radius']*scale-padding)
            elif text.get('inferred_container'):
                # Small numeric cells need a proportionate inset; a fixed
                # paragraph-card margin would enlarge their entire diagram.
                padding = min(padding, min(container['w'], container['h'])*scale*.08)
                siblings = [row for row in self.texts if row.get('container') is container]
                card_width = container['w']*scale-2*padding
                available = (min(available,card_width) if len(siblings)>1 else card_width)
            else:
                available = container['w'] * scale - 28*ART_SCALE
        lines = wrap_text(text['text'], max(1, available), size)
        x, baseline = text['x']*scale, text['y']*scale
        metrics = [line_metrics(line, size) for line in lines]
        line_height = size * LINE_HEIGHT
        relative = [(m['box'][0]-m['advance']/2, m['box'][1]+i*line_height,
                     m['box'][2]-m['advance']/2, m['box'][3]+i*line_height)
                    for i, m in enumerate(metrics)]
        ink = _bounds(relative)
        if text['middle']:
            baseline -= (ink[1]+ink[3])/2
        if round_card:
            x = container['x']*scale-(ink[0]+ink[2])/2
            baseline = container['y']*scale-(ink[1]+ink[3])/2
        annotation_panels = text.get('annotation_panels')
        if annotation_panels:
            panel = annotation_panels[0]
            baseline = (panel['y']+panel['h']/2)*scale-(ink[1]+ink[3])/2
        box = (ink[0]+x, ink[1]+baseline, ink[2]+x, ink[3]+baseline)
        fits = (len(lines) <= text['max_lines'] and
                max(measure_text(line, size) for line in lines) <= available+0.01)
        if annotation_panels:
            band = (min(panel['x'] for panel in annotation_panels)*scale,
                    annotation_panels[0]['y']*scale,
                    max(panel['x']+panel['w'] for panel in annotation_panels)*scale,
                    (annotation_panels[0]['y']+annotation_panels[0]['h'])*scale)
            fits = fits and _inside(box,band,2*ART_SCALE)
        card = None
        if container:
            if round_card:
                cx,cy,r = container['x']*scale,container['y']*scale,container['radius']*scale
                card = (cx-r,cy-r,cx+r,cy+r)
                fits = fits and all(
                    math.hypot(xx+x-metrics[i]['advance']/2-cx,
                               yy+baseline+i*line_height-cy) <= r-padding
                    for i,line in enumerate(lines) for xx,yy in line_control_points(line,size))
            else:
                card = (container['x']*scale, container['y']*scale,
                        (container['x']+container['w'])*scale,
                        (container['y']+container['h'])*scale)
            if text.get('inferred_container') and not round_card:
                # Authored baselines are retained whenever the entire ink
                # block fits.  Otherwise move it only as far as necessary;
                # centring each of several sibling captions would merge them.
                dx = max(card[0]+padding-box[0],
                         min(0, card[2]-padding-box[2]))
                dy = max(card[1]+padding-box[1],
                         min(0, card[3]-padding-box[3]))
                x += dx
                baseline += dy
                box = tuple(v+(dy if i%2 else dx) for i,v in enumerate(box))
            fits = fits and _inside(box, card, 0 if round_card else padding)
        background = text.get('background_shape')
        fill = background['fill'] if background else PAPER
        # Explicit ink still follows the card palette; coloured annotations
        # keep a deliberately specified accent.
        color = (TEXT_COLORS.get(fill, INK) if text['color'] in {None, INK}
                 else TRACE_COLORS.get(text['color'], text['color']))
        return {'source': text, 'id': text['id'], 'text': text['text'],
                'lines': lines, 'size': size, 'x': x, 'baseline': baseline,
                'line_height': line_height, 'box': box, 'color': color,
                'background': fill, 'fits': fits, 'role': text.get('role', 'body'),
                'container': container['id'] if container else None,
                'container_type': container['type'] if container else None,
                'container_box': card,
                'annotation_reason': text.get('annotation_reason'),
                'annotation_shapes': [panel['id'] for panel in annotation_panels] if annotation_panels else []}

    def _layout(self):
        # Uniform geometry scaling preserves circle/angle/plot meaning.  It is
        # independent of font sizes and is never applied to an SVG text group.
        scale = self.minimum_scale * ART_SCALE
        labels = []
        overlaps = []
        for step in range(137):
            scale = (self.minimum_scale + step*.025) * ART_SCALE
            labels = [self._place_text(t, scale) for t in self.texts]
            overlaps = [(a['id'], b['id']) for i, a in enumerate(labels)
                        for b in labels[i+1:] if _intersects(a['box'], b['box'], 5*ART_SCALE)]
            if all(label['fits'] for label in labels) and not overlaps:
                break
        else:
            raise ValueError(f'Cannot lay out {self.seed!r} at fixed text sizes: '
                             f'{[t["text"] for t in labels if not t["fits"]]}; {overlaps}')
        shapes = [self._shape_bounds(shape, scale) for shape in self.shapes]
        content = _bounds(shapes + [label['box'] for label in labels])
        # The teaching content is smaller, but the 30 px creatures still need
        # a full-sized outer margin when the diagram has no free inner space.
        margin = 54
        body_width = content[2]-content[0]
        width = max(420*ART_SCALE, math.ceil(body_width + margin*2))
        # A title can add height, or width for an indivisible long term.  Its
        # letter size remains 27 px, including the densest bilingual figures.
        title_width = max(measure_text(word, TITLE_SIZE) for word in self.title.split())
        width = max(width, math.ceil(title_width+margin*2))
        title_lines = wrap_text(self.title, width-80*ART_SCALE, TITLE_SIZE)
        title = {'type': 'text', 'id': 'heading', 'x': width/2, 'y': 0,
                 'text': self.title, 'width': width-80*ART_SCALE, 'size': TITLE_SIZE,
                 'max_lines': max(2, len(title_lines)), 'color': INK,
                 'middle': False, 'height': None, 'container': None, 'role': 'title'}
        heading = self._place_text(title, 1)
        heading_shift = 30*ART_SCALE-heading['box'][1]
        heading['baseline'] += heading_shift
        heading['box'] = tuple(v+heading_shift if i%2 else v
                               for i, v in enumerate(heading['box']))
        offset_x = (width-body_width)/2 - content[0]
        offset_y = heading['box'][3] + 48*ART_SCALE - content[1]
        height = math.ceil(content[3]+offset_y+margin)
        for label in labels:
            label['x'] += offset_x
            label['baseline'] += offset_y
            label['box'] = tuple(v+(offset_y if i%2 else offset_x)
                                 for i, v in enumerate(label['box']))
            if label['container_box'] is not None:
                label['container_box'] = tuple(v+(offset_y if i%2 else offset_x)
                                              for i,v in enumerate(label['container_box']))
        shapes = [tuple(v+(offset_y if i%2 else offset_x) for i, v in enumerate(box))
                  for box in shapes]
        occupied = shapes + [label['box'] for label in labels] + [heading['box']]
        # Alternative valid seeds can choose wider creatures, or seven rather
        # than two.  Keep their physical sizes: if necessary, extend only the
        # bottom whitespace in small steps.  The first successful placement
        # is unchanged; the bound allows a separate 30 px row per creature,
        # its 35 px separation, and the search grid's rounding allowance.
        content_height = height
        for extra_height in range(0, 72*self.creature_count+1, 6):
            height = content_height+extra_height
            creatures = self._creatures(width, height, occupied)
            if creatures is not None:
                break
        else:
            raise ValueError(f'No safe whitespace for creatures in {self.seed}')
        return scale, offset_x, offset_y, width, height, [heading]+labels, shapes, creatures

    def _creatures(self, width, height, occupied):
        assets = get_creatures(self.seed, self.creature_count)
        placed = []
        for asset in assets:
            h = 30.0
            w = h * asset['width']/asset['height']
            # Search actual free space, including the dedicated outer margin.
            # Farthest-point placement spreads accents around the picture;
            # it cannot form a decorative row across the teaching diagram.
            candidates = []
            ys = sorted(set(range(14, max(15, int(height-h-13)), 18)) |
                        {14, (height-h)/2, height-h-14})
            xs = sorted(set(range(14, max(15, int(width-w-13)), 18)) |
                        {14, (width-w)/2, width-w-14})
            for yi in ys:
                for xi in xs:
                    box = (xi, yi, xi+w, yi+h)
                    if any(_intersects(box, other, 10) for other in occupied):
                        continue
                    if any(_intersects(box, other['box'], 35) for other in placed):
                        continue
                    cx, cy = (xi+w/2)/width, (yi+h/2)/height
                    if placed:
                        distance = min((cx-(p['box'][0]+p['box'][2])/2/width)**2 +
                                       (cy-(p['box'][1]+p['box'][3])/2/height)**2
                                       for p in placed)
                    else:
                        # Start beside the upper diagram, leaving the heading
                        # as the focal point and the second accent far away.
                        distance = -((cx-.07)**2+(cy-.34)**2)
                    edge = min(cx, 1-cx, cy, 1-cy)
                    candidates.append((distance + edge*.035, box))
            if not candidates:
                return None
            _, box = max(candidates, key=lambda item: item[0])
            placed.append({**asset, 'box': box})
        return placed

    @staticmethod
    def _render_text(label, bundle):
        attributes = (f'data-label-id="{label["id"]}" '
                      f'data-text-role="{label["role"]}" '
                      f'aria-label="{escape(label["text"], quote=True)}" '
                      f'data-box="{",".join(_number(v) for v in label["box"])}" '
                      f'data-background="{label["background"]}" '
                      f'font-size="{_number(label["size"])}" fill="{label["color"]}" '
                      'text-anchor="middle"')
        if label['container'] is not None:
            attributes += (f' data-container-id="{label["container"]}" '
                           f'data-container-type="{label["container_type"]}" '
                           'data-container-box="' + ','.join(_number(v) for v in label['container_box']) + '"')
        if label['annotation_reason']:
            attributes += (f' data-annotation-reason="{escape(label["annotation_reason"],quote=True)}" '
                           f'data-annotation-shapes="{" ".join(label["annotation_shapes"])}"')
        parts = ['<text ' + attributes + '>']
        for i, line in enumerate(label['lines']):
            baseline = label['baseline'] + i*label['line_height']
            parts.append(f'<tspan x="{_number(label["x"])}" y="{_number(baseline)}">')
            for run, which in text_runs(line):
                if which == 'symbols':
                    parts.append('<tspan font-family="' + bundle['fallback_family'] + '">' +
                                 escape(run) + '</tspan>')
                else:
                    parts.append(escape(run))
            parts.append('</tspan>')
        parts.append('</text>')
        return ''.join(parts)

    @staticmethod
    def _render_shape(shape, scale, ox, oy):
        def x(value): return _number(value*scale+ox)
        def y(value): return _number(value*scale+oy)
        def length(value): return _number(value*scale)
        kind = shape['type']
        width = shape['width'] * ART_SCALE
        stroke = shape.get('stroke', shape.get('color', INK))
        stroke = TRACE_COLORS.get(STROKES.get(stroke, stroke), STROKES.get(stroke, stroke))
        common = (f'data-shape-id="{shape["id"]}" '
                  f'stroke="{stroke}" stroke-width="{_number(width)}"')
        if kind == 'rect':
            radius = min(shape['radius']*ART_SCALE, shape['w']*scale/3, shape['h']*scale/3)
            return (f'<rect x="{x(shape["x"])}" y="{y(shape["y"])}" '
                    f'width="{length(shape["w"])}" height="{length(shape["h"])}" '
                    f'rx="{_number(radius)}" fill="{shape["fill"]}" {common}/>')
        if kind == 'circle':
            return (f'<circle cx="{x(shape["x"])}" cy="{y(shape["y"])}" '
                    f'r="{length(shape["radius"])}" fill="{shape["fill"]}" {common}/>')
        if kind == 'ellipse':
            return (f'<ellipse cx="{x(shape["x"])}" cy="{y(shape["y"])}" '
                    f'rx="{length(shape["rx"])}" ry="{length(shape["ry"])}" '
                    f'fill="{shape["fill"]}" {common}/>')
        if kind == 'path':
            path = 'M ' + ' L '.join(x(xx)+' '+y(yy) for xx, yy in shape['points'])
            if shape['close']:
                path += ' Z'
            return f'<path d="{path}" fill="{shape["fill"]}" {common}/>'
        dash = ' stroke-dasharray="6 7.5"' if shape['dash'] else ''
        result = (f'<line x1="{x(shape["x1"])}" y1="{y(shape["y1"])}" '
                  f'x2="{x(shape["x2"])}" y2="{y(shape["y2"])}" {common}{dash}/>')
        if shape['arrow']:
            angle = math.atan2(shape['y2']-shape['y1'], shape['x2']-shape['x1'])
            tip_x, tip_y = shape['x2']*scale+ox, shape['y2']*scale+oy
            reach = max(10*ART_SCALE, width*2.2)
            points = [(tip_x-reach*math.cos(angle-.58), tip_y-reach*math.sin(angle-.58)),
                      (tip_x, tip_y),
                      (tip_x-reach*math.cos(angle+.58), tip_y-reach*math.sin(angle+.58))]
            path = 'M ' + ' L '.join(_number(xx)+' '+_number(yy) for xx, yy in points)
            result += f'<path d="{path}" fill="none" {common}/>'
        return result

    def intrinsic_size(self):
        if self.report is None:
            self.finish()
        return self.report['width'], self.report['height']

    def finish(self):
        if self._finished is not None:
            return self._finished
        scale, ox, oy, width, height, labels, shapes, creatures = self._layout()
        bundle = font_bundle([label['text'] for label in labels])
        uid = sha256((self.seed+'\0'+self.title).encode()).hexdigest()[:12]
        label_report = [{k: v for k, v in label.items()
                         if k in {'id', 'text', 'lines', 'size', 'box', 'color', 'background', 'role',
                                  'container', 'container_type', 'container_box',
                                  'annotation_reason', 'annotation_shapes'}}
                        for label in labels]
        creature_report = [{k: v for k, v in item.items()
                            if k in {'id', 'collection', 'box'}} for item in creatures]
        bounds = (0, 0, width, height)
        clipped = [label['id'] for label in labels if not _inside(label['box'], bounds)]
        clipped += [item['id'] for item in creatures if not _inside(item['box'], bounds)]
        clipped += [shape['id'] for shape, box in zip(self.shapes, shapes)
                    if not _inside(box, bounds)]
        overlaps = [(item['id'], label['id']) for item in creatures for label in labels
                    if _intersects(item['box'], label['box'], 8)]
        overlaps += [(item['id'], shape['id']) for item in creatures
                     for shape, box in zip(self.shapes, shapes)
                     if _intersects(item['box'], box, 8)]
        overlaps += [(a['id'], b['id']) for i, a in enumerate(labels)
                     for b in labels[i+1:] if _intersects(a['box'], b['box'])]
        overlaps += [(a['id'], b['id']) for i, a in enumerate(creatures)
                     for b in creatures[i+1:] if _intersects(a['box'], b['box'])]
        self.report = {'schema': 2, 'style': 'cartoon-fixed-type-v2', 'seed': self.seed,
                       'width': width, 'height': height, 'viewBox': [0, 0, width, height],
                       'geometry_scale': round(scale, 5), 'text_scale': 1,
                       'authored_scale': ART_SCALE, 'body_size': BODY_SIZE, 'title_size': TITLE_SIZE,
                       'text_sizes': sorted({label['size'] for label in labels}),
                       'font_bytes': bundle['font_bytes'], 'glyph_count': bundle['glyph_count'],
                       'labels': label_report, 'creatures': creature_report,
                       'creature_count': len(creatures),
                       'collections': sorted({item['collection'] for item in creatures}),
                       'shape_bounds': shapes, 'clipped': clipped, 'overlaps': overlaps}
        if clipped or overlaps:
            raise ValueError(f'Illustration layout validation failed: {self.seed}')
        provenance = {'illustration': 'Original diagram for Lingvamyxa (LMX)',
                      'license': 'CC BY-SA 4.0',
                      'source': 'https://github.com/michael0xf/LMX/tree/main/html/reading',
                      'decorations': 'Separate CC0 creature artwork; see reading-art provenance.',
                      'fonts': font_provenance(bundle['font_keys'])}
        parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
                 f'viewBox="0 0 {width} {height}" role="img" '
                 f'aria-labelledby="title-{uid} description-{uid}" '
                 'data-reading-style="cartoon-fixed-type-v2">',
                 f'<title id="title-{uid}">{escape(self.title)}</title>',
                 f'<desc id="description-{uid}">{escape(self.description)}</desc>',
                 '<metadata id="reading-art-provenance">'+escape(json.dumps(provenance, ensure_ascii=False))+'</metadata>',
                 '<metadata id="reading-art-layout">'+escape(json.dumps(self.report, ensure_ascii=False,
                                                                        separators=(',', ':')))+'</metadata>',
                 '<defs><style>'+bundle['css']+'</style></defs>',
                 f'<rect width="{width}" height="{height}" rx="{_number(28*ART_SCALE)}" fill="{PAPER}"/>',
                 '<g font-family="'+escape(bundle['family'], quote=True)+'" font-weight="400" '
                 'font-kerning="none" style="font-variant-ligatures:none" '
                 'stroke-linecap="round" stroke-linejoin="round">',
                 self._render_text(labels[0], bundle)]
        mapped = {label['id']: label for label in labels[1:]}
        for operation in self.operations:
            if operation['type'] == 'text':
                parts.append(self._render_text(mapped[operation['id']], bundle))
            else:
                parts.append(self._render_shape(operation, scale, ox, oy))
        parts.append('</g>')
        for creature in creatures:
            x0, y0, x1, y1 = creature['box']
            parts.append('<image class="reading-creature" aria-hidden="true" '
                         f'data-creature-id="{escape(creature["id"])}" '
                         f'data-collection="{escape(creature["collection"])}" '
                         f'x="{_number(x0)}" y="{_number(y0)}" '
                         f'width="{_number(x1-x0)}" height="{_number(y1-y0)}" '
                         f'href="{creature["data_uri"]}"/>')
        self._finished = '\n'.join(parts+['</svg>', ''])
        return self._finished
