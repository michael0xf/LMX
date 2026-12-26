"""Exercise full-width documents and panel routing at all three aspect ratios."""
from pathlib import Path
import sys
import tempfile

sys.dont_write_bytecode = True
from terminal import Terminal

DOWN, ESC, ENTER = '\033[B', '\033', '\r'
F1, F3, F9 = '\033OP', '\033OR', '\033[20~'


def run(exe):
    with tempfile.TemporaryDirectory() as name:
        root = Path(name)
        for side in ('Left', 'Right'):
            (root / side).mkdir()
            (root / side / (side + '.txt')).write_bytes(b'hello\n')
        t = Terminal(exe, root)

        def press(seq, text):
            t.send(seq)
            return t.wait(text)

        try:
            t.wait('Left.txt')
            for w, h in [(96, 21), (50, 36), (56, 34), (64, 32)]:
                t.resize(w, h)
                rows = t.wait('Right.txt').splitlines()
                if 2 * h > w:
                    assert rows[0].split() == ['Top', 'Files', 'Cmd', 'Terms', 'Tools', 'Opts', 'Bottom'], rows[0]
                    assert rows[-2].startswith(' ') and '1 Help' in rows[-2] and '5 Copy' in rows[-2]
                    assert rows[-1].startswith('6 Ren') and '10 Quit' in rows[-1]
                    assert '/demo/Right' not in rows[2]
                else:
                    assert 'Left' in rows[0] and 'Right' in rows[0]
                    assert '1 Help' in rows[-1] and '10 Qui' in rows[-1]
                    assert '/demo/Right' in rows[2]
            t.resize(120, 22)
            t.wait('Left.txt')
            assert 'Right.txt' not in press(F9 + DOWN + ENTER, 'Справа')
            right = press(DOWN + ENTER, 'Просмотр')
            assert 'Left.txt' in right and 'Right.txt' not in right
            press(ESC, 'Right.txt')
            assert 'Left.txt' not in press(F9 + DOWN * 2 + ENTER, 'Слева')
            left = press(ENTER, 'Команды')
            assert 'Right.txt' in left and 'Left.txt' not in left
            press(ESC, 'Left.txt')
            for side in ('Left', 'Right'):
                if side == 'Right':
                    press('\t', 'Right.txt')
                tools = press(F9 + DOWN * 4 + ENTER, 'Калькулятор')
                assert side + '.txt' not in tools and 'MP3' in tools
                settings = press(F9 + DOWN * 5 + ENTER, 'Настройки')
                assert 'Калькулятор' not in settings and '.txt' not in settings
                press('\t', 'Настройки')
                assert press(ESC, 'Калькулятор') == tools
                press(ESC, side + '.txt')
                help_page = press(F1, 'Справка')
                assert 'Help' in help_page and '.txt' not in help_page
                press(ESC, 'Left.txt')
            normal = press(DOWN + F3, 'hello')
            assert '/demo/Left' not in normal and 'Right.txt' in normal
            assert 'Right.txt' not in press(F3, 'hello').splitlines()[4]
            t.resize(60, 34)
            assert '/demo/Left' not in t.wait('hello')
            assert 'Right.txt' in press(ESC, 'hello')
            press(ESC, 'Left.txt')
        finally:
            t.close()
    print('PASS: portrait, square, landscape, full menus, explicit sides, help and expansion')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    run(Path(sys.argv[1]).resolve())
