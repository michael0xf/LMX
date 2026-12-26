"""Shared bookmarks, both command paths and the live PTY switcher."""
from pathlib import Path
import os
import re
import sys
import tempfile

sys.dont_write_bytecode = True
from terminal import Terminal

SAVE, SHOW, ESC, TOGGLE = '\033b', '\033t', '\033', '\x0f'
DOWN, HOME, LEFT, DELETE = '\033[B', '\033[H', '\033[D', '\033[3~'
ENTER = '\r'


def run(exe):
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        for side in ('Left', 'Right'):
            (root / side).mkdir()
            (root / side / 'demo.txt').write_text('include: "test"\n', encoding='utf8')
        tty = Terminal(exe, root)

        def press(keys, expected):
            tty.send(keys)
            return tty.wait(expected)

        def order(page, first, second):
            assert first in page and second in page and page.index(first) < page.index(second), page

        def sort(original):
            press(("\033[20~" + ENTER) if original else "\033[<0;2;1M", "Сортировка")
            press(DOWN * 3 + ENTER, 'Исходный порядок')
            return press((DOWN if original else '') + ENTER, '★')

        try:
            tty.fit_path('Left/demo.txt', 160, 24)
            tty.wait('demo.txt')
            # Bookmark the right directory twice, then a file opened with F3.
            press('\t' + SAVE + SAVE, 'Bookmark saved')
            press('\t' + DOWN + '\033OR', 'include:')
            press(SAVE, 'Bookmark saved')
            press(ESC, 'demo.txt')
            page = press(SHOW, '★')
            right, file = '★ /demo/Right', '★ /demo/Left/demo.txt'
            assert page.count('★') == 2, page
            order(page, right, file)
            order(sort(False), file, right)
            order(sort(True), right, file)
            page = press('\x15', '★')
            assert page.index('Terminals   Alt+B') > page.index('/demo/Right')
            press(ESC, 'demo.txt')
            # The file opens on the invoking panel. Esc returns to the same list.
            press(SHOW + DOWN * 3 + ENTER, 'include:')
            page = press(ESC, '★')
            order(page, right, file)
            press(HOME + ENTER, 'demo.txt')
            tty.resize(66, 40)
            tty.wait('Bottom')
            page = press(SHOW, '  2  Bottom')
            assert '  1  Top' in page
            press(ESC, 'demo.txt')
            tty.fit_path('Left/demo.txt', 160, 24)
            tty.wait('demo.txt')
            # Select a saved directory from the opposite panel.
            page = press('\t' + SHOW + DOWN * 2 + ENTER, '/demo/Right')
            assert page.count('/demo/Right') == 2 and '★' not in page, page

            press(TOGGLE, '>')
            page = press('uname suffix' + LEFT * 7 + ENTER, '[exit 0]')
            assert os.uname().sysname in page and '>  suffix' in page and '> uname suffix' not in page, page
            press(ESC, '>')
            press('wc -l' + ENTER, '> wc -l')
            press('Строка' + ENTER, '> Строка')
            tty.send('\x04')
            page = tty.wait('[exit 0]', occurrences=2)
            assert page.count('[exit 0]') == 2, page
            # BSD wc pads the result on the left. Check the entire line
            # between the input and the second successful exit.
            assert re.search(r'^> Строка\n[ \t]*1\n\[exit 0\]$', page, re.M), page

            press('pty cat' + ENTER, 'cat')
            tty.send('Привет' + ENTER)
            page = tty.wait('Привет', occurrences=2)
            assert page.count('Привет') == 2
            press(TOGGLE, 'demo.txt')
            press(DOWN + 'pty less' + ENTER, 'include:')
            page = press(SHOW, 'PTY #2')
            order(page, 'PTY #1', 'PTY #2')
            order(page, 'PTY #2', right)
            press(DOWN * 2 + ENTER, 'Привет')
            press(SHOW + DOWN * 3 + ENTER, 'include:')
            press('q', 'Alt+B Bookmark')
            page = press(SHOW, 'PTY #1')
            assert 'PTY #2' not in page, page
            press(DOWN * 2 + ENTER, 'Привет')
            press('\x04', 'Alt+B Bookmark')
            page = press(SHOW + DOWN * 2 + DELETE, file)
            assert 'PTY #' not in page and right not in page and page.count('★') == 1, page
        finally:
            tty.close()
    print('PASS: shared bookmarks, explicit order, prefix input, two PTYs and return to panels')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    run(Path(sys.argv[1]).resolve())
