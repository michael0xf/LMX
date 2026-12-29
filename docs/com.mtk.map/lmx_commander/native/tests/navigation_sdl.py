"""Use mouse presses on both headers of an NC_SDL_CHECK build."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from keyboard_sdl import Sdl, cell_row, keycaps, press, tap


def buttons(ui, side=0):
    # Use the real layout captions. A double-cell lens takes two cells.
    labels = ('⎗', '↑▭', '↑🔍', 'all', '🔎↓', '▭↓', '⎘')
    hits = []
    for y, row in enumerate(ui.frame().splitlines()):
        cells = cell_row(row)
        while '⎗' in cells:
            start = cells.index('⎗')
            names = [cells.index(label, start) for label in labels]
            assert names == sorted(names), row
            hits.append((y, names))
            cells = cells[:start] + ' ' + cells[start+1:]
    return hits[side]


def click(ui, side, name, upper=False):
    y, (prev, up, backward, all_, forward, down, next_) = buttons(ui, side)
    b = (up - prev)
    x = {'prev': prev, 'up': up, 'back': backward, 'all': all_, 'find': all_ + b,
         'forward': forward, 'down': down, 'next': next_}[name]
    ui.event(f'tap {x + b//2} {y - int(upper)}')


def laptop(ui):
    # No system override. Fn changes only the four arrow positions,
    # independently of the alphabet and without consuming Ctrl.
    def arrows():
        return [k.label for k in keycaps(ui) if k.row == 6 and k.index in (2, 3, 6, 7)]

    ui.event('layouts')
    tap(ui, '[Kbd]')
    press(ui, 'US')
    ui.event('Ctrl+Home')
    plain = keycaps(ui)
    press(ui, 'Fn')
    assert arrows() == ['Hom', 'End', 'PgU', 'PgD']
    assert keycaps(ui)[:-9] == plain[:-9]
    press(ui, 'Fn')
    assert keycaps(ui) == plain
    press(ui, 'Fn', 'PgD')
    assert arrows() == ['←', '→', '↑', '↓']
    paged = ui.frame()
    press(ui, '#+=', 'Fn', 'PgU', 'US')
    first = ui.frame()
    assert first != paged
    ui.event('PageDown')
    assert ui.frame() == paged
    ui.event('PageUp')
    assert ui.frame() == first
    for button, event in (('Hom', 'Home'), ('End', 'End')):
        ui.event('Right')
        before = ui.frame()
        press(ui, 'Fn', button)
        after = ui.frame()
        ui.event(event)
        assert before != after and ui.frame() == after
    for button, event in (('End', 'Ctrl+End'), ('Hom', 'Ctrl+Home')):
        press(ui, 'Ctrl', 'Fn', button)
        after = ui.frame()
        ui.event(event)
        assert ui.frame() == after
    tap(ui, '[Kbd]')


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
    ui.event('text pty cat')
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
    ui.wait('Right > Tools', 5)
    ui.event('Ctrl+G')
    ui.wait('Find rows', 5)
    ui.send('кальк\t\r')
    menu = ui.wait(' 2 / ', 5)
    assert 'Right > Tools' in menu and ' 2  Калькулятор' in menu, menu
    assert 'Enter Calculate' not in menu and 'Left-00.txt' in menu, menu
    ui.event('Return')
    ui.wait('Enter Calculate', 5)
    ui.event('Escape')
    ui.wait(' 2  Калькулятор', 5)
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
            ui.wait('Bottom', 5)
            click(ui, 1, 'find')
            tap(ui, '[Kbd]')
            press(ui, 'US', 'Fn', 'Hom', 'Del', 'Del', 'Del', 'Del', 'Del', 'Del', 'Del',
                  '1', '2', '0', '↵')
            ui.wait('row 120', 4)
            click(ui, 0, 'prev')
            assert 'Edit *' not in ui.frame()
            tap(ui, '[Kbd]')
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
    exercise(Path(sys.argv[1]).resolve())
