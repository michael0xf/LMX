"""Regression cases for compact lettering, card captions and full-size sprites."""
import base64
import json
from pathlib import Path
import struct
import unittest
import xml.etree.ElementTree as ET

from reading_art_layout import Drawing, COLORS
from reading_illustrations import render_figure_with_report


SVG = '{http://www.w3.org/2000/svg}'
ROOT = Path(__file__).resolve().parents[3]


def contains(inner, outer):
    return (inner[0] >= outer[0] and inner[1] >= outer[1]
            and inner[2] <= outer[2] and inner[3] <= outer[3])


class ReadingArtLayoutTests(unittest.TestCase):
    def test_original_letter_sizes_and_geometry_reduce_without_transforms(self):
        drawing = Drawing('Compact lettering', 'The labels retain their physical sizes.',
                          seed='compact-lettering', creature_count=2)
        drawing.minimum_scale = 1
        drawing.label_box(0, 0, 240, 110, 'Body', COLORS[0])
        drawing.rect(300, 0, 240, 110, COLORS[1])
        drawing.text(420, 55, 'Ag', size=48, width=200, middle=True)
        svg = ET.fromstring(drawing.finish())
        labels = {node.get('aria-label'): node for node in svg.iter(SVG+'text')}
        self.assertEqual(labels['Body'].get('font-size'), '21')
        self.assertEqual(labels['Compact lettering'].get('font-size'), '27')
        self.assertEqual(labels['Ag'].get('font-size'), '36')
        self.assertTrue(all(node.get('transform') is None for node in svg.iter()))
        cards = [node for node in svg.iter(SVG+'rect') if node.get('data-shape-id')]
        self.assertEqual([node.get('width') for node in cards], ['180', '180'])
        self.assertEqual(drawing.report['text_scale'], 1)

    def test_separate_rectangle_contains_the_entire_multiline_caption(self):
        drawing = Drawing('Two lines in a card', 'Every line stays inside its panel.',
                          seed='multiline-card', creature_count=2)
        drawing.rect(0, 0, 180, 74, COLORS[1])
        drawing.text(90, 65, 'cleared buffer', width=172)
        svg = ET.fromstring(drawing.finish())
        label = drawing.report['labels'][1]
        self.assertEqual(label['lines'], ['cleared', 'buffer'])
        self.assertEqual(label['container'], 'shape-0')
        self.assertTrue(contains(label['box'], label['container_box']))
        node = next(node for node in svg.iter(SVG+'text')
                    if node.get('data-label-id') == label['id'])
        self.assertEqual(node.get('data-container-id'), label['container'])
        self.assertEqual(len(node.findall(SVG+'tspan')), 2)

    def test_distinct_captions_keep_their_order_inside_one_panel(self):
        drawing = Drawing('Separate captions', 'Shared panels retain separate baselines.',
                          seed='sibling-captions', creature_count=2)
        drawing.rect(0, 0, 240, 130, COLORS[2])
        drawing.text(120, 34, 'first caption', width=210)
        drawing.text(120, 117, 'second caption', width=210)
        drawing.finish()
        first, second = drawing.report['labels'][1:]
        self.assertEqual(first['container'], second['container'])
        self.assertLess(first['box'][3], second['box'][1])
        self.assertTrue(contains(first['box'], first['container_box']))
        self.assertTrue(contains(second['box'], second['container_box']))

    def test_annotation_crossing_a_narrow_wall_is_not_its_caption(self):
        drawing = Drawing('A wall and its annotation', 'The label spans the boundary.',
                          seed='wall-annotation', creature_count=2)
        drawing.rect(95, 60, 10, 80, COLORS[0])
        drawing.text(100, 100, 'both sides', width=240)
        drawing.finish()
        label = drawing.report['labels'][1]
        self.assertIsNone(label['container'])
        self.assertIsNone(label['container_box'])
        self.assertEqual(drawing.report['overlaps'], [])

    def test_wide_authored_wrap_width_still_belongs_to_its_numeric_cell(self):
        drawing = Drawing('Intersection size', 'A wide wrap allowance is not a wide label.',
                          seed='intersection-cell', creature_count=2)
        drawing.rect(0, 0, 80, 100, COLORS[3])
        drawing.text(40, 60, '4×5', width=160)
        drawing.finish()
        label = drawing.report['labels'][1]
        self.assertEqual(label['container'], 'shape-0')
        self.assertTrue(contains(label['box'], label['container_box']))
        self.assertGreater(label['box'][0]-label['container_box'][0], 1)
        self.assertGreater(label['container_box'][2]-label['box'][2], 1)

    def test_round_node_centres_the_whole_ink_block(self):
        drawing = Drawing('Tree key', 'The complete number belongs inside its node.',
                          seed='round-node', creature_count=2)
        drawing.circle(40, 40, 32, COLORS[1])
        drawing.text(40, 48, '70', width=60)
        svg = ET.fromstring(drawing.finish())
        label = drawing.report['labels'][1]
        self.assertEqual(label['container_type'], 'circle')
        self.assertEqual(label['size'], 21)
        circle = next(svg.iter(SVG+'circle'))
        self.assertAlmostEqual((label['box'][0]+label['box'][2])/2,
                               float(circle.get('cx')), places=2)
        self.assertAlmostEqual((label['box'][1]+label['box'][3])/2,
                               float(circle.get('cy')), places=2)
        self.assertTrue(contains(label['box'], label['container_box']))

    def test_a_band_annotation_spans_cells_and_centres_vertically(self):
        drawing = Drawing('One highlighted band', 'The caption describes all three cells.',
                          seed='band-annotation', creature_count=2)
        for x in (0, 100, 200):
            drawing.rect(x, 0, 94, 42, COLORS[0])
        drawing.text(150, 21, 'Low tone', width=270)
        svg = ET.fromstring(drawing.finish())
        label = drawing.report['labels'][1]
        self.assertEqual(label['role'], 'annotation')
        self.assertIsNone(label['container'])
        self.assertEqual(label['annotation_shapes'], ['shape-0', 'shape-1', 'shape-2'])
        self.assertIn('adjacent cells', label['annotation_reason'])
        panels = [node for node in svg.iter(SVG+'rect') if node.get('data-shape-id')]
        centre = float(panels[0].get('y'))+float(panels[0].get('height'))/2
        self.assertAlmostEqual((label['box'][1]+label['box'][3])/2, centre, places=2)

    def test_decorations_keep_30_pixel_height_and_their_native_aspect(self):
        drawing = Drawing('Small letters, unchanged creatures',
                          'The decoration size is independent of the diagram scale.',
                          seed='unchanged-creatures', creature_count=7)
        drawing.label_box(0, 0, 420, 200, 'Readable content', COLORS[0])
        svg = ET.fromstring(drawing.finish())
        creatures = list(svg.iter(SVG+'image'))
        self.assertEqual(len(creatures), 7)
        for node in creatures:
            with self.subTest(creature=node.get('data-creature-id')):
                png = base64.b64decode(node.get('href').split(',', 1)[1])
                width, height = struct.unpack('>II', png[16:24])
                self.assertEqual(node.get('height'), '30')
                self.assertAlmostEqual(float(node.get('width')), 30*width/height, places=2)

    def test_reported_wipe_diagram_fits_in_both_languages(self):
        topics = {}
        for path in (ROOT/'docs/core_catalog/reading').glob('content_*.json'):
            topics.update(json.loads(path.read_text(encoding='utf-8'))['topics'])
        figure = topics['encryption']['figures'][5]
        for language in ('ru', 'en'):
            with self.subTest(language=language):
                _, report = render_figure_with_report(figure, language,
                                                      seed='encryption:6', creature_count=4)
                body = report['labels'][1:]
                self.assertEqual(len(body), 6)
                self.assertTrue(all(label['container'] is not None for label in body))
                self.assertTrue(all(contains(label['box'], label['container_box']) for label in body))
                self.assertEqual(report['clipped'], [])
                self.assertEqual(report['overlaps'], [])
                self.assertLess(report['width'], 559)
                self.assertLess(report['height'], 490)

    def test_default_pdf_seed_gets_extra_whitespace_for_full_size_creatures(self):
        topics = {}
        for path in (ROOT/'docs/core_catalog/reading').glob('content_*.json'):
            topics.update(json.loads(path.read_text(encoding='utf-8'))['topics'])
        figure = next(figure for topic in topics.values() for figure in topic['figures']
                      if figure.get('variant') == 'pdf_output')
        for language in ('ru', 'en'):
            with self.subTest(language=language):
                # The producer validates with the variant's default seed,
                # which may choose a different set/count from the page seed.
                svg, report = render_figure_with_report(figure, language)
                self.assertEqual(report['seed'], 'pdf_output')
                self.assertEqual(report['clipped'], [])
                self.assertEqual(report['overlaps'], [])
                images = list(ET.fromstring(svg).iter(SVG+'image'))
                self.assertEqual(len(images), report['creature_count'])
                self.assertTrue(all(image.get('height') == '30' for image in images))


if __name__ == '__main__':
    unittest.main()
