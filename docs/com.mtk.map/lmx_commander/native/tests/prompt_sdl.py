"""Check the shared prompt without first focusing it, on panels and in Roots."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from keyboard_sdl import Sdl, keycaps, press
from panes_sdl import bounds


def prompt(ui, text):
    frame = ui.wait('> ' + text, 5)
    assert any(row.rstrip() == '> ' + text for row in frame.splitlines()), frame


def exercise(exe):
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / 'Left').mkdir()
        (root / 'Right').mkdir()
        for i in range(60):
            (root / 'Left' / f'file{i:02d}.txt').write_text('file')
        ui = Sdl(str(exe), root)
        try:
            ui.wait('file00.txt', 6)
            assert not keycaps(ui)
            ui.send('ab')
            ui.event('End')
            ui.wait('file59.txt', 5)
            ui.event('Home')
            ui.wait('file00.txt', 5)
            ui.event('Right')
            ui.event('Left')
            ui.send('в')
            prompt(ui, 'abв')
            ui.event('Alt+K')
            press(ui, 'US', '←', 'c')
            prompt(ui, 'abвc')
            # Once selected, use the same arrows to edit a UTF-8 line.
            ui.event('tap 3 1')
            press(ui, '←', 'x')
            prompt(ui, 'abвxc')
            ui.event('Left')
            ui.event('Left')
            ui.send('z')
            prompt(ui, 'abzвxc')
        finally:
            ui.close()

    with TemporaryDirectory() as tmp:
        ui = Sdl(str(exe), Path(tmp), startup=True)
        try:
            ui.wait('Roots', 6)
            ui.event('Alt+K')
            press(ui, 'US', '⇄')
            box, _, rows, _, ch = bounds(ui)
            assert box[1] + box[3] <= (rows - 1) * ch, box
            assert ui.frame().splitlines()[-1] == '>'
            press(ui, 'a')
            assert bounds(ui)[0] == box
            prompt(ui, 'a')
            ui.event('Home')
            ui.send('б')
            prompt(ui, 'aб')
            press(ui, '⇄', 'c')
            prompt(ui, 'aбc')
            ui.event('Escape')
            ui.event('Tab')
            ui.send('q')
            prompt(ui, 'q')
            ui.event('tap 3 1')
            ui.event('Alt+K')
            press(ui, '←', 'w')
            prompt(ui, 'wq')
        finally:
            ui.close()
    with TemporaryDirectory() as tmp:
        ui = Sdl(str(exe), Path(tmp), startup=True, LMX_SDL_HIDPI='1')
        try:
            ui.wait('Roots', 8)
            ui.event('portrait')
            ui.event('Alt+K')
            press(ui, 'US', '⇄')
            box, _, rows, _, ch = bounds(ui)
            assert box[1] + box[3] <= (rows - 1) * ch, box
            # The prompt is selectable even before the first character.
            ui.event(f'tap 3 {rows - 1}')
            press(ui, 'a', 'b', '←', 'x')
            prompt(ui, 'axb')
            assert bounds(ui)[0] == box
            press(ui, '⇄')
            prompt(ui, 'axb')
        finally:
            ui.close()
    print('PASS SDL panel selection, Roots, ⇄, explicit prompt and UTF-8 caret')


if __name__ == '__main__':
    exercise(Path(sys.argv[1]).resolve())
