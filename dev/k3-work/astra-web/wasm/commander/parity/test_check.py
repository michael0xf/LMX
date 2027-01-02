"""Run with python3 -B test_check.py. The menu fixture is the native Commander document."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import check


class ParityTest(unittest.TestCase):
    def test_shared_menu(self):
        source = (check.TESTS.parents[1]/'menus.lmx').read_text(encoding='utf8')
        groups = check.menus(source)
        self.assertIn('CALC', [row['key'] for row in groups['APPS']])
        self.assertIn('F5', [row['key'] for row in groups['FILES']])
        self.assertIn('Alt+Y', check.SHORTCUT.findall(source))
        changed = check.menus(source.replace('action: "calculate"', 'action: "missing"'))
        with self.assertRaisesRegex(ValueError, 'menus/APPS.*action'):
            check.compare(groups, changed, 'menus')

    def test_shared_dispatch(self):
        cases = check.terminal_cases()
        self.assertEqual(len(cases), len(set(cases)))
        self.assertIn('api', cases)
        for name in check.GUI:
            self.assertTrue((check.TESTS/f'{name}_sdl.py').is_file(), name)

    def test_legacy_panels(self):
        with TemporaryDirectory(dir=Path(__file__).parent) as tmp:
            src = Path(tmp)/'src'
            src.mkdir()
            (src/'program.lm2').write_text(r'Panels.app\run()', encoding='utf8')
            with self.assertRaisesRegex(ValueError, 'Panels'):
                check.inventory(src.parent, 'terminal')

    def test_asset(self):
        text = 'пример'
        data = ','.join(map(str, text.encode()))
        header = 'static unsigned char nc_layout_doc[] = {\n' + data + ',\n0};'
        self.assertEqual(check.asset(header, 'layout'), text)
        with self.assertRaisesRegex(ValueError, 'invalid nc_layout_doc'):
            check.asset(header.replace('\n0};', '\n1};'), 'layout')

    def test_frame_differences(self):
        old = b'source  30-12-26 01:12\n'
        new = b'source  01-01-27 16:33\n'
        self.assertEqual(check.FRAME_DATE.sub(b'', old), check.FRAME_DATE.sub(b'', new))
        with self.assertRaisesRegex(ValueError, r'view.txt\[1\]'):
            check.compare(b'edit\nunchanged\n', b'edit\nmodified\n', 'view.txt')

    def test_missing_commands_and_state(self):
        with self.assertRaisesRegex(ValueError, 'commands: 2 native entries, 1 WASI'):
            check.compare(['copy', 'rename'], ['copy'], 'commands')
        with self.assertRaisesRegex(ValueError, 'missing or additional active'):
            check.compare({'active': 'left'}, {}, 'state')


if __name__ == '__main__':
    unittest.main()
