"""Check document font information, keyboard help and both panel palettes."""
from pathlib import Path
import sys
import tempfile

sys.dont_write_bytecode = True
from terminal import Terminal

F9, DOWN, END, ENTER, ESC = '\033[20~', '\033[B', '\033[F', '\r', '\033'


def color(background, foreground):
    # RGB values from the graphical Commander, including active/inactive rows.
    bg = ';'.join(map(str, bytes.fromhex(background)))
    fg = ';'.join(map(str, bytes.fromhex(foreground)))
    return f'\033[48;2;{bg};38;2;{fg}m'.encode()


def run(exe):
    with tempfile.TemporaryDirectory() as name:
        root = Path(name)
        for side in ('Left', 'Right'):
            (root / side).mkdir()
            (root / side / (side + '.txt')).touch()
        t = Terminal(exe, root)

        def press(keys, expected):
            t.send(keys)
            return t.wait(expected)

        def current():
            return t.raw.rsplit(b'\x1b[2J', 1)[-1]

        def options():
            frame = press(F9 + DOWN * 5 + ENTER, 'Настройки')
            assert 'Left.txt' not in frame and 'Right.txt' not in frame

        def theme(index, expected):
            options()
            press(DOWN + ENTER, 'Сбросить оформление')
            return press(DOWN * index + ENTER, expected)

        def palette(light):
            raw = current()
            if light:
                assert color('dcf8ff', '081d47') in raw
                assert color('92dfeb', '02143b') in raw
                assert color('92dfeb', '081d47') in raw
            else:
                assert color('06245c', 'd2fbff') in raw
                assert color('47d1dd', '02143b') in raw
                assert color('164886', 'd2fbff') in raw

        try:
            t.resize(144, 22)
            t.wait('Left.txt')
            normal = press(DOWN, 'Left.txt')
            palette(False)
            assert '▶' not in normal
            options()
            font = press(ENTER, 'эмулятор терминала')
            assert '20 px' in font and 'MS Gothic' in font and 'monospace' in font, font
            assert press('\x07' + ESC, 'Left.txt') == normal
            options()
            keys = press(DOWN * 6 + ENTER, 'Справка')
            assert 'Help' in keys and 'Copy' in keys and 'Quit' in keys, keys
            press(ESC, 'Left.txt')
            changed = theme(1, 'Светлая палитра')
            assert 'обычный' in changed and 'Right.txt' not in changed
            assert press(ESC, 'Left.txt') == normal
            palette(True)
            changed = theme(2, 'крупный')
            assert 'Светлая палитра' in changed
            selected = press(ENTER, 'Left.txt')
            assert selected.count('▶') == 1 and 'Left.txt' in selected.split('▶')[1].splitlines()[0]
            palette(True)
            selected = press('\t' + DOWN, 'Right.txt')
            assert selected.count('▶') == 1 and 'Right.txt' in selected.split('▶')[1].splitlines()[0]
            reset = theme(4, 'Синяя палитра')
            assert 'обычный' in reset
            assert '▶' not in press(ESC, 'Right.txt')
            palette(False)
            options()
            page = press(DOWN * 4 + ENTER, 'Служба устройства не подключена')
            assert 'Left.txt' in page and 'Right.txt' in page
            options()
            press(DOWN * 2 + ENTER, 'Отзыв прав')
            press(DOWN * 2 + ENTER, 'Владелец Mix')
            options()
            press(END + ENTER, 'Документ Mix')
        finally:
            t.close()
    print('PASS: document font, keyboard help, two RGB palettes, active row marker, reset and notices')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    run(Path(sys.argv[1]).resolve())
