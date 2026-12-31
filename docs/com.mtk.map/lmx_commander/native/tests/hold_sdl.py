"""Drive actual SDL finger events through Klava and observe the command line."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from time import sleep

from keyboard_sdl import Sdl, key, press


def line(ui):
    return next(row[1:].strip() for row in ui.frame().splitlines() if row.startswith('>'))


def finger(ui, action, cap):
    ui.event(f'finger {action} {cap.x} {cap.y}')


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


if __name__ == '__main__':
    for scale in (1, 2):
        exercise(Path(sys.argv[1]).resolve(), scale)
