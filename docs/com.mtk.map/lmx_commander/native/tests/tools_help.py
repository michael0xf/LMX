"""Check the Tools menu against the Russian and English help in a source checkout."""
from pathlib import Path
import re
import unittest

COMMANDER = Path(__file__).resolve().parents[2]
HTML = COMMANDER.parents[2] / 'html'

# Keep existing public fragment names even where they differ from menu keys.
FRAGMENTS = {
    'BROWSE': 'applications', 'CALC': 'calculator', 'ARCHIVE': 'archives',
    'JOBS': 'processes', 'DATABASES': 'database', 'XML_TREE': 'xml',
    'BYTE_DIFF': 'bytes', 'PHOTO_BATCH': 'photos', 'JSON_TREE': 'json',
    'TRACK_GPS': 'gps', 'EDIT_AUDIO': 'audio', 'MAKE_PDF': 'pdf',
    'RENAME_GROUP': 'rename',
}


class HelpTest(unittest.TestCase):
    def test_tools(self):
        menu = (COMMANDER / 'menus.lmx').read_text(encoding='utf-8')
        tools = menu.split('\n        key: "APPS"\n', 1)[1].split('\n    item:', 1)[0]
        keys = re.findall(r'^ {16}key: "([^"]+)"', tools, re.M)
        self.assertNotIn('APPS', keys)
        self.assertNotIn('key: "TOOLS"', menu)
        self.assertEqual(keys.pop(), 'DESKTOP')
        self.assertIn('BROWSE', keys)
        self.assertEqual(len(keys), len(set(keys)))
        expected = {FRAGMENTS.get(key, key.lower().replace('_', '-')) for key in keys}
        self.assertEqual(len(keys), len(expected))
        expected.update(('keyboard', 'gif', 'commander'))
        contents = {}
        for lang in ('ru', 'en'):
            page = (HTML / f'tools.{lang}.md').read_text(encoding='utf-8')
            intro = page.split('<a id="applications">', 1)[0]
            contents[lang] = set(re.findall(r'\]\(#([^)]+)\)', intro))
            anchors = re.findall(r'<a id="([^"]+)">', page)
            self.assertEqual(len(anchors), len(set(anchors)), lang)
            self.assertFalse(set(re.findall(r'\]\(#([^)]+)\)', page)) - set(anchors), lang)
            self.assertFalse(expected - contents[lang], lang)
            for fragment in contents[lang]:
                with self.subTest(lang=lang, fragment=fragment):
                    text = page.split(f'<a id="{fragment}"></a>\n', 1)[1].split('<a id=', 1)[0]
                    self.assertRegex(text, r'^#{2,3} [^\n]+\n\n\S')
        self.assertEqual(contents['ru'], contents['en'])


if __name__ == '__main__':
    unittest.main()
