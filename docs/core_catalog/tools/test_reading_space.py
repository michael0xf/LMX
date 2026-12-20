"""Regression checks for real topic previews and source-linked LMX fragments."""
from copy import deepcopy
import json
from pathlib import Path
import tempfile
import unittest
import xml.etree.ElementTree as ET

import build_reading_pages as build
from reading_examples import render_example, validate_examples
from reading_illustrations import render_figure
from reading_teasers import (TEASERS, PROTOTYPE_ROOT, image_name, source_name,
                            load_index_prototype, render_teaser, validate_teaser)
from reading_art_typography import font_bundle, font_provenance


class ReadingSpaceTests(unittest.TestCase):
    def test_standalone_font_credits_follow_the_actual_embedded_subsets(self):
        normal = font_bundle(['Moon'])
        symbols = font_bundle(['Moon \u25cc'])
        self.assertEqual(normal['css'].count('@font-face'), 1)
        self.assertEqual(symbols['css'].count('@font-face'), 2)
        normal_credits = font_provenance(normal['font_keys'])
        symbol_credits = font_provenance(symbols['font_keys'])
        self.assertEqual(len(normal_credits), 1)
        self.assertEqual(len(symbol_credits), 2)
        self.assertEqual(normal_credits, symbol_credits[:1])
        self.assertTrue(all(row['license_text'] for row in symbol_credits))

    def test_dark_numeric_cells_use_a_light_foreground(self):
        figure = {'kind': 'scene', 'variant': 'black-pixel',
                  'title': {'ru': 'Pixel', 'en': 'Pixel'},
                  'caption': {'ru': 'Нулевое значение.', 'en': 'A zero value.'},
                  'labels': {'ru': ['0', '255'], 'en': ['0', '255']},
                  'scene': {'width': 460, 'height': 150, 'elements': [
                      {'op': 'box', 'x': 40, 'y': 35, 'w': 170, 'h': 90, 'label': 0, 'fill': 'ink'},
                      {'op': 'box', 'x': 250, 'y': 35, 'w': 170, 'h': 90, 'label': 1, 'fill': 'blank'}]}}
        svg = ET.fromstring(render_figure(figure, 'en', seed='dark-cell:1', creature_count=2))
        labels = [node for node in svg.iter('{http://www.w3.org/2000/svg}text')
                  if node.get('data-background') == '#0e1a2d']
        self.assertEqual(len(labels), 1)
        self.assertEqual(labels[0].get('fill'), '#bed3e4')

    def test_index_copy_halves_only_the_display_dimensions(self):
        original = ('<svg xmlns="http://www.w3.org/2000/svg" width="531" height="382" '
                    'viewBox="0 0 531 382"><title>Real topic diagram</title>'
                    '<text x="20" y="70" font-size="28">Length: 3</text>'
                    '<path d="M20 90h100"/></svg>')
        copy = render_teaser('systems', 'ru', original)
        parsed = ET.fromstring(copy)
        self.assertEqual(float(parsed.get('width')), 265.5)
        self.assertEqual(float(parsed.get('height')), 191)
        self.assertEqual(parsed.get('viewBox'), '0 0 531 382')
        self.assertEqual(parsed.find('{http://www.w3.org/2000/svg}text').get('font-size'), '28')
        self.assertEqual(copy[copy.index('>')+1:], original[original.index('>')+1:])
        self.assertTrue(validate_teaser(copy, original, 'systems', 'ru')['exact_figure_copy'])
        with self.assertRaises(ValueError):
            validate_teaser(copy.replace('Length: 3', 'Decorative shapes'), original, 'systems', 'ru')

    def test_approved_index_previews_remain_exact_copies_of_frozen_originals(self):
        root = Path(__file__).resolve().parents[3]
        for category in TEASERS:
            for language in ('en', 'ru'):
                with self.subTest(category=category, language=language):
                    original = load_index_prototype(root, category, language)
                    preview = (root/'html/reading/images'/image_name(category, language)).read_bytes()
                    validate_teaser(preview, original, category, language)

    def test_an_edited_index_prototype_cannot_silently_change_the_miniature(self):
        root = Path(__file__).resolve().parents[3]
        with tempfile.TemporaryDirectory() as directory:
            copied = Path(directory)/PROTOTYPE_ROOT
            copied.mkdir(parents=True)
            manifest = json.loads((root/PROTOTYPE_ROOT/'manifest.json').read_bytes())
            (copied/'manifest.json').write_text(json.dumps(manifest))
            name = source_name('systems', 'ru')
            original = load_index_prototype(root, 'systems', 'ru')
            (copied/name).write_bytes(original+b'\n')
            with self.assertRaisesRegex(ValueError, 'prototype bytes changed'):
                load_index_prototype(directory, 'systems', 'ru')

    def test_documentation_source_keeps_its_real_author_and_terms(self):
        quote = {'en': 'A checked excerpt.', 'ru': 'Проверенная выдержка.',
                 'source_url': 'https://example.test/manual#section', 'title': 'Project manual',
                 'author': 'Project maintainers', 'source_kind': 'documentation',
                 'license': 'source-terms', 'rights_url': 'https://example.test/terms'}
        for language in ('en', 'ru'):
            credit = '\n'.join(build.source_credits({'quotes': [quote]}, language))
            self.assertIn('Project maintainers', credit)
            self.assertIn('https://example.test/terms', credit)
            self.assertNotIn('Wikipedia', credit)
            self.assertNotIn('action=history', credit)

    def test_contextual_examples_require_real_sources_and_paired_figures(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'demo.lm2').write_text('operation:\n    value :int\n')
            examples = [{'id': 'example-'+name,
                         'title': {'en': 'An operation', 'ru': 'Операция'},
                         'lead': {'en': 'value is a supplied input.', 'ru': 'value — переданный аргумент.'},
                         'explanation': {'en': 'The operation uses that input.', 'ru': 'Операция использует аргумент.'},
                         'code': 'operation(value)', 'after_section': number,
                         'sources': [{'path': 'demo.lm2', 'line': 1, 'symbol': 'operation'}]}
                        for number, name in enumerate(('one', 'two', 'three'))]
            topic = {'sections': [{}, {}, {}], 'examples': examples,
                     'figures': [{'example_id': row['id'], 'after_section': row['after_section']}
                                 for row in examples]}
            self.assertEqual(validate_examples(topic, 'demo', root), 3)
            changed = deepcopy(topic)
            changed['figures'][0]['after_section'] = 1
            with self.assertRaisesRegex(ValueError, 'same section'):
                validate_examples(changed, 'demo', root)
            changed = deepcopy(topic)
            changed['examples'][0]['sources'][0]['path'] = '../outside.lm2'
            with self.assertRaisesRegex(ValueError, 'repository'):
                validate_examples(changed, 'demo', root)
            text = '\n'.join(render_example(examples[0], 'html/reading/demo.ru.md', 'ru'))
            self.assertIn('```lmx\noperation(value)\n```', text)
            self.assertNotIn('demo.lm2', text)  # Declaration provenance stays internal.
            self.assertIn('value — переданный аргумент.', text)


if __name__ == '__main__':
    unittest.main()
