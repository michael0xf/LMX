"""Use mouse presses on both headers of an NC_SDL_CHECK build."""
import os
import re
from pathlib import Path
from struct import unpack_from
import sys
from tempfile import TemporaryDirectory
from time import monotonic, sleep

from keyboard_sdl import Sdl, cell_row, keycaps, press, tap
from orientation_sdl import viewport


def grid_resizer(ui, density=1):
    # Divider ratios and line wrapping depend on the available cells. Read
    # the initial ASCII menu row and actual canvas instead of assuming 10x20.
    ui.event('snapshot')
    with (ui.tmp / 'sdl.bmp').open('rb') as bmp:
        width, height = unpack_from('<ii', bmp.read(26), 18)
    ui.event('frame')
    frame = (ui.tmp / 'sdl.frame').read_text(encoding='utf-8').splitlines()
    cw, ch = width // len(frame[0]), abs(height) // len(frame)

    def resize(cols, rows):
        ui.event(f'resize {cols * cw // density} {rows * ch // density}')

    return resize


def buttons(ui, side=0):
    # Use the real layout captions. A double-cell lens takes two cells.
    labels = ('⎗', '↑▭', '↑🔍', 'all', '🔎↓', '▭↓', '⎘')
    hits = []
    for y, row in enumerate(ui.frame().splitlines()):
        cells = cell_row(row)
        while '⎗' in cells:
            start = cells.index('⎗')
            end = cells.index('⎘', start) + 1
            names = [cells.find(label, start, end) for label in labels]
            active = [x for x in names if x >= 0]
            assert active == sorted(active), row
            hits.append((y, names))
            cells = cells[:start] + ' ' + cells[start+1:]
    return hits[side]


def click(ui, side, name, upper=False):
    y, (prev, up, backward, all_, forward, down, next_) = buttons(ui, side)
    b = up - prev if up >= 0 else backward - prev
    find = all_ if all_ >= 0 else backward
    x = {'prev': prev, 'up': up, 'back': backward, 'all': all_, 'find': find + b,
         'forward': forward, 'down': down, 'next': next_}[name]
    assert x >= 0, (side, name, ui.frame())
    ui.event(f'tap {x + b//2} {y - int(upper)}')


def follow(ui, label):
    # Use only the displayed links. Directory labels can also occur
    # inside the current path and in either file column.
    frame = ui.frame()
    for y, row in enumerate(frame.splitlines()):
        if ' > ' in row and label in row:
            ui.event(f'tap {row.index(label) + len(label) // 2} {y}')
            return
    raise AssertionError((label, frame))


def selected_path(ui, suffix):
    tap(ui, 'Files')
    tap(ui, 'Скопировать путь')
    ui.event('clipboard')
    path = (ui.tmp / 'sdl.clipboard').read_text()
    assert path.endswith(suffix), (path, suffix, ui.frame())


def folder_actions(exe):
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / 'Left').mkdir()
        (root / 'Right/zz.dir').mkdir(parents=True)
        for name in ('a.zzz', 'right.txt', 'x.aaa'):
            (root / 'Right' / name).touch()
        for name, size, date in [('aa.txt', 3, 100), ('bb.txt', 8, 200), ('cc.txt', 1, 300)]:
            file = root / 'Left' / name
            file.write_text('x' * size)
            os.utime(file, (date, date))
        ui = Sdl(str(exe), root)
        try:
            ui.wait('aa.txt', 8)
            ui.event('Down')
            tap(ui, 'Files')
            # At 80 columns the Files menu occupies one list. Widen the
            # live menu to exercise its divider and arrow navigation too.
            narrow = ui.wait('Архивы ZIP', 5).splitlines()
            view, archive = (next(i for i, row in enumerate(narrow) if title in row)
                             for title in ('Просмотр', 'Архивы ZIP'))
            assert view < archive, narrow
            ui.event('End')
            ui.wait('По размеру', 5)
            ui.event('Home')
            ui.event('columns 136')
            menu = ui.wait('По размеру', 5)
            y, row = next((i, row) for i, row in enumerate(menu.splitlines())
                          if 'Просмотр' in row and 'Распаковать' in row)
            sep = row.index('│')
            assert row.index('Просмотр') < sep < row.index('Распаковать'), menu
            ui.event(f'tap {sep} {y}')
            assert 'По размеру' in ui.frame()
            ui.event('Right')
            ui.wait('Распаковать', 5, occurrences=2)
            ui.event('Left')
            ui.wait('Просмотр', 5, occurrences=2)
            tap(ui, 'Files')
            assert 'По размеру' not in ui.frame()
            for caption, expected in [('По размеру', ['bb.txt', 'aa.txt', 'cc.txt']),
                                      ('По дате', ['cc.txt', 'bb.txt', 'aa.txt']),
                                      ('По имени', ['aa.txt', 'bb.txt', 'cc.txt'])]:
                tap(ui, 'Files')
                tap(ui, caption)
                frame = ui.wait('aa.txt', 4)
                # A short directory fills the first column before the second.
                rows = [row.split('│', 1) for row in frame.splitlines() if '│' in row]
                files = [re.findall(r'[abc]{2}\.txt', '\n'.join(col)) for col in zip(*rows)]
                assert files == [expected, []], frame
            # Reordering a snapshot keeps the selected path, including the extension.
            selected_path(ui, '/Left/aa.txt')
            ui.event('Tab')
            ui.event('Down')
            ui.event('Down')
            tap(ui, 'Panel')
            assert 'aa.txt' in ui.wait('По расширению', 5)
            tap(ui, 'По расширению')
            selected_path(ui, '/Right/a.zzz')
            tap(ui, 'Panel')
            tap(ui, 'Обновить')
            ui.event('Home')
            ui.event('Down')
            selected_path(ui, '/Right/zz.dir')
            ui.event('Down')
            selected_path(ui, '/Right/x.aaa')
            tap(ui, 'Panel')
            tap(ui, 'Обратный порядок')
            selected_path(ui, '/Right/x.aaa')
            ui.event('Home')
            ui.event('Down')
            selected_path(ui, '/Right/zz.dir')
            ui.event('Down')
            selected_path(ui, '/Right/a.zzz')
            ui.event('Tab')
            selected_path(ui, '/Left/aa.txt')
            tap(ui, 'Panel')
            tap(ui, 'Этот каталог')
            frame = ui.wait('aa.txt', 5, occurrences=2)
            assert 'right.txt' not in frame, frame
        finally:
            ui.close()
    print('PASS SDL menu toggle, sort, copy path and clone folder')


def history(exe):
    with TemporaryDirectory() as tmp:
        # An absolute prefix alone used to consume both neighbours.
        root = Path(tmp) / ('длинное-название-' * 7)
        root.mkdir()
        (root / 'Left').mkdir()
        (root / 'Left/fixed.txt').touch()
        (root / 'Right/Шаг/Два').mkdir(parents=True)
        (root / 'Right/home.txt').touch()
        (root / 'Right/Шаг/one.txt').touch()
        (root / 'Right/Шаг/Два/two.txt').touch()
        ui = Sdl(str(exe), root, LMX_SDL_HIDPI='1')
        try:
            ui.wait('home.txt', 8)
            ui.event('Tab')
            ui.send('\033[B\r\033[B\r')
            ui.wait('two.txt', 5)
            ui.event('Tab')
            # Skip an intermediate level while the opposite pane owns
            # focus. The retained forward branch must still be clickable.
            trail = 'Right > Шаг > Два'
            before = ui.wait(trail, 5).splitlines()
            y = next(i for i, row in enumerate(before) if trail in row)
            x = cell_row(before[y]).index('Два') + 1
            follow(ui, 'Right')
            frame = ui.wait('home.txt', 5)
            assert trail in frame and 'fixed.txt' in frame, frame
            assert cell_row(frame.splitlines()[y]).index('Два') + 1 == x, frame
            ui.event(f'tap {x} {y}')
            ui.wait('two.txt', 5)
            ui.event('Ctrl+U')
            ui.event('portrait')
            ui.wait('Panel', 5)
            follow(ui, 'Шаг')
            ui.wait('one.txt', 5)
            ui.event('Ctrl+F')
            ui.wait('two.txt', 5)
            follow(ui, 'Right')
            ui.wait('home.txt', 5)
            ui.event('Alt+Y')
            frame = ui.wait('Приложения', 5)
            assert 'Right > Приложения' in frame and ' > Шаг' not in frame, frame
            follow(ui, 'Right')
            ui.wait('home.txt', 5)
            follow(ui, 'Приложения')
            ui.wait('Приложения', 5)
            ui.event('Escape')
            ui.wait('home.txt', 5)
            # A second click in the field positions the UTF-8 caret.
            # Both the raised and the regular half accept clicks.
            click(ui, 1, 'find', upper=True)
            ui.event('text абвг')
            frame = ui.wait('абвг', 5)
            y, _ = buttons(ui, 1)
            # The first click also moved focus to the right. A tap queued
            # mid-glide may reach a different cell by the next SDL event.
            deadline = monotonic() + 3
            view = viewport(ui)
            while view.offset != view.canvas_width - view.width and monotonic() < deadline:
                sleep(.015)
                view = viewport(ui)
            assert view.offset == view.canvas_width - view.width > 0, view
            x = cell_row(frame.splitlines()[y]).index('абвг')
            ui.event(f'tap {x + 2} {y}')
            ui.event('text X')
            frame = ui.wait('абXвг', 5)
            assert 'fixed.txt' in frame and 'home.txt' in frame, frame
            ui.event('Escape')
        finally:
            ui.close()
    print('PASS SDL HiDPI history, multi-level links, swap, rotation and search caret')


def editor_keyboard(ui):
    # The editor in this scenario is the second pane. The first pane
    # keeps its own launcher in both landscape and portrait.
    hits = [(m.start() + 2, y) for y, row in enumerate(ui.wait('[Kbd]', 5).splitlines())
            for m in re.finditer(r'\[Kbd\]', cell_row(row))]
    assert len(hits) == 2, ui.frame()
    x, y = hits[1]
    ui.event(f'tap {x} {y}')


def laptop(ui):
    # No system override. Fn changes only the four arrow positions,
    # independently of the alphabet and without consuming Ctrl.
    def arrows():
        return [k.label for k in keycaps(ui) if k.row == 6 and k.index in (2, 3, 6, 7)]

    ui.event('layouts')
    editor_keyboard(ui)
    press(ui, 'US')
    ui.event('Ctrl+Home')
    plain = keycaps(ui)
    press(ui, 'Fn')
    assert arrows() == ['Hom', 'End', 'PgU', 'PgD']
    assert keycaps(ui)[:-9] == plain[:-9]
    press(ui, 'Fn')
    assert keycaps(ui) == plain
    press(ui, 'Fn', 'PgD')
    assert arrows() == ['Hom', 'End', 'PgU', 'PgD']
    paged = ui.frame()
    press(ui, '#+=', 'PgU', 'US')
    first = ui.frame()
    assert first != paged
    ui.event('PageDown')
    assert ui.frame() == paged
    ui.event('PageUp')
    assert ui.frame() == first
    for button, event in (('Hom', 'Home'), ('End', 'End')):
        ui.event('Right')
        before = ui.frame()
        press(ui, button)
        after = ui.frame()
        ui.event(event)
        assert before != after and ui.frame() == after
    press(ui, 'Ctrl')
    for button, event in (('End', 'Ctrl+End'), ('Hom', 'Ctrl+Home')):
        press(ui, button)
        after = ui.frame()
        ui.event(event)
        assert ui.frame() == after
    press(ui, 'Ctrl', 'Fn')
    assert arrows() == ['←', '→', '↑', '↓']
    editor_keyboard(ui)


def long_query(ui):
    click(ui, 0, 'find')
    ui.event('text 012345678901234567890123456789-last')
    frame = ui.wait('-last', 5)
    assert frame.count('[Kbd]🔎↓') == 2, frame
    tap(ui, '[Kbd]')
    press(ui, 'US', '⌫', 'x')
    frame = ui.wait('-lasx', 5)
    assert frame.count('[Kbd]🔎↓') == 2, frame
    tap(ui, '[Kbd]')
    assert not keycaps(ui)
    ui.event('Escape')


def terminal(ui):
    # Two copies per line (TTY echo and cat). Only the query field should
    # contribute a third ELL. A leaked Return would also add a blank line.
    ui.event('text terminal: "cat"')
    ui.event('Return')
    ui.wait('cat', 5)
    ui.event('text HELLO')
    ui.event('Return')
    ui.wait('HELLO', 5, occurrences=2)
    click(ui, 0, 'find')
    ui.event('text ELL')
    ui.event('Return')
    ui.event('text WORLD')
    ui.event('Return')
    frame = ui.wait('WORLD', 5, occurrences=2)
    rows = [row.split()[0] if row.split() else '' for row in frame.splitlines()]
    first = rows.index('HELLO')
    assert frame.count('ELL') == 3 and rows[first:first+4] == ['HELLO']*2 + ['WORLD']*2, frame
    ui.event('Ctrl+D')
    ui.wait('Left-00.txt', 6)


def find_tool(ui):
    # A search result positions the cursor. Only the next Return opens it.
    ui.event('Tab')
    ui.event('Alt+Y')
    ui.wait('Приложения', 5)
    ui.event('Ctrl+G')
    ui.wait('Find rows', 5)
    ui.send('кальк\t\r')
    menu = ui.wait('Калькулятор.link', 5)
    assert 'Приложения' in menu and 'Калькулятор.link' in menu, menu
    assert 'Calculator.lmx' not in menu and 'Left-00.txt' in menu, menu
    ui.event('Return')
    ui.wait('Calculator.lmx', 5)
    ui.event('Escape')
    ui.wait('Right-00.txt', 5)
    ui.event('Tab')


def exercise(exe):
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        for directory in ['Left', 'Right']:
            (root / directory).mkdir()
            for i in range(75):
                (root / directory / f'{directory}-{i:02d}.txt').touch()
        document = root / 'Left/Left-00.txt'
        original = ''.join(f'row {i:03d}\n' for i in range(130))
        document.write_bytes(original.encode())
        ui = Sdl(str(exe), root)
        try:
            ui.wait('Left-00.txt', 8)
            find_tool(ui)
            for side in (0, 1):
                click(ui, side, 'next', upper=True)
                after = ui.frame()
                click(ui, side, 'prev')
                ui.wait(('Left', 'Right')[side]+'-00.txt', 4)
                ui.event('PageDown')
                assert ui.frame() == after
                ui.event('Home')
                click(ui, side, 'down')
                part = ui.frame()
                assert after != part
                click(ui, side, 'up')
                assert ui.frame() != part
                ui.event('Home')
            ui.event('text unfinished')
            click(ui, 0, 'find')
            ui.event('text left-64')
            click(ui, 0, 'forward')
            ui.wait('Left-64.txt', 4)
            click(ui, 1, 'find')
            ui.event('text right-51')
            ui.event('Return')
            frame = ui.wait('Right-51.txt', 4)
            assert 'unfinished' in frame and 'left-64' in frame and 'right-51' in frame, frame
            click(ui, 0, 'all')
            ui.wait('Matches 1', 4)
            ui.event('Escape')
            ui.wait('unfinished', 4)
            ui.event('Escape')
            ui.event('Home')
            ui.event('Down')
            ui.event('F3')
            ui.wait('row 000', 4)
            ui.event('F3')
            ui.wait('[−]', 4)
            click(ui, 0, 'next', upper=True)
            assert 'row 000' not in ui.frame()
            click(ui, 0, 'prev')
            ui.wait('row 000', 4)
            ui.event('Escape')
            ui.wait('Left-00.txt', 4)
            click(ui, 1, 'next')
            after = ui.frame()
            click(ui, 1, 'prev')
            ui.wait('row 000', 4)
            ui.event('PageDown')
            assert ui.frame() == after
            click(ui, 1, 'prev')
            click(ui, 1, 'find')
            ui.event('text row 093')
            click(ui, 1, 'back')
            ui.wait('row 093', 4)
            click(ui, 1, 'all')
            ui.wait('All documents', 4)
            ui.event('Escape')
            ui.event('F4')
            ui.wait('F2 Save', 4)
            laptop(ui)
            ui.event('portrait')
            ui.wait('Panel', 5)
            click(ui, 1, 'find')
            editor_keyboard(ui)
            press(ui, 'US', 'Fn', 'Hom', 'Del', 'Del', 'Del', 'Del', 'Del', 'Del', 'Del',
                  '1', '2', '0', '↵')
            ui.wait('row 120', 4)
            click(ui, 0, 'prev')
            assert 'Edit *' not in ui.frame()
            editor_keyboard(ui)
            ui.event('Escape')
            ui.wait('Left-00.txt', 4)
            assert document.read_bytes() == original.encode()
            if sys.platform.startswith('linux'):
                terminal(ui)
            long_query(ui)
        finally:
            ui.close()
    print('PASS SDL pane headers, paging, wrapped find, all, keyboard and draft isolation')


if __name__ == '__main__':
    program = Path(sys.argv[1]).resolve()
    folder_actions(program)
    history(program)
    exercise(program)
