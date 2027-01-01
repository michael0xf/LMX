"""Use physical pixels to hit both rows after scrolling the entire window."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from keyboard_sdl import Sdl
from orientation_sdl import viewport
from viewport_sdl import pixels


def press(ui, device, x, y):
    for phase in ('down', 'up'):
        ui.event(f'{device} {phase} {x} {y}')


def exercise(exe, scale, touch):
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        for pane in ('Left', 'Right'):
            (root / pane).mkdir()
        ui = Sdl(exe, root, LMX_SDL_HIDPI=str(scale - 1), LMX_SDL_TEST_FONT='20',
                 LMX_SDL_FULLSCREEN=str(int(touch)))
        device = 'finger' if touch else 'mouse'
        try:
            ui.wait('Panel', 8)
            ui.event('resize 800 560')
            view = viewport(ui)
            w, h = view.cw, view.ch
            rows = ui.frame().splitlines()
            assert rows[-2][40:48].strip() == 'F6' and rows[-1][40:48].strip() == 'RenMov', rows
            # A short caption straddles the boundary of its two rows.
            x = rows[1].index('Panel') * w
            ink = [(i, y) for y, row in enumerate(pixels(root / 'view.bmp', x, 5*w, 2*h))
                   for i in range(5*w) if all(channel[i] == 0 for channel in row)]
            assert ink and min(y for i, y in ink) < h < max(y for i, y in ink), ink
            assert abs(min(y for i, y in ink) + max(y for i, y in ink) - 2*h) < h//2, ink
            for half in (0, 1):
                rows = ui.frame().splitlines()
                y = next(i for i, line in enumerate(rows) if '[+]' in line)
                x = (rows[y].index('[+]') + 1) * w + w//2
                press(ui, device, x, (y - 1 + half) * h + h//2)
                rows = ui.wait('[−]', 5).splitlines()
                y = next(i for i, line in enumerate(rows) if '[−]' in line)
                x = (rows[y].index('[−]') + 1) * w + w//2
                press(ui, device, x, (y - half) * h + h//2)
                ui.wait('[+]', 5, occurrences=2)
            ui.event('resize 480 560')
            view = viewport(ui)
            if touch:
                for phase, x in [('down', 425), ('move', 50), ('up', 50)]:
                    ui.event(f'finger {phase} {x * scale} {10*h}')
            else:
                press(ui, device, view.width - 2, view.height - view.bar//2)
            view = viewport(ui)
            assert view.offset == 32 * w and bool(view.bar) != touch, view
            rows = ui.frame().splitlines()
            x = (rows[-1].index('Quit') + 1) * w - view.offset
            y = (len(rows) - 2 + scale - 1) * h + h//2
            assert x > 0
            # The mouse activates Quit on press. A finger waits for release.
            ui.event(f'{device} down {x} {y}')
            if touch:
                ui.event(f'finger up {x} {y}')
            assert ui.app.wait(timeout=5) == 0
        finally:
            ui.close()
    print(f'PASS SDL {scale}x {device} wrapped controls, expand and Fα Quit')


if __name__ == '__main__':
    for scale in (1, 2):
        for touch in (False, True):
            exercise(str(Path(sys.argv[1]).resolve()), scale, touch)
