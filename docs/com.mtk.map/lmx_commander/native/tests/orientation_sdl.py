"""Rotate the physical viewport while the two panes and Klava share one canvas."""
from pathlib import Path
from struct import unpack_from
import sys
from tempfile import TemporaryDirectory
from time import monotonic, sleep
from typing import NamedTuple

from keyboard_sdl import Sdl, cell_row, key, keycaps
from panes_sdl import bounds


class View(NamedTuple):
    width: int
    height: int
    offset: int
    bar: int
    canvas_width: int
    canvas_height: int
    cw: int
    ch: int


def viewport(ui):
    ui.event('viewport')
    view = View(*map(int, (ui.tmp / 'view.txt').read_text().split()))
    with (ui.tmp / 'view.bmp').open('rb') as img:
        w, h = unpack_from('<ii', img.read(26), 18)
    assert (w, abs(h)) == (view.width, view.height), view
    return view


def touch(ui, x, y):
    for phase in ('down', 'up'):
        ui.event(f'finger {phase} {x} {y}')


def hit(ui, x, y):
    sleep(.30)  # Physical coordinates settle after the focus animation.
    # Keycaps and header cells are on the canvas. Reach an offscreen
    # target using the real scrollbar, then touch its visible coordinates.
    view = viewport(ui)
    if not view.offset <= x < view.offset + view.width:
        assert view.bar > 0, view
        touch(ui, x * view.width // view.canvas_width, view.height - view.bar // 2)
        view = viewport(ui)
    assert 0 <= x - view.offset < view.width and y < view.height - view.bar, (x, y, view)
    touch(ui, x - view.offset, y)


def type_key(ui, label):
    cap = key(ui, label)
    hit(ui, cap.x, cap.y)


def split(ui, cols):
    frame = ui.wait('[+]', 5, occurrences=2)
    view = viewport(ui)
    cols = min(cols, view.width*19//(10*view.cw))
    # A short pane above Klava can use a one-line navigation strip while
    # its neighbour still draws a double-height strip. Titles stay aligned.
    buttons = sorted((x, y) for y, line in enumerate(frame.splitlines())
                     for x, char in enumerate(cell_row(line)) if char == '↻')
    assert len(buttons) == 2 and buttons[0][0] < cols // 2 <= buttons[1][0], frame
    rows = frame.splitlines()
    assert 'Panel' in rows[1] and rows[2].lstrip().startswith('>'), frame
    # The prompt follows the active pane without shifting the grid.
    start = rows[2].index(">") * view.cw
    assert 0 <= start <= view.canvas_width-view.width+view.cw-1, (view, rows[2])
    title = rows[4]
    assert title.count('[+]') == 2 and 'Left' in title and 'Right' in title, frame
    assert title.index('Left') < title.index('Right'), frame
    view = viewport(ui)
    assert view.canvas_width == cols * view.cw and view.canvas_height + view.bar == view.height, view
    assert view.canvas_height // view.ch == len(frame.splitlines()), (view, frame)
    assert 0 < view.bar < view.height and view.canvas_width > view.width, view
    return view, buttons


def rotate(ui, cols, portrait, side, upper=False):
    view, buttons = split(ui, cols)
    x, y = buttons[side]
    # A single-height strip is directly below the title on row 4.
    upper = upper and y > 5
    hit(ui, x * view.cw + view.cw // 2, (y - int(upper)) * view.ch + view.ch // 2)
    deadline = monotonic() + 5
    while monotonic() < deadline:
        after = viewport(ui)
        if (after.height > after.width) == portrait and after.width != after.height:
            assert after.canvas_height != view.canvas_height
            return split(ui, cols)[0]
    raise AssertionError((x, y, portrait, view, after, ui.frame()))


def keyboard(ui, side):
    box, cols, _, cw, _ = bounds(ui)
    x, _, width, _ = box
    if side:
        assert x >= cols * cw // 2, box
    else:
        assert x + width <= cols * cw // 2, box
    return box


def exercise(exe, scale):
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        for folder in ('Left', 'Right'):
            (root / folder).mkdir()
            (root / folder / (folder[0] + '.txt')).touch()
        # Check both the default and an explicitly selected logical width.
        cols = 80 if scale == 1 else 100
        config = {} if scale == 1 else {'LMX_SDL_COLS': str(cols)}
        ui = Sdl(exe, root, LMX_SDL_HIDPI=str(scale - 1), LMX_SDL_TEST_FONT='20', **config)
        try:
            ui.wait('L.txt', 6)
            width = min(700, cols * viewport(ui).cw // scale - 80)
            ui.event(f'resize {width} {min(540, width - 80)}')
            draft = 'aб'
            ui.send(draft)
            ui.wait('> ' + draft, 4)
            original, _ = split(ui, cols)
            rotate(ui, cols, True, 0, upper=True)
            assert '> ' + draft in ui.wait('R.txt', 4)
            back = rotate(ui, cols, False, 0)
            assert (back.width, back.height) == (original.width, original.height)
            for side in (0, 1):
                if side:
                    ui.event('Tab')
                ui.event('Alt+K')
                if not side:
                    type_key(ui, 'US')
                before = keyboard(ui, side)
                type_key(ui, 'z')
                draft += 'z'
                ui.wait('> ' + draft, 4)
                rotate(ui, cols, True, side)
                portrait = keyboard(ui, side)
                type_key(ui, 'x')
                draft += 'x'
                ui.wait('> ' + draft, 4)
                # The peer receives Klava without changing either pane's size.
                type_key(ui, '⇄')
                split(ui, cols)
                other = keyboard(ui, 1 - side)
                assert other[1:] == portrait[1:] and other[0] != portrait[0], (portrait, other)
                type_key(ui, 'c')
                draft += 'c'
                ui.wait('> ' + draft, 4)
                type_key(ui, '⇄')
                split(ui, cols)
                assert keyboard(ui, side) == portrait
                rotate(ui, cols, False, side, upper=True)
                assert keyboard(ui, side) == before
                assert '> ' + draft in ui.frame()
                ui.event('Alt+K')
                assert not keycaps(ui)
        finally:
            ui.close()


if __name__ == '__main__':
    for scale in (1, 2):
        exercise(str(Path(sys.argv[1]).resolve()), scale)
        print(f'PASS SDL {scale}x physical rotation, side-by-side panes, draft, Klava and swap')
