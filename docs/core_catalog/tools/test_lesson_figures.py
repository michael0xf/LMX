"""Checks across the worked examples, their diagrams and the book source."""
import json
from pathlib import Path
import re
from textwrap import dedent
import unittest

from build_lesson_figures import BLUE, HTML, draw_walk, illustrations
from reading_art_layout import Drawing


class LessonTests(unittest.TestCase):
    def test_turn_changes_only_the_heading(self):
        d = Drawing("walk", "Four cells", seed="test")
        self.assertEqual(draw_walk(d, 0, 0, [(4, 90)], 1), (4, 0, 90))
        self.assertEqual(draw_walk(d, 0, 0, [(4, 0)], 1), (4, 0, 0))
        self.assertEqual(draw_walk(d, 0, 0, [(0, 120)]*3, 1), (0, 0, 0))

    def test_last_gap_and_first_common_lap(self):
        def at(step, sides):
            d = Drawing("Walk", "One move per frame", seed="test")
            moves = [(0.25, 360//sides if i % 16 == 0 else 0) for i in range(1, step+1)]
            return draw_walk(d, 0, 0, moves, 24, BLUE, marker=False)

        self.assertEqual(at(191, 4), (0, 6, 270))
        self.assertEqual(at(192, 4), (0, 0, 0))
        self.assertEqual(at(192, 3), (0, 0, 0))
        self.assertFalse(any(i % 48 == i % 64 == 0 for i in range(1, 192)))

    def test_three_sides_and_one_changed_length(self):
        d = Drawing("walk", "Three sides", seed="test")
        self.assertEqual(draw_walk(d, 0, 0, [(4, 90)]*3, 1), (0, 4, 270))
        self.assertEqual(draw_walk(d, 0, 0, [(4, 120)]*3, 1), (0, 0, 0))
        for lengths, end_x in (((4, 8, 8, 8), -4), ((4, 8, 4, 8), 0)):
            steps = [(length, 90) for length in lengths]
            self.assertEqual(draw_walk(d, 0, 0, steps, 1), (end_x, 0, 0))

    def test_type_is_not_a_markdown_link(self):
        found = []
        for page, path, reference, drawing in illustrations():
            if path.name.startswith("LMX_semantics-brackets."):
                self.assertIn(r"\[\](3)int", reference)
                self.assertIn("[](3)int", drawing.description)
                found.append(page.suffixes[-2])
        self.assertCountEqual(found, [".en", ".ru"])

    def test_commander_service_matches_the_compiled_sources(self):
        example = HTML.parent / 'docs/com.mtk.map/lmx_commander/examples'
        for lang in ('ru', 'en'):
            text = (HTML / f'commander-service.{lang}.md').read_text(encoding='utf-8')
            for name in ('keys.lmx', 'service.lm2'):
                with self.subTest(language=lang, source=name):
                    source = example / name
                    block = '```' + source.suffix[1:] + '\n' + source.read_text(encoding='utf-8') + '```'
                    self.assertIn(block, text)
                    self.assertIn(f'(../{source.relative_to(HTML.parent).as_posix()})', text)

    def test_book_lists_the_exact_program(self):
        book = HTML / 'textbook'
        text = (book / 'textbook.ru.md').read_text(encoding='utf-8')
        blocks = re.findall(r'^```lmx\n(.*?)^```$', text, flags=re.M | re.S)
        self.assertEqual(''.join(blocks), (book / 'Kukushka_Martyshka.lmx').read_text(encoding='utf-8'))

    def test_measurements_are_the_actual_method_bodies(self):
        for name in ('reading_measurements', 'reading_offsets'):
            with self.subTest(source=name):
                self.check_methods(f'docs/core_catalog/examples/{name}.lm2')

    def check_methods(self, ref):
        lines = (HTML.parent / ref).read_text().splitlines()
        linked = set()
        for path in (HTML.parent / 'docs/core_catalog/reading').glob('content_*.json'):
            for topic in json.loads(path.read_bytes())['topics'].values():
                for example in topic['examples']:
                    for source in example['sources']:
                        if source['path'] != ref:
                            continue
                        with self.subTest(id=example['id']):
                            method = source['symbol'].split('\\')[-1]
                            start = source['line']
                            self.assertEqual(lines[start-1], '    '+method+':')
                            end = next(i for i in range(start, len(lines))
                                       if not lines[i].startswith('        '))
                            self.assertEqual(dedent('\n'.join(lines[start:end])), example['code'])
                            linked.add(method)
        tested = {m[1] for line in lines if (m := re.match(r'        if: (\w+)\(\) != ', line))}
        self.assertTrue(tested)
        self.assertEqual(linked, tested)

    def test_illustration_is_linked_in_its_own_language(self):
        for page, path, reference, _ in illustrations():
            with self.subTest(asset=path.name):
                self.assertTrue(path.exists())
                self.assertEqual(page.read_text().count(reference), 1)
                self.assertEqual(path.suffixes[-2], page.suffixes[-2])


if __name__ == '__main__':
    unittest.main()
