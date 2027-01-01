"""Two real PTYs in an NC_SDL_CHECK window, driven exclusively by SDL events."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from keyboard_sdl import Sdl, key, keycaps, press, tap


def pair(ui, left, right):
    # cat echoes each line twice (terminal echo and process output). Checking
    # columns catches a focus error even when both strings are still visible.
    ui.wait(left, 5, occurrences=2)
    frame = ui.wait(right, 5, occurrences=2)
    for word, side in ((left, 0), (right, 1)):
        columns = [row.index(word) for row in frame.splitlines() if word in row]
        assert len(columns) == 2 and all((x > 0) == side for x in columns), frame


def start(ui):
    ui.event('text terminal: "cat"')
    ui.event('Return')


def resume_first(ui, number):
    ui.event('Alt+T')
    frame = ui.wait(f'PTY #{number}', 5)
    assert frame.count('one') == 2, frame
    ui.event('Home')
    ui.event('Down')
    ui.event('Down')
    ui.event('Return')


def bounds(ui):
    ui.event('keybounds')
    x, y, w, h, cols, rows, cw, ch = map(int, (ui.tmp / 'sdl.bounds').read_text().split())
    keys = keycaps(ui)
    assert keys and all(x <= b.x - b.radius and b.x + b.radius < x + w and
                        y <= b.y - b.radius and b.y + b.radius < y + h for b in keys)
    return (x, y, w, h), cols, rows, cw, ch


def inner(ui):
    ui.event('innerbounds')
    return [tuple(map(int, row.split())) for row in (ui.tmp / 'sdl.inner').read_text().splitlines()]


def geometry(exe):
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        for name in ('Left', 'Right'):
            (root / name).mkdir()
            (root / name / f'{name}.txt').touch()
        ui = Sdl(str(exe), root, XKB_DEFAULT_LAYOUT='us')
        try:
            frame = ui.wait('Left.txt', 8)
            menu = frame.splitlines()[1].split()
            assert menu == [
                'Panel', 'Files', 'Commands', 'Applications', 'Processes', 'Options'], frame
            tap(ui, 'Panel')
            frame = ui.wait('Left > Панель', 5)
            assert 'Right.txt' in frame and 'Left.txt' not in frame, frame
            tap(ui, 'Panel')
            ui.wait('Left.txt', 5)
            ui.event('Tab')
            tap(ui, 'Panel')
            ui.event('End')
            frame = ui.wait('Обновить   Ctrl+R', 5)
            assert '17  Обновить' in frame and 'Right > Панель' in frame, frame
            assert 'По расширению' in frame and 'Сортировка закладок' not in frame, frame
            # Refresh ends the menu. Return to its first page for Terminal.
            ui.event('Home')
            tap(ui, 'Терминал   Ctrl+O')
            frame = ui.wait('Terminal   Ctrl+O', 5)
            assert 'Left.txt' in frame and 'Right.txt' not in frame
            ui.send('echo pane-log\r')
            ui.wait('[exit 0]', 6)
            ui.event('Alt+K')
            box, cols, rows, cw, ch = bounds(ui)
            # Two menu rows, prompt, panel title spacer and two function rows.
            half = (rows - 6)//2
            assert box == (cols//2*cw, (rows - 2 - half)*ch, (cols//2 - 1)*cw, half*ch), box
            ui.event('resize 880 620')
            box, cols, rows, cw, ch = bounds(ui)
            half = (rows - 6)//2
            assert box == (cols//2*cw, (rows - 2 - half)*ch, (cols//2 - 1)*cw, half*ch), box
            # The keyboard has a separate band in the right pane. Esc
            # restores the previous share without reaching the terminal.
            assert inner(ui) == [(1, 1, (rows-7)//2, rows-7, cols//2,
                                  rows-3-half, cols//2-1, 1)]
            ui.event('inner 1 hold 7')
            assert bounds(ui)[0] == (cols//2*cw, 12*ch, (cols//2 - 1)*cw, (rows-14)*ch)
            ui.event('Escape')
            assert bounds(ui)[0] == box
            # Drag through the terminal and through its live keyboard.
            # The other panel remains available, and releasing over a key
            # must not type anything or close the keyboard.
            for cut in (cols//2-8, cols//2+8):
                ui.event(f'divider {cut}')
                moved = bounds(ui)[0]
                assert moved == (cut*cw, (rows - 2 - half)*ch, (cols - cut - 1)*cw, half*ch), moved
                frame = ui.frame()
                assert 'pane-log' in frame and 'Left.txt' in frame, frame
            ui.event('divider reset')
            assert bounds(ui)[0] == box
            ui.event('Ctrl+O')
            assert not keycaps(ui) and not inner(ui) and 'Right.txt' in ui.frame()

            ui.event('Tab')
            ui.event('Ctrl+O')
            frame = ui.wait('pane-log', 5)
            assert 'Right.txt' in frame and 'Left.txt' not in frame
            ui.event('portrait')
            # The physical display turns. The fixed-width menu keeps its labels.
            assert ui.wait('Panel', 5).splitlines()[1].split() == menu
            tap(ui, '[+]')
            ui.wait('[−]', 5)
            ui.event('Alt+K')
            box, cols, rows, cw, ch = bounds(ui)
            ui.event('viewport')
            screen = int((ui.tmp / 'view.txt').read_text().split()[0])
            assert screen < cols*cw
            width, half = screen - 2*cw, (rows-1)//2*ch
            assert box == (0, rows*ch-half, width, half), box
            assert 'Right.txt' not in ui.frame()
            ui.event(f'inner 1 {rows - 13}')
            assert bounds(ui)[0] == (0, (rows-11)*ch, width, 11*ch)
            ui.event('inner 1 reset')
            assert bounds(ui)[0] == box
            tap(ui, '[Kbd]')
            assert not keycaps(ui) and 'Right.txt' not in ui.frame()
            ui.event('Alt+Return')
            ui.wait('Right.txt', 5)
            ui.event('Alt+K')
            # The terminal and its keyboard share the left pane. Moving
            # their inner divider changes the height of the keyboard.
            ui.event('resize 620 640')
            short, cols, rows, cw, ch = bounds(ui)
            width, half = (cols//2 - 1)*cw, (rows - 6)//2
            assert short == (0, (rows - 2 - half)*ch, width, half*ch), short
            ui.event('inner 1 14')
            assert bounds(ui)[0] == (0, 19*ch, width, (rows - 21)*ch)
            ui.event('inner 1 reset')
            assert bounds(ui)[0] == short
            # A taller viewport adds rows to both panes. Dragging the
            # outer divider now only changes the keyboard's width.
            ui.event('resize 540 1280')
            box, tall_cols, tall_rows, cw, ch = bounds(ui)
            assert tall_cols == cols and tall_rows > rows
            half = (tall_rows - 6)//2
            assert box == (0, (tall_rows - 2 - half)*ch, width, half*ch), box
            for cut in (20, 36):
                ui.event(f'divider {cut}')
                moved = bounds(ui)[0]
                assert moved == (0, box[1], (cut-1)*cw, box[3]), moved
                assert 'pane-log' in ui.frame()
            ui.event('divider reset')
            assert bounds(ui)[0] == box
            assert 'Right.txt' in ui.frame()
            tap(ui, '[Kbd]')
            ui.event('Ctrl+O')
            assert 'Right.txt' in ui.wait('Left.txt', 5)
        finally:
            ui.close()
    print('PASS SDL terminal menu, command log, divider drag, keyboard bounds, rotation and fullscreen')


def exercise(exe):
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        for name in ('Left', 'Right'):
            (root / name).mkdir()
            (root / name / f'{name}.txt').write_bytes(f'{name} document'.encode())
        ui = Sdl(str(exe), root, XKB_DEFAULT_LAYOUT='us')
        try:
            ui.wait('Left.txt', 8)
            start(ui)
            frame = ui.wait('cat', 5)
            assert 'Left.txt' not in frame and 'Right.txt' in frame, frame
            ui.send('alpha\r')
            ui.wait('alpha', 5, occurrences=2)

            # Opening a document on the file side must leave the PTY alone.
            ui.event('Tab')
            ui.event('Down')
            ui.event('F4')
            frame = ui.wait('Right document', 5)
            assert frame.count('alpha') == 2, frame
            ui.event('Tab')
            ui.send('shell')
            ui.wait('shell', 5)
            ui.event('Ctrl+Insert')
            ui.event('clipboard')
            assert (ui.tmp / 'sdl.clipboard').read_text() == 'shell'
            ui.event('Return')
            frame = ui.wait('shell', 5, occurrences=2)
            assert 'Right document' in frame and 'Edit *' not in frame, frame
            ui.event('Tab')
            ui.event('Escape')
            ui.wait('Right.txt', 5)
            start(ui)
            ui.wait('cat', 5, occurrences=2)
            ui.event('Alt+K')
            press(ui, 'US', 'b', 'e', 't', 'a', '↵')
            pair(ui, 'alpha', 'beta')
            ui.send('clip')
            frame = ui.wait('clip', 5)
            assert any('shell' in row and 'clip' in row for row in frame.splitlines()), frame
            ui.event('Ctrl+Insert')
            ui.event('clipboard')
            assert (ui.tmp / 'sdl.clipboard').read_text() == 'clip'
            ui.event('Return')
            ui.wait('clip', 5, occurrences=2)
            right = key(ui, 'US')

            # A keyboard stays with its owner while the outer layout changes.
            press(ui, 'F3')
            frame = ui.wait('beta', 5, occurrences=2)
            assert 'alpha' not in frame and key(ui, 'US').x < right.x, frame
            press(ui, '⇄', 'f', 'u', 'l', 'l', '↵')
            frame = ui.wait('full', 5, occurrences=2)
            assert 'alpha' in frame and 'beta' not in frame and '[−]' in frame, frame
            press(ui, '⇄')
            frame = ui.wait('beta', 5, occurrences=2)
            assert 'full' not in frame and '[−]' in frame, frame
            ui.event('Alt+Return')
            pair(ui, 'alpha', 'beta')
            pair(ui, 'full', 'beta')
            assert key(ui, 'US') == right
            ui.event('Ctrl+U')
            pair(ui, 'beta', 'alpha')
            left = key(ui, 'US')
            assert left.x < right.x
            press(ui, '⇄', 'p', 'e', 'e', 'r', '↵')
            pair(ui, 'beta', 'peer')
            assert key(ui, 'US') == right
            press(ui, '⇄', 'o', 'n', 'e', '↵')
            assert key(ui, 'US') == left
            tap(ui, '[Kbd]')
            pair(ui, 'one', 'peer')

            # A mouse click focuses a PTY without reopening it. Detaching
            # restores just that side's folder, with the child still alive.
            tap(ui, 'alpha')
            ui.send('two\r')
            pair(ui, 'one', 'two')
            ui.event('Ctrl+O')
            frame = ui.wait('Left.txt', 5)
            assert frame.count('one') == 2 and 'two' not in frame, frame
            resume_first(ui, 1)
            pair(ui, 'one', 'two')
            ui.event('Ctrl+D')
            frame = ui.wait('Left.txt', 5)
            assert frame.count('one') == 2, frame
            ui.event('Tab')
            ui.send('last\r')
            ui.wait('last', 5, occurrences=2)

            # Selecting the live session from its neighbour must transfer
            # the PTY, never draw the same process on both sides.
            ui.event('Tab')
            resume_first(ui, 2)
            frame = ui.wait('Right.txt', 5)
            assert frame.count('last') == 2 and 'Left.txt' not in frame, frame
            ui.event('Ctrl+D')
            frame = ui.wait('Left.txt', 5)
            assert 'Right.txt' in frame and 'last' not in frame, frame
        finally:
            ui.close()
    print('PASS SDL independent PTYs, peer editor, focus, keyboard, expand, swap, detach and return')


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit('usage: python3 -B panes_sdl.py /path/to/lmx_commander')
    if sys.platform.startswith('linux'):
        geometry(Path(sys.argv[1]).resolve())
        exercise(Path(sys.argv[1]).resolve())
