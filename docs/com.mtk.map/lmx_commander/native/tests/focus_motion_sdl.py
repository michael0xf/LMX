"""Run with a Linux NC_SDL_CHECK build. Measure the actual window and canvas."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from time import monotonic, sleep

from PIL import Image, ImageChops
from keyboard_sdl import Sdl, press
from orientation_sdl import viewport
from panes_sdl import bounds


def capture(ui):
    ui.event('snapshot')
    return Image.open(ui.tmp / 'sdl.bmp').convert('RGB')


def check(ui):
    ui.wait('short.txt', 6)
    for w in (350, 410, 500, 1000, 350):
        ui.event(f'resize {w} 940')
        view = viewport(ui)
        assert view.canvas_width == min(80, 19 * view.width // (10 * view.cw)) * view.cw
    ui.event('Alt+K')
    for right in (True, False):
        press(ui, '⇄')
        offsets = []
        limit = view.canvas_width - view.width
        deadline = monotonic() + 2
        while monotonic() < deadline:
            offsets.append(viewport(ui).offset)
            if offsets[-1] == (limit if right else 0):
                break
            sleep(.015)
        assert offsets[-1] == (limit if right else 0), offsets
        assert any(0 < x < limit for x in offsets), offsets
        assert offsets == sorted(offsets, reverse=not right), offsets
        (x, _, w, _), *_ = bounds(ui)
        assert offsets[-1] <= x < x+w <= offsets[-1]+view.width
        if right:
            ui.send("abc")
        frame = ui.wait("> abc", 4)
        prompt = next(row for row in frame.splitlines() if "> abc" in row)
        x = prompt.index("> abc") * view.cw
        assert offsets[-1] <= x and x+6*view.cw <= offsets[-1]+view.width, prompt
    ui.send("\x7f" * 3)
    ui.event('Alt+K')
    ui.event('resize 850 860')
    view = viewport(ui)
    ui.event('Down')
    ui.event('Return')
    rows = ui.wait('alpha', 3).splitlines()
    row = next(i for i, line in enumerate(rows) if 'Left > alpha' in line)
    ui.event(f'tap {rows[row].index("Left")+2} {row-1}')
    ui.wait('short.txt', 3)
    ui.event('Home')
    for _ in range(3):
        ui.event('Down')
        a = capture(ui)
        sleep(1.4)
        b = capture(ui)
        box = ImageChops.difference(a, b).getbbox()
        assert box and box[3]-box[1] <= view.ch, box


if __name__ == '__main__':
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        for name in ('Left', 'Right'):
            folder = root / name
            folder.mkdir()
            (folder / 'alpha').mkdir()
            (folder / 'short.txt').touch()
            (folder / ('z'*66+'suffix.txt')).touch()
        ui = Sdl(str(Path(sys.argv[1]).resolve()), root, LMX_SDL_TEST_FONT='20')
        try:
            check(ui)
        finally:
            ui.close()
        print('PASS canvas bounds, Klava, focus animation, history taps and captions')
