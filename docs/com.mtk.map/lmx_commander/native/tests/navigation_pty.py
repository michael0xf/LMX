"""Click actual Unicode header cells and history links in the terminal port."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import time

from terminal import Terminal


def click(ui, label, side, *, offset=0):
    # Terminal.frame() already expands wide glyphs to cells. Convert
    # from these zero-based positions to the 1-based SGR coordinates.
    for y, row in enumerate(ui.frame().splitlines()):
        x = row.find(label, side * (ui.w // 2), (side + 1) * (ui.w // 2))
        if x >= 0:
            ui.send(f'\033[<0;{x + 1 + offset};{y + 1}M')
            return
    raise AssertionError((label, ui.frame()))


def headers(ui, width, height, *, basic=False):
    ui.resize(width, height)
    frame = ui.wait('home.txt')
    title = frame.splitlines()[2]
    half = width // 2
    assert '/Left' in title[:half] and '/Right' in title[half:] and title.count('…') == 2, title
    rows = [row for row in frame.splitlines() if 'Поиск' in row]
    assert len(rows) == 1, frame
    labels = (('<', '^-', '^?', 'all', 'Поиск', '[Kbd]', '?v', '-v', '>') if basic else
              ('⇞', '↑▭', '↑⌕', 'all', 'Поиск', '[Kbd]', '⌕↓', '▭↓', '⇟'))
    for start in (0, half):
        bar = rows[0][start:start + half]
        assert all(label in bar for label in labels), bar
        order = [bar.index(label) for label in labels]
        assert order == sorted(order), bar
    assert not any(char in rows[0] for char in '⎗⎘🔍🔎'), rows[0]


def check(exe, root):
    # The common prefix alone exceeds both panes. The two working folders
    # and the closest history link must still be readable and clickable.
    root /= 'длинный-общий-путь-для-проверки-истории-и-папок'
    (root / 'Left').mkdir(parents=True)
    for index in range(75):
        (root / 'Left' / f'L-{index:02d}.txt').touch()
    (root / 'Left/Книга.txt').touch()
    (root / 'Right/Ж/Ю').mkdir(parents=True)
    (root / 'Right/home.txt').touch()
    (root / 'Right/Ж/one.txt').touch()
    (root / 'Right/Ж/Ю/two.txt').touch()
    env = dict(LMX_APPLICATIONS='', LMX_APP_DIR=str(root))
    ui = Terminal(exe, root, **env)
    try:
        for width, height in ((52, 18), (54, 18), (60, 24), (80, 25)):
            headers(ui, width, height)

        # On the other side, follow history links in the lifted title row.
        ui.send('\t\033[B\r\033[B\r')
        ui.wait('two.txt')
        ui.send('\t')
        ui.wait('two.txt')
        click(ui, 'Ж \\ ', 1)
        ui.wait('one.txt')
        click(ui, ' \\ Ю', 1, offset=3)
        ui.wait('two.txt')

        click(ui, '⇟', 0)
        after = ui.wait('two.txt')
        assert 'L-00.txt' not in after, after
        click(ui, '⇞', 0)
        ui.wait('L-00.txt')
        ui.send('\033[6~')
        assert ui.wait('two.txt') == after
        ui.send('\033[H')
        ui.wait('L-00.txt')
        click(ui, '▭↓', 0)
        part = ui.wait('two.txt')
        assert 'L-00.txt' not in part and part != after, part
        click(ui, '↑▭', 0)
        ui.wait('L-00.txt')

        ui.send('unfinished')
        ui.wait('unfinished')
        click(ui, 'Поиск', 0)
        ui.send('l-68')
        ui.wait('l-68')
        click(ui, '⌕↓', 0, offset=1)
        ui.wait('L-68.txt')
        # Home belongs to the unfinished command line. Move a page using
        # the panel's own button, then search backwards across the end.
        click(ui, '⇞', 0)
        assert 'L-68.txt' not in ui.wait('two.txt')
        click(ui, '↑⌕', 0, offset=1)
        ui.wait('L-68.txt')
        click(ui, 'Поиск', 1)
        ui.send('two\r')
        frame = ui.wait('two.txt', occurrences=2)
        assert 'unfinished' in frame and 'l-68' in frame, frame
        click(ui, 'all', 0)
        ui.wait('Matches 1')
        ui.send('\033')
        ui.wait('unfinished')
        ui.resize(24, 9)
        tiny = ui.wait('Resize')
        assert '⇞' not in tiny and '[Kbd]' not in tiny, tiny
        ui.resize(80, 25)
        ui.wait('⇞', occurrences=2)
    finally:
        ui.close()

    ui = Terminal('/usr/bin/env', root, arguments=('TERM=linux', str(exe)), **env)
    try:
        headers(ui, 60, 24, basic=True)
        click(ui, 'Поиск', 0)
        ui.send('Книг')
        ui.wait('Книг')
        click(ui, '?v', 0, offset=1)
        ui.wait('Книга.txt')
    finally:
        ui.close()

    # Plain output has no cursor positioning; inspect the bytes directly.
    ui = Terminal('/usr/bin/env', root, arguments=('TERM=dumb', str(exe)), **env)
    try:
        ui.resize(80, 25)
        end = time.monotonic() + 30
        while b'home.txt' not in ui.raw and time.monotonic() < end and ui.app.poll() is None:
            ui.read_output(.1)
        assert b'home.txt' in ui.raw and b'L-00.txt' in ui.raw, ui.raw[-640:]
        assert b'\033' not in ui.raw and 'Поиск'.encode() not in ui.raw, ui.raw[-640:]
    finally:
        ui.close()
    print('PASS terminal navigation, paging, search, history, resize, TERM=linux and TERM=dumb')


if __name__ == '__main__':
    with TemporaryDirectory() as tmp:
        check(Path(sys.argv[1]).resolve(), Path(tmp))
