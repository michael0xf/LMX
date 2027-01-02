"""Run with python3 -B test_check.py. The menu fixture is the native Commander document."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import check


def sessions(processes):
    items = ['  1  Left', '  2  Right', '  3  PTY #1 cat -n', *processes]
    count = len(items)
    height = min(14, (count + 1) // 2)

    def cell(column, row):
        index = column * height + row
        if row >= height or index >= count:
            return ' ' * 23
        return items[index][:21].ljust(21) + '… '

    lines = ['Panel', '>', 'Left > Processes F5 Refresh', 'toolbar']
    for row in range(14):
        lines.append(cell(0, row) + '│' + cell(1, row) + ('↔' if row == 6 else '│') + ' right')
    lines.extend([f' 1 / {count}  LMX Commander'.ljust(47) + '│ right status', 'α Quit'])
    return ('\n'.join(lines) + '\n').encode('utf-8')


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

    def test_process_list_reflows_only_live_rows(self):
        small = sessions(['PID 2  sh'])
        large = sessions([f'PID {n}  process' for n in range(1, 35)])
        reference = check.session_frame(small)
        self.assertEqual(reference, check.session_frame(large))
        for old, new in ((b' right', b' wrong'), (b'Panel', b'Changed'), (b'Quit', b'Exit')):
            self.assertNotEqual(reference, check.session_frame(large.replace(old, new)))

    def test_missing_or_malformed_process_list(self):
        frame = sessions(['PID 10  sh', 'PID 22  cat', 'PID 23  node'])
        for broken in (sessions([]), frame.replace(b'PID 22', b'PID 10'),
                       frame.replace(b'PID 23', b'PID 21'), frame.replace(b'PID 22', b'PID 00'),
                       frame.replace(b'node', b'    '), frame.replace(b'1 / 6 ', b'1 / 7 '),
                       frame.replace(b'1 / 6 ', b'2 / 6 '), frame.replace(b'PTY #1', b'PTY #2'),
                       frame.replace('│'.encode(), b'|'), frame.replace(b'F5 Refresh', b'F6 Refresh')):
            with self.assertRaisesRegex(ValueError, 'sessions.txt'):
                check.session_frame(broken)

    def test_pid_text_elsewhere_is_not_ignored(self):
        with TemporaryDirectory() as path:
            root = Path(path)
            frame = root / 'console.txt'
            frame.write_bytes(b'PID 123  sh\n')
            first = check.frames(root)
            frame.write_bytes(b'PID 456  sh\n')
            self.assertNotEqual(first, check.frames(root))
            (root / 'failure.txt').touch()
            with self.assertRaisesRegex(ValueError, 'failed PTY'):
                check.frames(root)

    def test_missing_commands_and_state(self):
        with self.assertRaisesRegex(ValueError, 'commands: 2 native entries, 1 WASI'):
            check.compare(['copy', 'rename'], ['copy'], 'commands')
        with self.assertRaisesRegex(ValueError, 'missing or additional active'):
            check.compare({'active': 'left'}, {}, 'state')


if __name__ == '__main__':
    unittest.main()
