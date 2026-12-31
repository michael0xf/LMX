"""Use the displayed orientation button with live panel and keyboard state."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from time import monotonic
from struct import unpack_from
from keyboard_sdl import Sdl, cell_row, keycaps, press


def dimensions(ui):
    ui.event('snapshot')
    with (ui.tmp / 'sdl.bmp').open('rb') as img:
        w, h = unpack_from('<ii', img.read(26), 18)
    return w, abs(h)


def rotate(ui, portrait, upper=False):
    frame = ui.wait('↻', 4)
    rows = [(y, cell_row(row)) for y, row in enumerate(frame.splitlines()) if '↻' in row]
    y, row = rows[-1]
    x = row.rindex('↻') + 1
    ui.event(f'tap {x} {y - int(upper)}')
    deadline = monotonic() + 4
    while monotonic() < deadline:
        w, h = dimensions(ui)
        if (h > w) == portrait and w != h:
            return w, h
    raise AssertionError((x, y, portrait, w, h, ui.frame()))


def exercise(exe, scale):
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        for folder in ('Left', 'Right'):
            (root / folder).mkdir()
        (root / 'Left/test.txt').touch()
        ui = Sdl(exe, root, LMX_SDL_HIDPI=str(scale - 1))
        try:
            ui.wait('test.txt', 6)
            ui.event('resize 780 500')
            ui.send('aб')
            ui.wait('> aб', 4)
            original = dimensions(ui)
            rotate(ui, True, True)
            assert '> aб' in ui.wait('test.txt', 4)
            back = rotate(ui, False)
            print('dimensions', scale, original, back, flush=True)
            assert back == original
            ui.event('Alt+K')
            press(ui, 'US', 'z')
            ui.wait('> aбz', 4)
            rotate(ui, True)
            assert keycaps(ui)
            press(ui, 'x')
            ui.wait('> aбzx', 4)
            rotate(ui, False)
            assert '> aбzx' in ui.frame() and keycaps(ui)
        finally:
            ui.close()


if __name__ == '__main__':
    for scale in (1, 2):
        exercise(str(Path(sys.argv[1]).resolve()), scale)
        print(f'PASS SDL {scale}x manual rotation, both header rows, draft and Klava')
