"""Drive actual SDL finger events through Klava and observe the command line."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from time import sleep

from keyboard_sdl import Sdl, key, press
from orientation_sdl import viewport


def line(ui):
    return next(row[1:].strip() for row in ui.frame().splitlines() if row.startswith('>'))


def finger(ui, action, cap):
    view = viewport(ui)
    # Key coordinates are on the canvas. Fingers use display pixels.
    x = cap.x + max(0, (view.width - view.canvas_width) // 2) - view.offset
    assert 0 <= x < view.width, (cap, view)
    ui.event(f'finger {action} {x} {cap.y}')


def exercise(exe, scale):
    with TemporaryDirectory() as tmp:
        ui = Sdl(str(exe), Path(tmp), startup=True, LMX_SDL_HIDPI=str(scale - 1))
        try:
            ui.wait('Roots', 8)
            ui.event('Alt+K')
            press(ui, 'US')
            q, w = key(ui, 'q'), key(ui, 'w')
            finger(ui, 'down', q)
            finger(ui, 'up', q)
            assert line(ui) == 'q', ui.frame()
            finger(ui, 'down', q)
            sleep(.85)
            finger(ui, 'up', q)
            text = line(ui)
            assert len(text) >= 4 and set(text) == {'q'}, repr(text)
            sleep(.25)
            assert line(ui) == text, ui.frame()
            finger(ui, 'down', w)
            finger(ui, 'move', q)
            sleep(.55)
            finger(ui, 'up', q)
            assert line(ui) == text + 'w', ui.frame()
            finger(ui, 'down', q)
            finger(ui, 'cancel', q)
            sleep(.55)
            assert line(ui) == text + 'wq', ui.frame()
            # A long press on a modifier toggles it exactly once.
            fn = key(ui, 'Fn')
            finger(ui, 'down', fn)
            sleep(.65)
            finger(ui, 'up', fn)
            press(ui, 'Hom', 'End', 'Fn')
            key(ui, '←')
            print(f'PASS {scale}x tap, hold, release, movement, cancel, Fn, '
                  f'{len(text)-1} characters in 850 ms')
        finally:
            ui.close()


def erase(exe):
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        # Keep HOME caches and SDL fixture files out of the short parent list.
        (root / 'parent/Left').mkdir(parents=True)
        (root / 'Right').mkdir()
        (root / 'parent/Left/inside.txt').write_text('file')
        (root / 'parent/outside.txt').write_text('file')
        ui = Sdl(str(exe), root, LMX_LEFT='parent/Left')
        try:
            ui.wait('inside.txt', 8)
            ui.event('Alt+K')
            ui.send('яaб')
            cap = key(ui, '⌫')
            finger(ui, 'down', cap)
            sleep(.85)
            finger(ui, 'up', cap)
            frame = ui.frame()
            assert 'inside.txt' in frame and 'outside.txt' not in frame, frame
            ui.send('w')
            assert line(ui) == 'w', ui.frame()
            press(ui, '⌫', '⌫')
            ui.wait('outside.txt', 5)
            print('PASS held Backspace stops after erasing UTF-8, new tap opens parent')
        finally:
            ui.close()


if __name__ == '__main__':
    for scale in (1, 2):
        exercise(Path(sys.argv[1]).resolve(), scale)
    erase(Path(sys.argv[1]).resolve())
